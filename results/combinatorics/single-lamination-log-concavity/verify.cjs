'use strict';
// Exact finite regression for the polynomial register model. This is not the proof.
const assert = require('node:assert/strict');
const add = (a, b) => Array.from({length: Math.max(a.length, b.length)},
  (_, i) => (a[i] ?? 0n) + (b[i] ?? 0n));
const qmul = a => [0n, ...a];
let programs = 0, outputs = 0;
function check(f) {
  assert(f[0] > 0n && f.every(c => c >= 0n));
  for (let i = 1; i + 1 < f.length; i++) {
    assert(f[i] * f[i] >= f[i - 1] * f[i + 1], 'log-concavity');
  }
  outputs++;
}
function visit(c, p, depth) {
  programs++;
  for (const f of [c, p, add(c, p), add(p, qmul(c))]) check(f);
  if (depth === 12) return;
  visit(add(c, p), p, depth + 1);
  visit(c, add(p, qmul(c)), depth + 1);
}
visit([1n], [1n], 0);
assert.deepEqual([programs, outputs], [8191, 32764]);
console.log(JSON.stringify({programs, outputs}));
