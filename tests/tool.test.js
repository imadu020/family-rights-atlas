/* Family Rights Atlas — headless tests for assets/js/tool.js
   Run: node tests/tool.test.js */
"use strict";
const assert = require("assert");
const api = require("../assets/js/tool.js");

let passed = 0;
function ok(name, fn) { fn(); passed++; console.log("ok - " + name); }

/* --- coverage counts (the moat: real numbers only) --- */
ok("15 destinations x 4 levels = 60 combinations", () => {
  assert.strictEqual(Object.keys(api.DESTS).length, 15);
  assert.strictEqual(api.LEVELS.length, 4);
  const combos = Object.values(api.DESTS)
    .reduce((n, d) => n + Object.keys(d.by).length, 0);
  assert.strictEqual(combos, 60);
});

ok("every combination resolves through check()", () => {
  for (const destId of Object.keys(api.DESTS))
    for (const [levelId] of api.LEVELS) {
      const r = api.check(destId, levelId);
      assert.ok(r, destId + "/" + levelId);
      assert.ok(["yes", "limited", "no"].includes(r.come));
      assert.ok(["yes", "limited", "no", "na"].includes(r.work));
      assert.ok(r.note.length > 0 && r.funds.length > 0);
    }
  assert.strictEqual(api.check("atlantis", "phd"), null);
  assert.strictEqual(api.check("spain", "kindergarten"), null);
});

/* --- verified facts stay exactly as they are (read-only data) --- */
ok("Spain: spouse work = no at every level", () => {
  for (const [levelId] of api.LEVELS)
    assert.strictEqual(api.check("spain", levelId).work, "no", levelId);
});

ok("Netherlands: partner work = no (not allowed) at every level", () => {
  for (const [levelId] of api.LEVELS)
    assert.strictEqual(api.check("netherlands", levelId).work, "no", levelId);
});

/* --- saved comparisons: storage behaviour --- */
function fakeStorage() {
  const store = {};
  return {
    getItem: (k) => (k in store ? store[k] : null),
    setItem: (k, v) => { store[k] = String(v); },
    _store: store,
  };
}

ok("saves persist: write, then a fresh read returns them", () => {
  const s = fakeStorage();
  api.addSaved(s, "germany", "bachelor");
  api.addSaved(s, "spain", "phd");
  // simulate a later page load: only the storage survives
  assert.deepStrictEqual(api.loadSaved(s), ["germany|bachelor", "spain|phd"]);
  assert.ok(s._store[api.SAVE_KEY].includes("germany|bachelor"));
});

ok("saving the same combination twice does not duplicate it", () => {
  const s = fakeStorage();
  api.addSaved(s, "canada", "taught-long");
  api.addSaved(s, "canada", "taught-long");
  assert.deepStrictEqual(api.loadSaved(s), ["canada|taught-long"]);
});

ok("invalid combinations cannot be saved; corrupt storage reads as empty", () => {
  const s = fakeStorage();
  api.addSaved(s, "atlantis", "phd");
  assert.deepStrictEqual(api.loadSaved(s), []);
  s.setItem(api.SAVE_KEY, "not json");
  assert.deepStrictEqual(api.loadSaved(s), []);
  s.setItem(api.SAVE_KEY, JSON.stringify(["mars|phd", "spain|phd", "junk"]));
  assert.deepStrictEqual(api.loadSaved(s), ["spain|phd"]);
});

ok("remove deletes only the named entry and persists", () => {
  const s = fakeStorage();
  api.addSaved(s, "germany", "bachelor");
  api.addSaved(s, "spain", "phd");
  api.removeSaved(s, "germany|bachelor");
  assert.deepStrictEqual(api.loadSaved(s), ["spain|phd"]);
});

/* --- comparison rendering uses ONLY existing data fields --- */
ok("comparison rows carry only fields that come from check()", () => {
  const keys = ["germany|bachelor", "spain|phd", "netherlands|taught-long", "united-states|phd"];
  const rows = api.comparisonRows(keys);
  assert.strictEqual(rows.length, keys.length);
  const allowed = ["come", "dest", "funds", "key", "level", "note", "work"];
  const levelLabels = Object.fromEntries(api.LEVELS);
  for (const row of rows) {
    assert.deepStrictEqual(Object.keys(row).sort(), allowed);
    const [destId, levelId] = row.key.split("|");
    const r = api.check(destId, levelId);
    assert.strictEqual(row.dest, r.dest);
    assert.strictEqual(row.note, r.note);   // verbatim — never rewritten
    assert.strictEqual(row.funds, r.funds); // verbatim
    assert.strictEqual(row.level, levelLabels[levelId]);
  }
  // the known corrections must show through the comparison unchanged
  const spain = rows.find((r) => r.key === "spain|phd");
  assert.strictEqual(spain.work, "Spouse cannot work");
  const nl = rows.find((r) => r.key === "netherlands|taught-long");
  assert.strictEqual(nl.work, "Spouse cannot work");
  const de = rows.find((r) => r.key === "germany|bachelor");
  assert.strictEqual(de.come, "Can come");
  assert.strictEqual(de.work, "Spouse can work");
});

ok("comparison of an empty list is empty", () => {
  assert.deepStrictEqual(api.comparisonRows([]), []);
});

console.log("\n" + passed + " tests passed");
