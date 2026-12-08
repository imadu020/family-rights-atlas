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

/* --- couple checker (Wave C): two partners x one destination --- */
ok("couple run deep-equals the two individual check() outputs", () => {
  const res = api.coupleCheck("germany", "bachelor", "phd");
  assert.ok(res);
  assert.deepStrictEqual(res.a, api.check("germany", "bachelor"));
  assert.deepStrictEqual(res.b, api.check("germany", "phd"));
  assert.strictEqual(res.dest, api.check("germany", "bachelor").dest);
  // seeded pair where the two verdicts genuinely differ
  const res2 = api.coupleCheck("united-kingdom", "bachelor", "phd");
  assert.deepStrictEqual(res2.a, api.check("united-kingdom", "bachelor"));
  assert.deepStrictEqual(res2.b, api.check("united-kingdom", "phd"));
  assert.notDeepStrictEqual(res2.a, res2.b);
  // invalid input yields no couple result at all
  assert.strictEqual(api.coupleCheck("atlantis", "phd", "phd"), null);
  assert.strictEqual(api.coupleCheck("spain", "phd", "kindergarten"), null);
});

ok("couple run matches individual check() for every destination and level pair", () => {
  for (const destId of Object.keys(api.DESTS))
    for (const [la] of api.LEVELS)
      for (const [lb] of api.LEVELS) {
        const res = api.coupleCheck(destId, la, lb);
        assert.deepStrictEqual(res.a, api.check(destId, la), destId + "/" + la);
        assert.deepStrictEqual(res.b, api.check(destId, lb), destId + "/" + lb);
      }
});

ok("combined line is composed ONLY of the two verdicts' own note fields", () => {
  for (const destId of Object.keys(api.DESTS))
    for (const [la] of api.LEVELS)
      for (const [lb] of api.LEVELS) {
        const res = api.coupleCheck(destId, la, lb);
        const a = api.check(destId, la), b = api.check(destId, lb);
        assert.ok(res.combined.includes(a.note), destId + "/" + la);
        assert.ok(res.combined.includes(b.note), destId + "/" + lb);
        if (a.note === b.note) {
          // 8 Dec 2026: identical notes are shown once, not repeated
          // word-for-word (previously the same note printed twice)
          assert.strictEqual(res.combined, a.note);
        } else {
          assert.strictEqual(res.combined, a.note + " " + b.note);
          assert.strictEqual(res.combined.replace(a.note, "").replace(b.note, ""), " ");
        }
      }
});

/* --- 8 Dec 2026: sources, guides, exceptions, corrected facts --- */
ok("every destination carries an official source and a guide page", () => {
  for (const destId of Object.keys(api.DESTS)) {
    const r = api.check(destId, "phd");
    assert.ok(r.source && /^https:\/\//.test(r.source[1]), destId + " source");
    assert.ok(r.guide && r.guide.startsWith("/"), destId + " guide");
    assert.strictEqual(api.SOURCES[destId], r.source);
    assert.strictEqual(api.GUIDES[destId], r.guide);
  }
});

ok("exceptions (watch) surface exactly where a class flips a 'no'", () => {
  for (const lvl of ["bachelor", "taught-short", "taught-long"])
    assert.ok(api.check("united-kingdom", lvl).watch.includes("Government sponsorship"), "UK " + lvl);
  assert.ok(api.check("canada", "bachelor").watch.includes("professional degree"));
  assert.ok(api.check("canada", "taught-short").watch.includes("professional degree"));
  assert.ok(api.check("new-zealand", "bachelor").watch.includes("Green List"));
  assert.ok(api.check("australia", "bachelor").watch.includes("Pacific Island"));
  // and a plain yes carries no watch line
  assert.strictEqual(api.check("germany", "phd").watch, null);
});

ok("corrected facts (8 Dec 2026 re-verification)", () => {
  const ie = api.check("ireland", "phd");
  assert.ok(ie.funds.includes("€10,000"), "Ireland figure is EUR 10,000 (ISD)");
  assert.ok(!ie.funds.includes("€12,000"), "old EUR 12,000 figure is gone");
  const au = api.check("australia", "phd");
  assert.ok(au.note.includes("coursework"), "Australia: coursework master's partners unlimited");
  assert.ok(au.note.includes("course breaks"), "Australia: family cap applies in breaks");
  assert.strictEqual(api.CHECKED_DATE, "8 December 2026");
});

/* --- printable comparison dossier (Wave C) --- */
ok("dossier renders exactly the saved comparisons, with date + disclaimer", () => {
  const keys = ["germany|bachelor", "spain|phd", "denmark|taught-short"];
  const d = api.dossierData(keys);
  assert.deepStrictEqual(d.rows, api.comparisonRows(keys));
  assert.strictEqual(d.rows.length, keys.length);
  for (const row of d.rows) {
    const [destId, levelId] = row.key.split("|");
    const r = api.check(destId, levelId);
    assert.strictEqual(row.note, r.note);   // verbatim
    assert.strictEqual(row.funds, r.funds); // verbatim
  }
  assert.strictEqual(d.checked, api.CHECKED_DATE);
  assert.ok(d.checked.length > 0);
  assert.ok(d.disclaimer.includes("not legal advice"));
  assert.ok(d.disclaimer.includes(d.checked));
  assert.deepStrictEqual(api.dossierData([]).rows, []);
});

ok("built homepage carries the couple checker + dossier print surface", () => {
  const fs = require("fs");
  const html = fs.readFileSync(__dirname + "/../index.html", "utf8");
  for (const id of ["fr-couple-dest", "fr-couple-level-a", "fr-couple-level-b", "fr-couple-result", "my-comparisons"])
    assert.ok(html.includes('id="' + id + '"'), id);
  const css = fs.readFileSync(__dirname + "/../assets/css/style.css", "utf8");
  assert.ok(css.includes("@media print"), "print CSS present");
  assert.ok(css.includes("#my-comparisons"), "print CSS targets the dossier");
  const js = fs.readFileSync(__dirname + "/../assets/js/tool.js", "utf8");
  assert.ok(js.includes("Print comparison dossier"), "print button rendered");
  assert.ok(js.includes("window.print()"), "print is the export surface");
});

console.log("\n" + passed + " tests passed");
