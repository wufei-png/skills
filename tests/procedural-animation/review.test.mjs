import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { mkdtempSync, rmSync, symlinkSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { test } from 'node:test';
import { fileURLToPath } from 'node:url';
import { lookup } from '../../skills/creative/procedural-animation/scripts/review.mjs';

const script = fileURLToPath(new URL('../../skills/creative/procedural-animation/scripts/review.mjs', import.meta.url));
const segments = [
  {name:'Wide', from:0, to:48, start:480, end:528},
  {name:'Detail', from:48, to:72, start:240, end:264},
];
const map = {segments, fps:24, frames:72, sha256:'a'.repeat(64)};
const baseline = {sha256:map.sha256, measures:[{f:243}, {f:242}, {f:245}]};

test('cuts use half-open intervals and the source can run in a different order', () => {
  assert.match(lookup(map, {reel:'00:01:23'})[0], /Wide .*frame 527/);
  assert.match(lookup(map, {reel:'00:02'})[0], /Detail .*frame 240/);
  assert.match(lookup(map, {reel:'00:02.5'})[0], /source 00:10:12 \(frame 252\)/);
  assert.deepEqual(lookup(map, {source:'00:11'}), []);
  assert.throws(() => lookup(map, {reel:'00:03'}), /outside/);
});

test('reverse lookup returns every occurrence at the supplied rate', () => {
  const repeated = {fps:30, segments:[segments[0], {...segments[0],from:48,to:96}]};
  const rows = lookup(repeated, {source:'00:16.5'});
  assert.equal(rows.length, 2);
  assert.match(rows[0], /reel 00:00:15/);
  assert.match(rows[1], /reel 00:02:03/);
});

test('an optional baseline reports gaps without treating missing records as decisions', () => {
  assert.doesNotMatch(lookup(map)[0], /baseline/);
  const rows = lookup(map, {baseline});
  assert.match(rows[0], /baseline 0\/48/);
  assert.match(rows[1], /3\/24 .*00:10:00–00:10:02, 00:10:04–00:10:05, 00:10:06–00:11:00/);
  assert.match(lookup(map, {baseline, source:'00:10:02'})[0], /baseline 1\/1/);
  assert.throws(() => lookup(map, {baseline:{...baseline,sha256:'b'.repeat(64)}}), /SHA-256/);
  for (const measures of [[{f:242},{f:242}], [{f:264}]])
    assert.throws(() => lookup(map, {baseline:{...baseline,measures}}), /source frame/);
});

test('reject ambiguous, malformed and retimed inputs', () => {
  for (const reel of ['00:59:24','00:60','-00:00','1:02.3:04'])
    assert.throws(() => lookup(map, {reel}), /Expected|Invalid/);
  assert.throws(() => lookup(map, {source:'00:10',reel:'00:02'}), /either/);
  assert.throws(() => lookup({...map, fps:23.976}), /integer fps/);
  assert.throws(() => lookup({...map, frames:71}), /length/);
  for (const change of [{from:49}, {end:265}, {start:-1}])
    assert.throws(() => lookup({...map, segments:[segments[0], {...segments[1], ...change}]}), /ranges/);
});

test('CLI accepts explicit paths from another working directory', t => {
  const cwd = mkdtempSync(join(tmpdir(), 'frame-lookup-'));
  t.after(() => rmSync(cwd, {recursive:true, force:true}));
  for (const [name, data] of [['one',map], ['two',map], ['kept',baseline]])
    writeFileSync(join(cwd, name + '.json'), JSON.stringify(data));
  const run = (...args) => execFileSync(process.execPath, [script, ...args], {cwd, encoding:'utf8', stdio:'pipe'});
  const output = run('--source','00:10:02','one.json','two.json');
  assert.match(output, /one\.json[\s\S]+frame 242[\s\S]+two\.json[\s\S]+frame 242/);
  assert.match(run('--baseline','kept.json','one.json'), /baseline 3\/24/);
  assert.throws(() => run('--baseline','kept.json','one.json','two.json'), /one map per baseline/);
});

test('CLI runs through a symlinked skill directory', t => {
  const cwd = mkdtempSync(join(tmpdir(), 'linked-skill-'));
  t.after(() => rmSync(cwd, {recursive:true, force:true}));
  symlinkSync(fileURLToPath(new URL('../../skills/creative/procedural-animation/', import.meta.url)),
    join(cwd, 'skill'), 'junction');
  writeFileSync(join(cwd, 'cuts.json'), JSON.stringify(map));
  const output = execFileSync(process.execPath,
    ['skill/scripts/review.mjs', '--reel', '00:02.5', 'cuts.json'], {cwd, encoding:'utf8'});
  assert.match(output, /source 00:10:12 \(frame 252\)/);
});
