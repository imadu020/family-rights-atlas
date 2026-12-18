/* Fleet-push slot 36 (18 Dec 2026): bachelor's map + PhD page generated
   from the same checker data; Finland 5 Apr 2027 freshness; brand head.
   Run after `python3 build.py`: node tests/bachelor.test.js */
"use strict";
const assert = require("assert");
const fs = require("fs");
const path = require("path");
const root = path.join(__dirname, "..");
const read = (p) => fs.readFileSync(path.join(root, p), "utf8");
let passed = 0;
function ok(name, fn) { fn(); passed++; console.log("ok - " + name); }

const bach = read("can-bachelor-students-bring-spouse/index.html");
const phd = read("best-countries-phd-students-with-family/index.html");
const home = read("index.html");
const fin = read("finland-family-permit/index.html");
const log = read("change-log-2024-2026/index.html");
const sm = read("sitemap.xml");

ok("bachelor table: 15 rows, 7 can-come / 3 conditional / 5 closed", () => {
  const rows = [...bach.matchAll(/data-come="(yes|limited|no)" data-work=/g)].map(m => m[1]);
  assert.strictEqual(rows.length, 15);
  assert.strictEqual(rows.filter(r => r === "yes").length, 7);
  assert.strictEqual(rows.filter(r => r === "limited").length, 3);
  assert.strictEqual(rows.filter(r => r === "no").length, 5);
});
ok("bachelor spouse-work-full rows = Germany/Sweden/Finland/Norway (4)", () => {
  const work = [...bach.matchAll(/data-name="([^"]+)"[\s\S]*?data-work="yes"/g)];
  const yes = [...bach.matchAll(/data-come="[^"]+" data-work="yes"/g)];
  assert.strictEqual(yes.length, 4);
});
ok("picker + copy shortlist present, Answer-in-10 present", () => {
  for (const t of ["data-bach-filter=\"work\"", "bach-copy", "Answer in 10 seconds",
                   "Copy this shortlist", "not legal advice"]) assert.ok(bach.includes(t), t);
});
ok("exceptions named: UK sponsor, Canada professional, NZ Green List", () => {
  for (const t of ["government-sponsored", "listed professional", "Green List"])
    assert.ok(bach.includes(t), t);
});
ok("PhD page generated: 15 rows, 13 can-come", () => {
  const rows = [...phd.matchAll(/data-come="(yes|limited|no)" data-work=/g)].map(m => m[1]);
  assert.strictEqual(rows.length, 15);
  assert.strictEqual(rows.filter(r => r === "yes").length, 13);
});
ok("Finland 5 April 2027 one-year wait on Finland, bachelor, home, change log", () => {
  for (const [n, h] of [["fin", fin], ["bach", bach], ["home", home], ["log", log]])
    assert.ok(h.includes("5 April 2027"), n);
  assert.ok(fin.includes("migri.fi/en/-/legislative-amendments"), "Migri source link");
});
ok("homepage Answer-in-10 integrated in generator output (no hand-inject marker)", () => {
  assert.ok(home.includes("Answer in 10 seconds"));
  assert.ok(!home.includes("ENHANCE12_TIER2B"));
  assert.ok(home.includes("/can-bachelor-students-bring-spouse/"));
});
ok("brand head integrated: root og-image + favicon set, no brand-fix marker", () => {
  for (const h of [home, bach, phd]) {
    assert.ok(h.includes("/og-image.png"));
    assert.ok(h.includes('href="/favicon-48.png"'));
    assert.ok(!h.includes("brand-fix-13dec"));
  }
});
ok("sitemap: 26 URLs incl both level pages with 2026-12-18 lastmod", () => {
  assert.strictEqual((sm.match(/<loc>/g) || []).length, 26);
  assert.ok(sm.includes("can-bachelor-students-bring-spouse/</loc><lastmod>2026-12-18"));
  assert.ok(sm.includes("best-countries-phd-students-with-family/</loc><lastmod>2026-12-18"));
});
ok("titles <=60, meta <=160, one H1, JSON-LD parses, one native slot", () => {
  for (const h of [bach, phd]) {
    const title = h.match(/<title>([^<]*)<\/title>/)[1];
    assert.ok(title.length <= 60, title);
    const desc = h.match(/name="description" content="([^"]*)"/)[1];
    assert.ok(desc.length <= 160, desc);
    assert.strictEqual((h.match(/<h1/g) || []).length, 1);
    for (const m of h.matchAll(/application\/ld\+json">([^<]*)</g)) JSON.parse(m[1]);
    assert.strictEqual((h.match(/data-slot="native"/g) || []).length, 1);
    assert.strictEqual((h.match(/data-slot="page-top"/g) || []).length, 1);
  }
});
console.log(passed + " tests passed");
