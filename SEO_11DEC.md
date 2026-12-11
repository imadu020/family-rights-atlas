# Family Rights Atlas — Enhancement + SEO/Query Pass (11 Dec 2026)

Site: https://family-rights-atlas.pages.dev · Repo: imadu020/family-rights-atlas (master)
Live GSC/Bing query data: **PARKED** — websites-account login unavailable, so this pass used
keyword/competitor research instead. No query volumes are claimed; zeros stay zeros.
Facts remain checked 8 Dec 2026 (REVIEW_8DEC.md); this pass added **no new legal facts** —
every new surface is derived from the already-verified checker data in `assets/js/tool.js`.

## Deep review finding that drove the pass
The site's moat — 60 checked verdicts (15 destinations × 4 levels) — was **JS-only**:
search engines and no-JS visitors could not read a single verdict. Competitors ranking
for the money queries (VisaBoards "Countries That Allow Spouse on Student Visa",
HS Global / EEC / Khokhar spouse comparisons, BorderNBridges Pakistan family guides,
funds calculators at countrypilot/degreefuel) all rank with **static comparison tables**
— several already stale/wrong on Australia Oct 2026 and Denmark. Gap closed below
without copying their lead-gen or stale content.

## Queries targeted (evidence: competitor pages ranking for them, read 11 Dec)
1. "countries that allow spouse on student visa" — NEW `/countries-that-allow-spouse-on-student-visa/`
2. "can my spouse work on a student visa / which country allows spouse to work" — NEW `/can-my-spouse-work-on-a-student-visa/`
3. "how much money to show for spouse/dependant student visa + calculator" — `/extra-funds-table/` rebuilt as calculator + table
4. "can I bring my wife/husband/family on a student visa" (UK/Canada/Australia variants) — homepage checker + matrix internal links
5. "study abroad with spouse / with family, taught master's" — existing `/taught-masters-with-family/` now linked from both new pages

## Changes shipped
- **All-countries matrix page**: full 15×4 static table (come + spouse-work chips),
  generated at build time from `tool.js` data (single source of truth, zero drift),
  level-highlight filter (progressive enhancement — table readable without JS),
  level-by-level short answers with computed counts, FAQ + FAQPage schema matching
  visible text, guide + checker-preselect links per row, standard ad slots.
- **Spouse-work page**: work rights grouped yes/limited/no/closed per level (computed
  from the same data), "together on one income" trap section (USA F-2, Spain,
  Netherlands, France, Japan 28h), FAQ + schema, internal links.
- **Dependant funds calculator** on `/extra-funds-table/` (query-led title/H1):
  live-preview calculator for the 7 destinations with a published numeric formula
  (UK £845/£680 capped 9 months, Canada family ladder + CAD 6,318 beyond 7,
  Australia partner/child/schooling, Sweden, Spain IPREM, Finland Helsinki rates,
  Denmark PhD DKK 7,426 capped 12 months). The other 8 destinations return an honest
  "no fixed figure" verdict with the verified funds text — never an invented number.
  Worked example on page: UK London spouse+child = 2 × £845 × 9 = **£15,210**.
- **SEO fixes fleet-of-one**: og:image:alt + twitter:image on every page; "All countries"
  nav entry; homepage internal links to both new pages + calculator; sitemap 24 URLs
  with honest lastmod (2026-12-11 only for changed/added pages); all titles ≤60,
  descriptions ≤160, unique; all JSON-LD parses; 0 broken internal links (audited).
- **Ads**: `assets/js/ads.js` byte-untouched; new pages get the standard slots only
  (728 top / in-content 300 / bottom 300+Native via existing loader); no popunder/
  social bar, no new keys, one Native per site preserved.
- **Halal**: no gambling/alcohol/astrology/dating/adult/riba content anywhere. Legal
  disclaimer + check date visible on both new pages and in calculator results.

## Own-result verification (release-blocking test)
- Headless Chromium (local build): funds page default state renders **"£15,210 extra"**
  with breakdown — exactly the worked example and the 8 Dec corrected UK total.
- Checker regression: `/?dest=canada` preselects and renders cannot-come + professional-
  degree exception. Matrix + funds screenshots at 360px and 1280px: no horizontal
  overflow, nav wraps, chips readable, sticky first column on matrix.
- Tests 18 → **23/23 PASS** (calculator rates/caps/ladder, honest-refusal countries,
  static matrix completeness).

## Deferrals (honest)
- How-to-apply layer per country (fees/documents/processing times) — still ranked next;
  not added without per-country official re-verification.
- Coverage tail (Austria, Malaysia, etc. seen on competitor tables) — not added from
  competitor claims; needs official-source verification first.
- Rendered-device pass on a physical phone remains owner-owed.
- GSC query data parked until websites login returns; re-run query pass with real data then.

## Top how-to queries for the tutorial-video lane
1. How to check if your spouse can come on your student visa (UK, Canada, Australia compared)
2. How much extra money to show for a spouse and child on a UK student visa (£15,210 worked example)
3. How to check if your spouse can work while you study abroad
4. How to bring your family on a taught master's — countries that still allow it
5. How to calculate dependant proof of funds for Canada by family size

## Commit / live / IndexNow
- Commit: see git log (this file ships in the same commit).
- Live URLs: https://family-rights-atlas.pages.dev/countries-that-allow-spouse-on-student-visa/ ·
  https://family-rights-atlas.pages.dev/can-my-spouse-work-on-a-student-visa/ ·
  https://family-rights-atlas.pages.dev/extra-funds-table/
- IndexNow: submitted changed URLs after live verification (result in parent report).
