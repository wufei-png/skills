import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { existsSync, mkdtempSync, readFileSync, rmSync, statSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { run } from '../../skills/creative/suno-create/scripts/ledger.mjs';

function fixture(t) {
  const dir = mkdtempSync(join(tmpdir(), 'suno-ledger-'));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const plan = join(dir, 'plan.json');
  const ledger = join(dir, 'ledger.json');
  const data = { account: 'demo', batchId: 'session', maxCreates: 2, maxCredits: 30, items: [
    { id: 'a', credits: 10, candidates: 2, tool: 'audio-create', args: { lyrics: 'private text', max_mode: false } },
    { id: 'b', credits: 20, candidates: 2, tool: 'web', args: { instrumental: true, personalize: false } },
  ] };
  const save = () => writeFileSync(plan, JSON.stringify(data));
  save();
  return { dir, plan, ledger, data, save, call: (...args) => run(plan, ledger, ...args) };
}

test('freezes account, limits, order and exact arguments without logging creative content', t => {
  const { data, save, call, ledger } = fixture(t);
  assert.throws(() => call('status'), /unreadable/);
  assert.equal(existsSync(ledger), false);
  call('init');
  assert.throws(() => call('init'), /already exists/);
  for (const field of ['account', 'batchId', 'maxCredits', 'maxCreates']) {
    const old = data[field];
    data[field] = typeof old === 'number' ? old + 1 : 'different';
    save();
    assert.throws(() => call('arm', 'a'), /changed/);
    data[field] = old;
  }
  data.items.reverse();
  save();
  assert.throws(() => call('status'), /changed/);
  data.items.reverse();
  data.items[0].args.lyrics += '!';
  save();
  assert.throws(() => call('arm', 'a'), /changed/);
  assert.doesNotMatch(readFileSync(ledger, 'utf8'), /private text|demo/);
  if (process.platform !== 'win32') assert.equal(statSync(ledger).mode & 0o077, 0);
});

test('invalid grants, duplicate IDs and preassigned keys never initialize a ledger', t => {
  for (const mutate of [
    p => p.maxCredits--, p => p.maxCreates--, p => p.items[0].credits = 0,
    p => p.items[1].id = 'a', p => p.items[1].candidates = 0,
    p => p.items[0].args.idempotency_key = 'reused', p => p.items[0].tool = 'download',
  ]) {
    const { data, save, ledger, call } = fixture(t);
    mutate(data);
    save();
    assert.throws(() => call('init'));
    assert.equal(existsSync(ledger), false);
  }
});

test('a crash, uncertain outcome and partial receipt all block new submissions', t => {
  const { call, ledger } = fixture(t);
  call('init');
  assert.throws(() => call('arm', 'b'));
  const { key } = call('arm', 'a').current;
  assert.equal(call('status').current.status, 'armed');
  assert.equal(call().observedCredits, null);
  assert.throws(() => call('arm', 'a'));
  call('ambiguous', 'a', key);
  assert.throws(() => call('arm', 'b'));
  assert.throws(() => call('absent', 'a', key));
  assert.throws(() => call('receipt', 'a', 'wrong', '1', '2'));
  assert.throws(() => call('receipt', 'a', key, '1'));
  assert.throws(() => call('receipt', 'a', key, '1', '1'));
  assert.equal(call('status').current.status, 'ambiguous');
  call('receipt', 'a', key, '1', '2');
  assert.deepEqual(call().items[0].clipIds, ['1', '2']);
  assert.equal(call().observedCredits, null);
  assert.throws(() => call('absent', 'a', key, 'note'));
  assert.throws(() => call('arm', 'a'));
  assert.throws(() => call('arm', 'b'));
  call('result', 'a', key, 'succeeded');
  assert.equal(call('debit', 'a', key, '0').current.id, 'a');
  assert.throws(() => call('arm', 'b'));
  assert.equal(call('debit', 'a', key, '10').current.id, 'b');
  const next = call('arm', 'b').current;
  assert.notEqual(next.key, key);
  assert.throws(() => call('receipt', 'b', next.key, '2', '3'));
  call('receipt', 'b', next.key, '3', '4');
  call('result', 'b', next.key, 'succeeded');
  assert.equal(call('debit', 'b', next.key, '20').complete, true);
  assert.equal(call().observedCredits, 30);
  assert.equal(call().confirmed, 2);
  assert.throws(() => call('arm', 'b'));
  assert.doesNotMatch(readFileSync(ledger, 'utf8') + JSON.stringify(call()), /private text/);
});

test('operator-confirmed non-submission preserves the key and evidence across restart', t => {
  const { call, ledger } = fixture(t);
  call('init');
  const { key } = call('arm', 'a').current;
  call('ambiguous', 'a', key);
  call('absent', 'a', key, 'history-check-01');
  assert.equal(call().current.status, 'failed-before-submit');
  assert.equal(call('arm', 'a').current.key, key);
  assert.match(readFileSync(ledger, 'utf8'), /history-check-01/);
});

test('competing writer and corrupt journal fail closed', t => {
  const { call, ledger } = fixture(t);
  call('init');
  writeFileSync(ledger + '.tmp', 'busy');
  assert.throws(() => call('arm', 'a'), /EEXIST/);
  assert.equal(readFileSync(ledger + '.tmp', 'utf8'), 'busy');
  assert.equal(call().current.status, 'pending');
  const journal = JSON.parse(readFileSync(ledger, 'utf8'));
  journal.events.push({ action: 'receipt', id: 'b', values: ['1', '2'], key: 'key', at: new Date().toISOString() });
  writeFileSync(ledger, JSON.stringify(journal));
  assert.throws(() => call(), /out-of-order/);
});

test('CLI works through a skill symlink and signals a debit mismatch', t => {
  const { dir, plan, ledger } = fixture(t);
  const link = join(dir, 'skill');
  symlinkSync(fileURLToPath(new URL('../../skills/creative/suno-create/', import.meta.url)), link, 'dir');
  const cli = (...args) => spawnSync(process.execPath, [join(link, 'scripts/ledger.mjs'), plan, ledger, ...args], { encoding: 'utf8' });
  assert.equal(cli('init').status, 0);
  const { key } = JSON.parse(cli('arm', 'a').stdout).current;
  assert.equal(cli('receipt', 'a', key, 'c1', 'c2').status, 0);
  assert.equal(cli('debit', 'a', key, '20').status, 2);
  assert.equal(cli('arm', 'b').status, 1);
});

test('a partial response is recoverable only with the matching complete pair', t => {
  const { call } = fixture(t);
  call('init');
  const { key } = call('arm', 'a').current;
  call('ambiguous', 'a', key, 'clip-1');
  assert.deepEqual(call().current.reportedIds, ['clip-1']);
  assert.throws(() => call('absent', 'a', key, 'empty-search'));
  assert.throws(() => call('receipt', 'a', key, 'clip-2', 'clip-3'));
  call('receipt', 'a', key, 'clip-1', 'clip-2');
  assert.equal(call('debit', 'a', key, '10').current.status, 'submitted');
  assert.throws(() => call('arm', 'b'));
  assert.equal(call('result', 'a', key, 'succeeded').current.id, 'b');
});

test('a provider rejection retains both IDs and its actual debit without permitting a retry', t => {
  for (const debit of ['0', '10']) {
    const { call } = fixture(t);
    call('init');
    const { key } = call('arm', 'a').current;
    assert.throws(() => call('result', 'a', key, 'failed'));
    const receipt = call('receipt', 'a', key, '1', '2');
    assert.equal(receipt.current.status, 'submitted');
    assert.equal(receipt.succeeded, 0);
    assert.throws(() => call('result', 'a', key, 'unknown'));
    assert.throws(() => call('result', 'a', 'wrong', 'failed'));
    assert.equal(call('result', 'a', key, 'failed').observedCredits, null);
    call('debit', 'a', key, debit);
    const state = call('status');
    assert.equal(state.failed, 1);
    assert.equal(state.succeeded, 0);
    assert.equal(state.observedCredits, Number(debit));
    assert.deepEqual(state.current.clipIds, ['1', '2']);
    assert.throws(() => call('absent', 'a', key, 'zero-charge'));
    assert.throws(() => call('result', 'a', key, 'succeeded'));
    assert.throws(() => call('accept', 'a', key, 'approval'));
    assert.throws(() => call('arm', 'a'));
    assert.throws(() => call('arm', 'b'));
  }
});

test('a changed result requires both acceptance and a matching debit, in either order', t => {
  for (const payFirst of [false, true]) {
    const { call } = fixture(t);
    call('init');
    const { key } = call('arm', 'a').current;
    call('receipt', 'a', key, '1', '2');
    if (payFirst) call('debit', 'a', key, '10');
    call('result', 'a', key, 'deviated');
    assert.throws(() => call('accept', 'a', key));
    assert.throws(() => call('arm', 'b'));
    call('accept', 'a', key, 'decision-01');
    assert.throws(() => call('accept', 'a', key, 'decision-02'));
    if (!payFirst) {
      assert.throws(() => call('arm', 'b'));
      call('debit', 'a', key, '10');
    }
    const state = call();
    assert.equal(state.current.id, 'b');
    assert.equal(state.deviated, 1);
    assert.equal(state.succeeded, 0);
    assert.equal(state.items[0].acceptance, 'decision-01');
  }
});

test('legacy paid receipts preserve the cursor but do not imply verified success', t => {
  const { call, ledger } = fixture(t);
  call('init');
  const { key } = call('arm', 'a').current;
  call('receipt', 'a', key, '1', '2');
  call('debit', 'a', key, '10');
  const old = JSON.parse(readFileSync(ledger, 'utf8'));
  old.version = 1;
  writeFileSync(ledger, JSON.stringify(old));
  assert.equal(call().current.id, 'b');
  assert.equal(call().succeeded, 0);
  const second = call('arm', 'b').current.key;
  call('receipt', 'b', second, '3', '4');
  assert.equal(call('debit', 'b', second, '20').complete, false);
  assert.equal(call('result', 'b', second, 'succeeded').complete, true);
  assert.equal(call().succeeded, 1);
  assert.equal(call().observedCredits, 30);
});
