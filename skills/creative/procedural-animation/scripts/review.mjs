// Read a cut list without loading project code or media.
import {existsSync, readFileSync, realpathSync} from 'node:fs';
import {parseArgs} from 'node:util';
import {fileURLToPath} from 'node:url';

const usage = 'node review.mjs [--reel TIME | --source TIME] [--baseline FILE] MAP.json ...';
const frame = n => Number.isSafeInteger(n) && n >= 0;

function parseTime(value, fps) {
  const match = /^(\d+):([0-5]\d)(?:\.(\d{1,6})|:(\d{2,}))?$/.exec(value);
  if (!match) throw Error('Expected MM:SS, MM:SS.s or MM:SS:FF');
  const [, minutes, seconds, decimal, part] = match;
  const subframe = decimal ? Math.floor(Number(decimal) * fps / 10 ** decimal.length) : Number(part ?? 0);
  const index = (Number(minutes) * 60 + Number(seconds)) * fps + subframe;
  if (!frame(index) || subframe >= fps) throw Error('Invalid time for this frame rate: ' + value);
  return index;
}

function clock(index, fps) {
  const seconds = Math.floor(index / fps);
  return [Math.floor(seconds / 60), seconds % 60, index % fps]
    .map(n => String(n).padStart(2, '0')).join(':');
}

function checkMap({fps, frames, segments}) {
  if (!frame(fps) || !fps || !Array.isArray(segments) || !segments.length)
    throw Error('Expected a positive integer fps and a nonempty segments array');
  let cursor = 0;
  for (const {from, to, start, end} of segments) {
    if (![from, to, start, end].every(frame) || from !== cursor || to <= from || to - from !== end - start)
      throw Error('Expected contiguous reel ranges and matching source lengths at reel frame ' + cursor);
    cursor = to;
  }
  if (frames !== undefined && cursor !== frames) throw Error('Reel length disagrees with segments');
  return cursor;
}

function baselineFrames(map, baseline) {
  if (!/^[a-f0-9]{64}$/i.test(map.sha256) || baseline.sha256 !== map.sha256)
    throw Error('Baseline and map must have the same reel SHA-256');
  if (!Array.isArray(baseline.measures)) throw Error('Expected a baseline measures array');
  const seen = new Set();
  for (const {f} of baseline.measures) {
    if (!frame(f) || seen.has(f) || !map.segments.some(s => f >= s.start && f < s.end))
      throw Error('Duplicate or out-of-range source frame in baseline: ' + f);
    seen.add(f);
  }
  return [...seen].sort((a,b) => a - b);
}

function coverage(kept, start, end, tc) {
  if (!kept) return '';
  const gaps = [];
  let next = start, count = 0;
  for (const f of kept) {
    if (f < start) continue;
    if (f >= end) break;
    if (next < f) gaps.push(tc(next) + '–' + tc(f));
    next = f + 1;
    count++;
  }
  if (next < end) gaps.push(tc(next) + '–' + tc(end));
  return ' | baseline ' + count + '/' + (end - start) +
    (count && gaps.length ? ' | missing source ' + gaps.join(', ') : '');
}

export function lookup(map, {reel, source, baseline} = {}) {
  if (reel !== undefined && source !== undefined) throw Error('Choose either --reel or --source');
  const length = checkMap(map);
  const kept = baseline === undefined ? undefined : baselineFrames(map, baseline);
  const tc = n => clock(n, map.fps);
  const time = reel ?? source;
  const at = time === undefined ? null : parseTime(time, map.fps);
  if (reel !== undefined && at >= length) throw Error('Time outside the reel');
  return map.segments.flatMap(({from, to, start, end, name, id}) => {
    const label = name ?? id ?? 'segment';
    if (at === null) return [label + ' | reel ' + tc(from) + '–' + tc(to) +
      ' | source ' + tc(start) + '–' + tc(end) + coverage(kept, start, end, tc)];
    const f = source === undefined ? start + (at - from) : at;
    if (f < start || f >= end) return [];
    return [label + ' | reel ' + tc(from + (f - start)) + ' | source ' + tc(f) +
      ' (frame ' + f + ')' + coverage(kept, f, f + 1, tc)];
  });
}

function main() {
  const {values, positionals} = parseArgs({
    allowPositionals: true,
    options: {reel:{type:'string'}, source:{type:'string'}, baseline:{type:'string'}, help:{type:'boolean'}},
  });
  if (values.help) return console.log(usage);
  if (!positionals.length || (values.baseline !== undefined && positionals.length !== 1))
    throw Error('Supply one map per baseline, or one or more maps without a baseline.\n' + usage);
  const read = file => JSON.parse(readFileSync(file, 'utf8'));
  const baseline = values.baseline === undefined ? undefined : read(values.baseline);
  for (const path of positionals) {
    const rows = lookup(read(path), {...values, baseline});
    console.log(path + '\n' + (rows.join('\n') || 'Source time outside these excerpts'));
  }
}

if (process.argv[1] && existsSync(process.argv[1]) && realpathSync(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try { main(); }
  catch (error) { console.error(error.message); process.exitCode = 1; }
}
