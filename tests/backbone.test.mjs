// Backbone core tests — mirrors the logic in index.html.
// Run: node --test tests/backbone.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";

const ROW = [-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9];
const bitFor = d => d < 0 ? "0" : d > 0 ? "1" : "01";
const bcode = (d, m) => "B" + (d < 0 ? "-" : d > 0 ? "+" : "0") + Math.abs(d) + "·" + bitFor(d) + "·m" + m + "·T" + (Math.abs(m) % 2);
const digitalRoot = n => ((n - 1) % 9) + 1;
const letterDigit = ch => digitalRoot(ch.toUpperCase().charCodeAt(0) - 64);
function spherical(X, Y, Z) {
  const r = Math.hypot(X, Y, Z);
  return { r, theta: r ? Math.acos(Z / r) * 180 / Math.PI : 0, phi: Math.atan2(Y, X) * 180 / Math.PI };
}

test("rows are -9..0 and 0..+9 sharing one zero", () => {
  assert.equal(ROW.length, 19);
  assert.equal(ROW[0], -9);
  assert.equal(ROW[18], 9);
  assert.equal(ROW.filter(d => d === 0).length, 1);
  assert.deepEqual(ROW.slice(0, 10), [-9,-8,-7,-6,-5,-4,-3,-2,-1,0]);
  assert.deepEqual(ROW.slice(9), [0,1,2,3,4,5,6,7,8,9]);
});

test("supplemental bit: 0 negative, 1 positive, 01 at zero", () => {
  for (const d of ROW) {
    if (d < 0) assert.equal(bitFor(d), "0");
    else if (d > 0) assert.equal(bitFor(d), "1");
    else assert.equal(bitFor(d), "01");
  }
});

test("B-codes are unique across digits and stacks m", () => {
  const codes = new Set();
  for (let m = 0; m < 25; m++) for (const d of ROW) codes.add(bcode(d, m));
  assert.equal(codes.size, 19 * 25);
});

test("B-code format carries sign, digit, bit, stack, tunnel parity", () => {
  assert.equal(bcode(-9, 3), "B-9·0·m3·T1");
  assert.equal(bcode(9, 3), "B+9·1·m3·T1");
  assert.equal(bcode(0, 0), "B00·01·m0·T0");
  assert.equal(bcode(1, 4), "B+1·1·m4·T0");
});

test("fold pairs -d and +d share magnitude, opposite bits", () => {
  for (let d = 1; d <= 9; d++) {
    assert.equal(Math.abs(-d), Math.abs(d));
    assert.notEqual(bitFor(-d), bitFor(d));
  }
});

test("digital roots cycle 1..9", () => {
  assert.deepEqual([1,2,3,4,5,6,7,8,9,10,18,19,26,27].map(digitalRoot),
    [1,2,3,4,5,6,7,8,9,1,9,1,8,9]);
});

test("alphabet A=1..Z=26 maps to backbone digit 1..9", () => {
  assert.equal(letterDigit("A"), 1);
  assert.equal(letterDigit("I"), 9);
  assert.equal(letterDigit("J"), 1);
  assert.equal(letterDigit("Z"), 8);
  for (const ch of "ABCDEFGHIJKLMNOPQRSTUVWXYZ") {
    const d = letterDigit(ch);
    assert.ok(d >= 1 && d <= 9, ch);
  }
});

test("word to B-code sequence is deterministic", () => {
  const word = "CONTINUITY";
  const seq = word.split("").map((ch, i) => "B·" + ch + letterDigit(ch) + "·1·m" + i);
  assert.equal(seq[0], "B·C3·1·m0");
  assert.equal(seq.length, word.length);
  assert.equal(new Set(seq).size, seq.length);
});

test("spherical conversion: zenith axis theta 0", () => {
  const s = spherical(0, 0, 1.778);
  assert.ok(Math.abs(s.r - 1.778) < 1e-12);
  assert.ok(Math.abs(s.theta) < 1e-9);
});

test("spherical conversion: equatorial and general points", () => {
  const eq = spherical(1, 0, 0);
  assert.ok(Math.abs(eq.theta - 90) < 1e-9);
  assert.ok(Math.abs(eq.phi) < 1e-9);
  const g = spherical(3, 4, 0);
  assert.ok(Math.abs(g.r - 5) < 1e-12);
  const origin = spherical(0, 0, 0);
  assert.equal(origin.r, 0);
  assert.equal(origin.theta, 0);
});

test("stack addressing is unbounded: large m still unique", () => {
  assert.notEqual(bcode(5, 1000000), bcode(5, 1000001));
  assert.equal(bcode(5, 1000000).includes("m1000000"), true);
});
