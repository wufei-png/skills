// Offline only. The host verifies prices, calls Suno and supplies the evidence.
import { createHash, randomUUID } from 'node:crypto';
import { closeSync, existsSync, fsyncSync, openSync, readFileSync, realpathSync, renameSync, unlinkSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const hash = value => createHash('sha256').update(JSON.stringify(value)).digest('hex');
const positive = n => Number.isSafeInteger(n) && n > 0;
const token = s => typeof s === 'string' && /^\S{1,255}$/u.test(s);
const routes = new Set(['audio-create', 'audio-covers-create', 'audio-extensions-create', 'audio-mashups-create', 'web']);

function check(ok, message) {
  if (!ok) throw new Error(message);
}

function validate(plan) {
  const { account, batchId, maxCreates, maxCredits, items } = plan;
  check(token(account) && token(batchId), 'Missing account or batch ID');
  check(positive(maxCreates) && positive(maxCredits) && Array.isArray(items) &&
    items.length && items.length <= maxCreates, 'Invalid grant or Create count');
  const ids = new Set();
  let total = 0;
  for (const { id, credits, candidates, tool, args } of items) {
    check(token(id) && !ids.has(id), 'Invalid or duplicate item ID');
    ids.add(id);
    check(positive(credits) && positive(candidates), 'Missing price or candidate count');
    check(routes.has(tool) && args && typeof args === 'object' && !Array.isArray(args) &&
      Object.keys(args).length && !Object.hasOwn(args, 'idempotency_key'), 'Invalid route, arguments or preassigned key');
    total += credits;
  }
  check(total <= maxCredits, 'Credit ceiling exceeded');
}

// Replaying the journal also verifies the order and identity of prior attempts.
function replay(plan, { events, legacyEvents = 0 }) {
  check(Number.isSafeInteger(legacyEvents) && legacyEvents >= 0 && legacyEvents <= events.length,
    'Invalid legacy event count');
  const items = plan.items.map(({ id, credits, candidates, tool, args }) => ({
    id, credits, candidates, tool, fingerprint: hash({ tool, args }), status: 'pending',
  }));
  let index = 0;
  const keys = new Set();
  const clips = new Set();
  for (const [position, { action, id, key, values, at }] of events.entries()) {
    const item = items[index];
    check(item && id === item.id && token(key) && Array.isArray(values) &&
      Number.isFinite(Date.parse(at)), 'Invalid event or out-of-order item');
    const unresolved = ['armed', 'ambiguous'].includes(item.status);
    if (action === 'arm') {
      check(['pending', 'failed-before-submit'].includes(item.status) && !values.length &&
        (!item.key ? !keys.has(key) : item.key === key), 'Cannot arm this item');
      keys.add(key);
      Object.assign(item, { status: 'armed', key, armedAt: at });
      continue;
    }
    check(item.key === key, 'Attempt key mismatch');
    if (action === 'ambiguous') {
      check(item.status === 'armed' && values.every(token), 'No armed attempt or invalid evidence');
      Object.assign(item, { status: 'ambiguous', reportedIds: values });
    } else if (action === 'absent') {
      check(unresolved && !item.reportedIds?.length && values.length === 1 && token(values[0]), 'Supply a verified non-submission evidence reference');
      item.status = 'failed-before-submit';
    } else if (action === 'receipt') {
      check(unresolved && values.length === item.candidates && values.every(token) &&
        new Set(values).size === values.length && values.every(clip => !clips.has(clip)) &&
        (item.reportedIds ?? []).every(clip => values.includes(clip)), 'Missing, duplicate or unexpected clip IDs');
      for (const clip of values) clips.add(clip);
      Object.assign(item, { status: 'submitted', clipIds: values, confirmedAt: at });
    } else if (action === 'result') {
      check(position >= legacyEvents && item.status === 'submitted' && values.length === 1 &&
        ['succeeded', 'failed', 'deviated'].includes(values[0]), 'Expected a submitted item and one outcome');
      item.status = values[0];
    } else if (action === 'accept') {
      check(item.status === 'deviated' && !item.acceptance && values.length === 1 && token(values[0]),
        'Supply the approval reference for a deviation');
      item.acceptance = values[0];
    } else if (action === 'debit') {
      check(item.clipIds && values.length === 1 && /^(0|[1-9]\d*)$/.test(values[0]) &&
        Number.isSafeInteger(Number(values[0])), 'Expected a confirmed receipt and observed debit');
      item.debit = Number(values[0]);
      // Version 1 advanced on price alone. Preserve its cursor without inferring an outcome.
      if (position < legacyEvents && item.debit === item.credits) item.status = 'confirmed';
    } else {
      throw new Error('Unknown ledger action');
    }
    const accepted = item.status === 'succeeded' || item.acceptance || item.status === 'confirmed';
    if (accepted && item.debit === item.credits) index++;
  }
  const current = items[index];
  const outstanding = current && (current.clipIds !== undefined || ['armed', 'ambiguous'].includes(current.status));
  return {
    items, current, complete: !current,
    confirmed: items.filter(i => i.clipIds).length,
    succeeded: items.filter(i => i.status === 'succeeded').length,
    failed: items.filter(i => i.status === 'failed').length,
    deviated: items.filter(i => i.status === 'deviated').length,
    observedCredits: outstanding && current.debit === undefined
      ? null : items.reduce((n, i) => n + (i.debit ?? 0), 0),
  };
}

function read(path) {
  try { return JSON.parse(readFileSync(path, 'utf8')); }
  catch { throw new Error('Missing or unreadable JSON file'); }
}

export function run(planPath, ledgerPath, action = 'status', ...args) {
  check(planPath && ledgerPath && resolve(planPath) !== resolve(ledgerPath), 'Use separate plan and ledger paths');
  const plan = read(planPath);
  validate(plan);
  const planHash = hash(plan);
  const tmp = ledgerPath + '.tmp';
  const write = action !== 'status';
  // Exclusive staging file locks the full read/modify/write cycle.
  const fd = write ? openSync(tmp, 'wx', 0o600) : null;
  let renamed = false;
  try {
    let journal;
    if (action === 'init') {
      check(!existsSync(ledgerPath) && !args.length, 'Ledger already exists or extra arguments');
      journal = { version: 2, planHash, events: [] };
    } else {
      journal = read(ledgerPath);
      check([1, 2].includes(journal.version) && journal.planHash === planHash && Array.isArray(journal.events),
        'Plan, account, limits or ledger format changed');
      if (journal.version === 1) {
        journal = { version: 2, planHash, events: journal.events, legacyEvents: journal.events.length };
      }
    }
    const before = replay(plan, journal);
    if (!write) {
      check(!args.length, 'Unexpected status arguments');
      return before;
    }
    if (action !== 'init') {
      const [id, ...values] = args;
      const key = action === 'arm' ? before.current?.key ?? randomUUID() : values.shift();
      journal.events.push({ action, id, key, values, at: new Date().toISOString() });
    }
    const { items, ...state } = replay(plan, journal);
    writeFileSync(fd, JSON.stringify(journal) + '\n');
    fsyncSync(fd);
    renameSync(tmp, ledgerPath);
    renamed = true;
    if (process.platform !== 'win32') {
      const dir = openSync(dirname(ledgerPath), 'r');
      try { fsyncSync(dir); } finally { closeSync(dir); }
    }
    return { ...state, planHash };
  } finally {
    if (write) {
      closeSync(fd);
      if (!renamed) unlinkSync(tmp);
    }
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(realpathSync(process.argv[1])).href) {
  try {
    const result = run(...process.argv.slice(2));
    console.log(JSON.stringify(result));
    const { current } = result;
    if (current?.debit !== undefined && current.debit !== current.credits) process.exitCode = 2;
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
