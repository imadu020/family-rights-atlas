# Family Rights Atlas

**Can your family come on your student visa?** A free checker covering
15 destinations × 4 study levels (60 checked combinations): can they come,
can your spouse work, and what extra funds must you show — read against
official immigration sources, dated on every page. General information,
not legal advice.

Live: https://family-rights-atlas.pages.dev

## Pages

- [Family checker](https://family-rights-atlas.pages.dev/) — pick destination + course
- [Countries that allow a spouse on a student visa](https://family-rights-atlas.pages.dev/countries-that-allow-spouse-on-student-visa/) — all 15 × 4 matrix
- [Can bachelor students bring a spouse?](https://family-rights-atlas.pages.dev/can-bachelor-students-bring-spouse/) — the fewest-options level, honestly mapped
- [Best countries for PhD students with family](https://family-rights-atlas.pages.dev/best-countries-phd-students-with-family/) — the widest-choice level
- [Can my spouse work on a student visa?](https://family-rights-atlas.pages.dev/can-my-spouse-work-on-a-student-visa/)
- [Dependant extra-funds calculator](https://family-rights-atlas.pages.dev/extra-funds-table/)
- [Taught master's with a family](https://family-rights-atlas.pages.dev/taught-masters-with-family/)
- [2024–2026 change log](https://family-rights-atlas.pages.dev/change-log-2024-2026/) — UK, Canada, Australia, Denmark, and Finland's 5 April 2027 one-year family wait

## Build

Static site. `python3 build.py` regenerates every page from the checker
data in `assets/js/tool.js` (single source of truth). Tests:
`node tests/tool.test.js && node tests/bachelor.test.js`.

Free, no sign-up; the checker runs in your browser.
