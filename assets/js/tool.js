/* Family Rights Atlas — can your family come on a student visa?
   Pure logic exported for headless tests; DOM wiring in the browser only.
   Rules from official immigration sources (GOV.UK, IRCC, Home Affairs,
   BAMF/auswaertiges-amt, US State Dept, Irish ISD, IND, INZ, ISA Japan,
   Migrationsverket, Spanish BOE), checked 5 Dec 2026, re-verified
   8 Dec 2026; volatile UK/Canada/Australia/Denmark/Finland rules
   re-verified 20 Dec 2026 against official sources (see REVIEW_8DEC.md and the change log for the corrections).
   come: yes | limited | no.  work: yes | limited | no | na.
   R()'s optional 4th field, watch, is an exception that can flip the
   headline answer for a defined class of student — rendered as its own
   line so a "no" is never the whole story where an exception exists. */
(function () {
  "use strict";

  var LEVELS = [
    ["bachelor", "Bachelor’s degree"],
    ["taught-short", "Taught master’s (under 16 months)"],
    ["taught-long", "Taught master’s (16 months or more)"],
    ["phd", "Research master’s / PhD"]
  ];

  function R(come, work, note, watch) { return { come: come, work: work, note: note, watch: watch || null }; }

  /* The guide page on this site for each destination (where one exists),
     and the official source each verdict is checked against. Rendered in
     every verdict so the trust claim has a click behind it. URLs live-
     verified 8 Dec 2026 (REVIEW_8DEC.md). */
  var GUIDES = {
    "united-kingdom": "/uk-dependants-2024/", "canada": "/canada-sowp-2025/",
    "australia": "/australia-october-2026/", "germany": "/germany-family-reunification/",
    "united-states": "/usa-f2-rules/", "denmark": "/denmark-october-2026/",
    "finland": "/finland-family-permit/", "norway": "/norway-family-immigration/",
    "ireland": "/ireland-student-dependants/", "france": "/france-student-family/",
    "netherlands": "/netherlands-student-partner/", "new-zealand": "/new-zealand-student-family/",
    "japan": "/japan-dependant-status/", "sweden": "/sweden-student-family/",
    "spain": "/spain-student-family-stay/"
  };
  var SOURCES = {
    "united-kingdom": ["GOV.UK — Student visa: your partner and children", "https://www.gov.uk/student-visa/family-members"],
    "canada": ["IRCC — Help your spouse or common-law partner work in Canada", "https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/help-your-spouse-common-law-partner-work-canada.html"],
    "australia": ["Department of Home Affairs — Student visa (subclass 500)", "https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500"],
    "germany": ["Make it in Germany — family reunification", "https://www.make-it-in-germany.com/en/visa-residence/family-reunification"],
    "united-states": ["US Department of State — Student visa", "https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html"],
    "ireland": ["Immigration Service Delivery — coming to study in Ireland", "https://www.irishimmigration.ie/coming-to-study-in-ireland/"],
    "france": ["France-Visas — the official French visa portal", "https://france-visas.gouv.fr/en/"],
    "netherlands": ["IND — residence permit for partner", "https://ind.nl/en/residence-permits/family-and-partner/residence-permit-for-partner"],
    "new-zealand": ["Immigration New Zealand — Partner of a Student Work Visa", "https://www.immigration.govt.nz/visas/partner-of-a-student-work-visa/"],
    "japan": ["Immigration Services Agency of Japan — Dependent status", "https://www.moj.go.jp/isa/applications/status/dependent.html"],
    "sweden": ["Swedish Migration Agency — studying in Sweden", "https://www.migrationsverket.se/en/you-want-to-apply/study.html"],
    "spain": ["BOE — Real Decreto 1155/2024 (Reglamento de Extranjería)", "https://www.boe.es/buscar/act.php?id=BOE-A-2024-24099"],
    "finland": ["Migri — income requirement for family members", "https://migri.fi/en/income-requirement"],
    "norway": ["UDI — want to apply: family immigration", "https://www.udi.no/en/want-to-apply/family-immigration/"],
    "denmark": ["SIRI / New to Denmark — accompanying family members", "https://nyidanmark.dk/en-GB/You-want-to-apply/Family/Accompanying-family-members"]
  };

  var DESTS = {
    "united-kingdom": { name: "United Kingdom",
      funds: "Per dependant: £845 per month (London) or £680 per month (outside London), for up to 9 months — held 28 days like your own funds.",
      by: {
        bachelor: R("no", "na", "Since 1 January 2024, only research-based postgraduate students and government-sponsored students can bring dependants. A bachelor’s student cannot.", "Government sponsorship flips this: a government-sponsored student starting a course that lasts longer than 6 months CAN bring dependants, at any level."),
        "taught-short": R("no", "na", "A taught master’s no longer qualifies, however strong the university. Only research-based higher degrees (RQF level 7+, at least 9 months) and government-sponsored courses lasting longer than 6 months qualify.", "Government sponsorship flips this: a government-sponsored student starting a course that lasts longer than 6 months CAN bring dependants, even on a taught course."),
        "taught-long": R("no", "na", "Length does not rescue a taught course: the UK test is research-based, not duration. Only research degrees and government sponsorship qualify.", "Government sponsorship flips this: a government-sponsored student starting a course that lasts longer than 6 months CAN bring dependants, even on a taught course."),
        phd: R("yes", "yes", "PhD and other research-based higher-degree students (RQF 7+, 9+ months) can bring a partner and children. A dependant partner can usually work full-time (some jobs, like professional sportsperson, are excluded).") } },
    canada: { name: "Canada",
      funds: "Outside Quebec, your proof of funds rises with family size — the federal living-cost table runs from CAD 23,448 (you alone) to CAD 62,054 (family of 7) for applications from 1 September 2026, before tuition and travel. Quebec sets its own amounts.",
      by: {
        bachelor: R("no", "na", "Since 21 January 2025, open work permits for spouses are limited to master’s (16+ months), doctoral and listed professional programmes. A bachelor’s student’s spouse is outside the measure.", "A listed professional degree flips this: spouses of students in listed professional programmes (dentistry, law, medicine, optometry, pharmacy, veterinary medicine, nursing, education and engineering) or an IRCC eligible programme DO qualify — if that is your programme, the answer is yes."),
        "taught-short": R("no", "na", "A master’s under 16 months no longer qualifies your spouse for an open work permit since 21 January 2025.", "A listed professional degree flips this: spouses of students in listed professional programmes (dentistry, law, medicine, optometry, pharmacy, veterinary medicine, nursing, education and engineering) or an IRCC eligible programme DO qualify, whatever the programme length."),
        "taught-long": R("yes", "yes", "A master’s programme of 16 months or longer qualifies: your spouse can apply for an open work permit (SOWP). Note: dependent children are no longer eligible under the family work-permit measure — children apply on their own status."),
        phd: R("yes", "yes", "Doctoral students qualify for spousal open work permits. Dependent children are no longer covered by the family measure and apply separately.") } },
    australia: { name: "Australia",
      funds: "Where family can be included: partner adds A$10,394 a year, each child A$4,449, plus A$13,502 a year for a school-age child, to the A$29,710 base.",
      by: {
        bachelor: R("no", "na", "From 2 October 2026, including family on a student visa is restricted to listed exemptions (such as PhD and certain sponsored or scholarship students). A bachelor’s student is generally outside them, and adding family later as subsequent entrants is closed.", "Check the full exemption list before concluding: DFAT/Defence-sponsored students, foreign-government scholarship recipients, eligible Pacific and ASEAN students, and — in defined completion/provider-default cases — family already included on a current visa. Exempt family must apply at the same time and from the same location as you."),
        "taught-short": R("no", "na", "From 2 October 2026, family inclusion is limited to exemptions. A taught master’s is generally not one of them — check the exemption list for sponsored and scholarship cases.", "Check the full exemption list before concluding: DFAT/Defence-sponsored students, foreign-government scholarship recipients, eligible Pacific and ASEAN students, and — in defined completion/provider-default cases — family already included on a current visa. Exempt family must apply at the same time and from the same location as you."),
        "taught-long": R("no", "na", "Duration does not change the October 2026 position: outside the exemptions, family cannot be added, and subsequent-entrant applications are closed.", "Check the full exemption list before concluding: DFAT/Defence-sponsored students, foreign-government scholarship recipients, eligible Pacific and ASEAN students, and — in defined completion/provider-default cases — family already included on a current visa. Exempt family must apply at the same time and from the same location as you."),
        phd: R("yes", "yes", "PhD students sit inside the exemptions and can include family. Partner work rights (Home Affairs condition 8104): family members of a master’s or doctorate student can work unlimited hours once the student has started the course. For other exemption routes, read the work condition on the actual grant — do not assume a cap from a summary.") } },
    germany: { name: "Germany",
      funds: "No fixed family figure: you must show the household’s livelihood is secured and housing is adequate — your blocked account covers you; your family’s costs must be covered on top.",
      by: {
        bachelor: R("yes", "yes", "Family reunification is open to students at every level: your spouse applies for a family-reunification residence permit, and that permit allows unrestricted work in Germany."),
        "taught-short": R("yes", "yes", "Your spouse can join you and may work without restriction on the family permit. You must show secured livelihood and adequate housing for the household."),
        "taught-long": R("yes", "yes", "Your spouse can join you and may work without restriction on the family permit. You must show secured livelihood and adequate housing for the household."),
        phd: R("yes", "yes", "Your spouse can join you and may work without restriction. Doctoral candidates on researcher or employment routes have even smoother family rights.") } },
    "united-states": { name: "United States (F-2)",
      funds: "No national figure: your school sets the dependant amounts on your I-20 — a spouse and each child add a stated sum to your funding evidence.",
      by: {
        bachelor: R("yes", "no", "Your spouse and unmarried children under 21 can join you on F-2 at any study level. The hard line: an F-2 spouse may never work in the US — no exceptions, no part-time route."),
        "taught-short": R("yes", "no", "F-2 dependants can accompany you. Your spouse cannot work at all on F-2; children may attend school full-time."),
        "taught-long": R("yes", "no", "F-2 dependants can accompany you. Your spouse cannot work at all on F-2; children may attend school full-time."),
        phd: R("yes", "no", "F-2 dependants can accompany you for the whole doctorate. Your spouse still cannot work on F-2 — families plan around this from day one.") } },
    ireland: { name: "Ireland",
      funds: "Where dependants are permitted at all, you must show funds for the whole household on top of the €10,000-a-year student living figure (Immigration Service Delivery).",
      by: {
        bachelor: R("no", "na", "Ireland generally does not permit dependants of students, outside limited cases such as PhD study and some government-sponsored programmes."),
        "taught-short": R("no", "na", "Student dependants are generally not permitted in Ireland; a taught master’s is not one of the limited exceptions."),
        "taught-long": R("no", "na", "Length does not change it: outside PhD and certain sponsored cases, student dependants are not permitted."),
        phd: R("yes", "limited", "PhD students fall inside Ireland’s limited exceptions and can apply to bring family. A partner’s permission to work depends on the stamp granted — check the current ISD guidance before relying on it.") } },
    france: { name: "France",
      funds: "No dependant amount exists on the student route — a spouse on a visitor visa must show their own resources.",
      by: {
        bachelor: R("limited", "no", "France has no dependant visa attached to a student visa. A spouse usually applies for a long-stay visitor visa in their own right — which carries no right to work."),
        "taught-short": R("limited", "no", "No automatic family route exists for students. Your spouse’s realistic options are a visitor long-stay visa (no work) or a status of their own."),
        "taught-long": R("limited", "no", "No automatic family route exists for students, whatever the course length. A spouse usually comes as a visitor, without work rights."),
        phd: R("limited", "limited", "Doctoral candidates hosted under a research agreement can fall under the Talent Passport family route instead — worth checking, as it does carry family and work rights. On the plain student visa, a spouse is a visitor without work rights.") } },
    netherlands: { name: "Netherlands",
      funds: "The IND’s 2026 study norm for higher education is €1,130.77 a month for the student. A partner application carries its own IND income requirement, published half-yearly in the IND required-amounts table — check the current figure before you apply.",
      by: {
        bachelor: R("limited", "no", "Family reunification is possible for students who meet the IND income requirement — you must prove sufficient, sustainable means for the household, which is the real barrier on a student budget. The hard line, per the IND: a partner of a student is not allowed to work in the Netherlands."),
        "taught-short": R("limited", "no", "Possible if you meet the IND income norm for the household. But plan on one income: the IND states a student’s partner is not allowed to work."),
        "taught-long": R("limited", "no", "Possible if you meet the IND income norm for the household. A partner’s permit does not allow work while you hold a study permit."),
        phd: R("limited", "no", "Possible if the household meets the IND income norm; employed PhD candidates usually clear it through salary. Note the IND rule: the partner of a study-permit holder is not allowed to work — a researcher-permit route is different, so check which permit you actually hold.") } },
    "new-zealand": { name: "New Zealand",
      funds: "You must show funds for yourself plus support for your family for the first year, at the rates Immigration New Zealand publishes.",
      by: {
        bachelor: R("limited", "no", "A partner can usually only come on a visitor visa at bachelor’s level — the Partner of a Student Work Visa is reserved for higher and Green List qualifications. A visitor cannot work.", "A Green List qualification flips this: if your bachelor’s is a Green List qualification, your partner CAN apply for the Partner of a Student Work Visa with open work rights."),
        "taught-short": R("yes", "yes", "A master’s is level 9: your partner can apply for a Partner of a Student Work Visa and work in any job. Children can apply as dependants."),
        "taught-long": R("yes", "yes", "Your partner can apply for a Partner of a Student Work Visa with open work rights. Children can apply as dependants."),
        phd: R("yes", "yes", "Your partner can apply for a Partner of a Student Work Visa with open work rights, and PhD students pay domestic-level fees — the strongest family package in this guide.") } },
    japan: { name: "Japan",
      funds: "No single national figure: your university and immigration look for stable support for the household, evidenced over several months.",
      by: {
        bachelor: R("yes", "limited", "Your spouse and children can hold Dependant status. A dependant spouse may work up to 28 hours a week after receiving permission to engage in other activities."),
        "taught-short": R("yes", "limited", "Dependant status is available; your spouse may work up to 28 hours a week with the activity permission."),
        "taught-long": R("yes", "limited", "Dependant status is available; your spouse may work up to 28 hours a week with the activity permission."),
        phd: R("yes", "limited", "Dependant status is available; your spouse may work up to 28 hours a week with the activity permission.") } },
    sweden: { name: "Sweden",
      funds: "For 2026 applications the Migration Agency maintenance requirement is SEK 10,656 a month for you, plus SEK 4,440 a month for a spouse or cohabiting partner and SEK 2,664 a month for each child.",
      by: {
        bachelor: R("yes", "yes", "Family members can get residence permits alongside a student permit, and accompanying family members are generally allowed to work in Sweden."),
        "taught-short": R("yes", "yes", "Your family can apply with you; family members are generally allowed to work. The household maintenance requirement is the test to pass."),
        "taught-long": R("yes", "yes", "Your family can apply with you; family members are generally allowed to work. The household maintenance requirement is the test to pass."),
        phd: R("yes", "yes", "Doctoral students’ families can accompany them, and family members are generally allowed to work.") } },
    spain: { name: "Spain",
      funds: "IPREM-based, per the Spanish Ministry of Inclusion: you show 100% of IPREM (€600 a month), plus 75% of IPREM (€450 a month) for the first family member and 50% (€300 a month) for each additional family member.",
      by: {
        bachelor: R("yes", "no", "Under Spain’s immigration regulation in force since 20 May 2025 (Royal Decree 1155/2024), family members of higher-education students can be granted a stay to accompany them — but that family stay does not authorise them to work. Earlier versions of this page said the opposite; the current official text does not give family members work rights."),
        "taught-short": R("yes", "no", "Higher-education students’ families can accompany them under the 2025 regulation — and the family stay carries no right to work. A spouse who wants to work needs a route of their own."),
        "taught-long": R("yes", "no", "Higher-education students’ families can accompany them under the 2025 regulation — and the family stay carries no right to work."),
        phd: R("yes", "no", "Families of doctoral students can accompany them under the 2025 regulation — and the family stay carries no right to work.") } },
    finland: { name: "Finland",
      funds: "Migri’s income requirement: €800 a month for you as the student, plus — in the Helsinki metropolitan area — €610 a month for a spouse, €610 for the first child and €480 for the second child. The spouse and child amounts are lower in Migri’s other municipality groups (€550/€520 for a spouse).",
      by: {
        bachelor: R("yes", "yes", "Your spouse, registered or cohabiting partner and children under 18 can apply for a residence permit on the basis of family ties. A family-ties permit gives an unrestricted right to work in Finland. The household must meet Migri’s income requirement, and your family’s application is decided after yours.", "From 5 April 2027 (Migri): for family applications submitted on or after that date, you must generally have lived in Finland on a residence permit for at least one year before a family permit can be granted, and maximum processing rises from 3 to 9 months. Applications before 5 April 2027 stay under the earlier rule."),
        "taught-short": R("yes", "yes", "Your family can apply on the basis of family ties, and a family member’s permit carries an unrestricted right to work. Family members of higher-education degree students can be granted a continuous A permit.", "From 5 April 2027 (Migri): for family applications submitted on or after that date, you must generally have lived in Finland on a residence permit for at least one year before a family permit can be granted, and maximum processing rises from 3 to 9 months. Applications before 5 April 2027 stay under the earlier rule."),
        "taught-long": R("yes", "yes", "Your family can apply on the basis of family ties, and a family member’s permit carries an unrestricted right to work. The test is the household income requirement.", "From 5 April 2027 (Migri): for family applications submitted on or after that date, you must generally have lived in Finland on a residence permit for at least one year before a family permit can be granted, and maximum processing rises from 3 to 9 months. Applications before 5 April 2027 stay under the earlier rule."),
        phd: R("yes", "yes", "Your family can apply on the basis of family ties, and a family member’s permit carries an unrestricted right to work.", "From 5 April 2027 (Migri): for family applications submitted on or after that date, you must generally have lived in Finland on a residence permit for at least one year before a family permit can be granted, and maximum processing rises from 3 to 9 months. Applications before 5 April 2027 stay under the earlier rule.") } },
    norway: { name: "Norway",
      funds: "UDI’s checklist for family immigration with a student sets the sponsor’s income at at least NOK 368,683 a year before tax, documented for example by a loan/grant statement or a bank statement from a Norwegian account.",
      by: {
        bachelor: R("yes", "yes", "If you hold a study permit for a university or university college, your spouse or cohabitant and children can apply for a family immigration permit — other study-permit types, such as folk high school, do not qualify. UDI states that a person granted a residence permit to live with a spouse in Norway can work in Norway."),
        "taught-short": R("yes", "yes", "University and university-college students can be joined by a spouse or cohabitant and children through family immigration, if the income requirement is met. A spouse on a family immigration permit can work in Norway."),
        "taught-long": R("yes", "yes", "University and university-college students can be joined by family through family immigration, if the income requirement is met. A spouse on a family immigration permit can work in Norway."),
        phd: R("yes", "yes", "University and university-college students — doctoral candidates included — can be joined by family through family immigration, if the income requirement is met. A spouse on a family immigration permit can work in Norway.") } },
    denmark: { name: "Denmark",
      funds: "Where family can still come (PhD families): SIRI requires the sponsor to show DKK 7,426 a month (2026 level) per accompanying family member, for up to 12 months. If the PhD student is employed and paid by a university or company, SIRI does not require this funds documentation.",
      by: {
        bachelor: R("no", "na", "From 1 October 2026, accompanying family members can no longer be granted a residence permit for students in state-approved bachelor’s programmes who apply on or after that date (SIRI). Transitional cases: if you applied before 1 October 2026, a spouse also had to apply before that date; a child under 18 can still apply afterwards.", "Turkish citizens covered by the EU–Turkey Association Agreement may still be granted accompanying-family permits — SIRI decides that class separately."),
        "taught-short": R("no", "na", "From 1 October 2026, accompanying family members can no longer be granted a residence permit for students in state-approved master’s programmes who apply on or after that date (SIRI). If you applied before 1 October 2026, your spouse also had to apply before that date; a child under 18 can still apply afterwards.", "Turkish citizens covered by the EU–Turkey Association Agreement may still be granted accompanying-family permits — SIRI decides that class separately."),
        "taught-long": R("no", "na", "From 1 October 2026, accompanying family members can no longer be granted a residence permit for students in state-approved master’s programmes who apply on or after that date (SIRI), whatever the programme’s length.", "Turkish citizens covered by the EU–Turkey Association Agreement may still be granted accompanying-family permits — SIRI decides that class separately."),
        phd: R("yes", "yes", "PhD students are not affected by the 1 October 2026 changes: your spouse, cohabiting or registered partner and children under 18 can still be granted a residence permit as accompanying family members, and SIRI states that permit gives the family member the right to work in Denmark, with no separate work permit needed.") } }
  };

  function check(destId, levelId) {
    var d = DESTS[destId];
    if (!d || !d.by[levelId]) return null;
    var r = d.by[levelId];
    return { destId: destId, dest: d.name, come: r.come, work: r.work, note: r.note, funds: d.funds,
             watch: r.watch || null, source: SOURCES[destId] || null, guide: GUIDES[destId] || null };
  }

  /* "My comparisons" — saved combinations, stored in the visitor's own
     browser (localStorage) only. Nothing is uploaded; no account.
     Rows are built exclusively from check()'s existing fields. */
  var SAVE_KEY = "fra-my-comparisons-v1";
  var COME_SHORT = { yes: "Can come", limited: "Possible — with conditions", no: "Cannot come on this route" };
  var WORK_SHORT = { yes: "Spouse can work", limited: "Spouse’s work rights are limited", no: "Spouse cannot work", na: "—" };

  function levelLabel(levelId) {
    for (var i = 0; i < LEVELS.length; i++) if (LEVELS[i][0] === levelId) return LEVELS[i][1];
    return levelId;
  }

  function parseSaved(raw) {
    try {
      var a = JSON.parse(raw || "[]");
      if (!Array.isArray(a)) return [];
      return a.filter(function (k) {
        var p = String(k).split("|");
        return p.length === 2 && !!DESTS[p[0]] && !!DESTS[p[0]].by[p[1]];
      });
    } catch (e) { return []; }
  }

  function loadSaved(storage) {
    try { return parseSaved(storage.getItem(SAVE_KEY)); } catch (e) { return []; }
  }

  function persistSaved(storage, list) {
    try { storage.setItem(SAVE_KEY, JSON.stringify(list)); } catch (e) { /* storage unavailable */ }
    return list;
  }

  function addSaved(storage, destId, levelId) {
    if (!check(destId, levelId)) return loadSaved(storage);
    var list = loadSaved(storage), key = destId + "|" + levelId;
    if (list.indexOf(key) === -1) list.push(key);
    return persistSaved(storage, list);
  }

  function removeSaved(storage, key) {
    return persistSaved(storage, loadSaved(storage).filter(function (k) { return k !== key; }));
  }

  function comparisonRows(list) {
    return list.map(function (key) {
      var p = String(key).split("|"), r = check(p[0], p[1]);
      if (!r) return null;
      return { key: key, dest: r.dest, level: levelLabel(p[1]),
               come: COME_SHORT[r.come], work: WORK_SHORT[r.work],
               note: r.note, funds: r.funds };
    }).filter(function (row) { return !!row; });
  }

  /* "Couple checker" (Wave C) — two partners, one destination. Each partner
     is run through the EXISTING check() with their own course level; the two
     verdicts are shown side by side. The combined line is ONLY the two
     verdicts' own note fields, verbatim, joined with a single space — no new
     wording, no new interpretation. If either verdict is missing, there is
     no couple result at all. */
  var CHECKED_DATE = "8 December 2026";
  var REVERIFIED = { "united-kingdom":1, "canada":1, "australia":1, "denmark":1, "finland":1 };
  var REVERIFIED_DATE = "20 December 2026";
  var NOT_LEGAL_ADVICE = "Checked " + CHECKED_DATE + " against official immigration sources. " +
    "Information, not legal advice — family cases turn on individual facts, and immigration offices decide.";

  function coupleCheck(destId, levelA, levelB) {
    var a = check(destId, levelA), b = check(destId, levelB);
    if (!a || !b) return null;
    /* Composed ONLY of the two verdicts' own note fields, verbatim. When
       both partners picked the same level the notes are identical, so the
       note is shown once — repeating it word-for-word added no meaning
       (8 Dec 2026 fix; previously it printed twice). */
    var combined = null;
    if (a.note && b.note) combined = (a.note === b.note) ? a.note : a.note + " " + b.note;
    return { dest: a.dest, a: a, b: b, combined: combined };
  }

  /* Printable comparison dossier (Wave C) — the print view of My
     Comparisons. Rows are exactly comparisonRows(): the saved comparisons,
     verbatim note/funds fields, plus the check date and the
     not-legal-advice line. Print is the export surface; there is no
     download. */
  function dossierData(list) {
    return { rows: comparisonRows(list), checked: CHECKED_DATE, disclaimer: NOT_LEGAL_ADVICE };
  }


  /* --- Dependant funds calculator (11 Dec 2026 SEO/query pass) ---
     ONLY countries with a published numeric per-family-member formula in
     the verified data above get a calculation. Every rate below is copied
     from the funds strings / extra-funds table checked 8 Dec 2026.
     Countries with no fixed figure return calculable:false with the
     verified funds text — never an invented number. */
  var CANADA_LADDER = [23448, 29192, 35888, 43572, 49419, 55736, 62054];
  function clampInt(v, lo, hi) { v = Math.floor(Number(v) || 0); return Math.max(lo, Math.min(hi, v)); }
  function money(sym, n) { return sym + n.toLocaleString("en-GB"); }
  function fundsCalc(input) {
    input = input || {};
    var dest = DESTS[input.country];
    if (!dest) return null;
    var spouse = !!input.spouse;
    var children = clampInt(input.children, 0, 10);
    var school = Math.min(clampInt(input.schoolChildren, 0, 10), children);
    var months = clampInt(input.months == null ? 12 : input.months, 1, 24);
    var family = (spouse ? 1 : 0) + children;
    var lines = [], total = 0, sym = "", period = "", note = "";
    function add(label, amount) { if (amount) { lines.push([label, amount]); total += amount; } }
    switch (input.country) {
      case "united-kingdom": {
        sym = "£"; var rate = input.london ? 845 : 680;
        var m = Math.min(months, 9); period = m + " month" + (m > 1 ? "s" : "") + (months > 9 ? " (UK caps dependant evidence at 9 months)" : "");
        add(family + " dependant(s) × " + money(sym, rate) + "/month × " + m + " months (" + (input.london ? "London" : "outside London") + ")", rate * m * family);
        note = "Held for 28 days, like your own funds. Only research-degree and government-sponsored students can bring dependants — see the UK guide.";
        break; }
      case "canada": {
        sym = "CAD "; var people = 1 + family;
        var famTotal = people <= 7 ? CANADA_LADDER[people - 1] : CANADA_LADDER[6] + (people - 7) * 6318;
        period = "one year, family of " + people + " (from 1 September 2026, outside Quebec)";
        add("Family living-cost table for " + people + " people", famTotal);
        add("Less: you alone (CAD 23,448)", -23448);
        total = famTotal - 23448;
        note = "Extra over studying alone. Tuition and travel sit on top. Each person beyond 7 adds CAD 6,318.";
        return { country: dest.name, calculable: true, lines: lines, total: total, familyTotal: famTotal,
                 totalLabel: money(sym, total) + " extra", period: period, note: note, funds: dest.funds };
      }
      case "australia":
        sym = "A$"; period = "per year";
        if (spouse) add("Partner", 10394);
        add(children + " child(ren) × A$4,449", children * 4449);
        add(school + " school-age child(ren) × A$13,502 schooling", school * 13502);
        note = "On top of the A$29,710 student base. Since 2 October 2026 family inclusion is exemptions-only — check you qualify first.";
        break;
      case "sweden":
        sym = "SEK "; period = "per month × " + months + " months";
        add("Spouse SEK 4,440/month × " + months, spouse ? 4440 * months : 0);
        add(children + " child(ren) × SEK 2,664/month × " + months, children * 2664 * months);
        note = "On top of SEK 10,656/month for you (2026 applications). Monthly extra: " + money(sym, (spouse ? 4440 : 0) + children * 2664) + ".";
        break;
      case "spain": {
        sym = "€"; period = "per month × " + months + " months";
        var monthly = family === 0 ? 0 : 450 + (family - 1) * 300;
        add("First family member €450/month (75% IPREM) × " + months, family ? 450 * months : 0);
        add(Math.max(0, family - 1) + " additional × €300/month (50% IPREM) × " + months, Math.max(0, family - 1) * 300 * months);
        note = "On top of €600/month (100% IPREM) for you. Monthly extra: " + money(sym, monthly) + ". The family stay carries no work right.";
        break; }
      case "finland": {
        sym = "€"; period = "per month × " + months + " months (Helsinki metropolitan area)";
        var childRates = [610, 480]; var cMonthly = 0;
        for (var i = 0; i < children; i++) cMonthly += i < 2 ? childRates[i] : 360;
        add("Spouse €610/month × " + months, spouse ? 610 * months : 0);
        add(children + " child(ren) (€610 first, €480 second, €360 each further) × " + months, cMonthly * months);
        note = "On top of €800/month for you. Spouse/child amounts are lower in Migri's other municipality groups (€550/€520 for a spouse). Monthly extra: " + money(sym, (spouse ? 610 : 0) + cMonthly) + ".";
        break; }
      case "denmark": {
        sym = "DKK "; var dm = Math.min(months, 12);
        period = "per month × " + dm + " months" + (months > 12 ? " (SIRI caps at 12 months)" : "");
        add(family + " family member(s) × DKK 7,426/month × " + dm, family * 7426 * dm);
        note = "PhD families only since 1 October 2026 (2026 level). Waived if the PhD student is salaried by a university or company.";
        break; }
      default:
        return { country: dest.name, calculable: false, lines: [], total: null, totalLabel: null,
                 period: "", note: "No fixed published figure to calculate — we will not invent one.", funds: dest.funds };
    }
    if (family === 0) { lines = [["No spouse or children selected", 0]]; total = 0; }
    return { country: dest.name, calculable: true, lines: lines, total: total,
             totalLabel: money(sym, total) + " extra", period: period, note: note, funds: dest.funds };
  }

  var api = { LEVELS: LEVELS, DESTS: DESTS, SOURCES: SOURCES, GUIDES: GUIDES, check: check, SAVE_KEY: SAVE_KEY,
              loadSaved: loadSaved, addSaved: addSaved, removeSaved: removeSaved,
              comparisonRows: comparisonRows, coupleCheck: coupleCheck,
              dossierData: dossierData, fundsCalc: fundsCalc, CHECKED_DATE: CHECKED_DATE, REVERIFIED: REVERIFIED, REVERIFIED_DATE: REVERIFIED_DATE,
              NOT_LEGAL_ADVICE: NOT_LEGAL_ADVICE };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }

  var COME = { yes: ["Your family can come", "v-allowed"], limited: ["Possible — with conditions", "v-declare"], no: ["Your family cannot come on this route", "v-banned"] };
  var WORK = { yes: "Your spouse can work.", limited: "Your spouse’s work rights are limited — read the note.", no: "Your spouse cannot work on this route.", na: "Not applicable — your family cannot join on this route, so there is no dependant work right to use." };

  function verdictExtras(r) {
    var html = "";
    if (r.watch) html += '<p class="v-watch"><strong>Exception to check:</strong> ' + r.watch + "</p>";
    if (r.guide) html += '<p><a href="' + r.guide + '">Read the full ' + r.dest + " guide →</a></p>";
    if (r.source) html += '<p class="small">Official source: <a href="' + r.source[1] + '" target="_blank" rel="noopener">' + r.source[0] + "</a></p>";
    return html;
  }

  function render() {
    var dest = document.getElementById("fr-dest").value;
    var level = document.getElementById("fr-level").value;
    var out = document.getElementById("fr-result");
    var r = check(dest, level);
    if (!r) { out.innerHTML = ""; return; }
    var C = COME[r.come];
    var fundsLabel = (r.come === "no") ? "Extra funds (the money test if a qualifying route applied)" : "Extra funds";
    out.innerHTML = '<div class="verdict ' + C[1] + '"><span class="v-tag">' + C[0] + '</span>' +
      "<h3>" + r.dest + "</h3><p>" + r.note + "</p>" + verdictExtras(r) +
      "<p><strong>Work:</strong> " + WORK[r.work] + "</p>" +
      "<p><strong>" + fundsLabel + ":</strong> " + r.funds + "</p>" +
      '<p class="small">Checked ' + CHECKED_DATE + ' against official immigration sources' + (REVERIFIED[dest] ? '; this destination’s volatile rules re-verified ' + REVERIFIED_DATE : '') + '. Information, not legal advice — family cases turn on individual facts, and immigration offices decide.</p></div>';
    var key = dest + "|" + level;
    var isSaved = loadSaved(window.localStorage).indexOf(key) !== -1;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "btn save-btn";
    btn.textContent = isSaved ? "Saved to My comparisons ✓" : "Save to My comparisons";
    btn.addEventListener("click", function () {
      if (loadSaved(window.localStorage).indexOf(key) !== -1) removeSaved(window.localStorage, key);
      else addSaved(window.localStorage, dest, level);
      render();
      renderSaved();
    });
    out.querySelector(".verdict").appendChild(btn);
  }

  function renderSaved() {
    var box = document.getElementById("fr-saved");
    if (!box) return;
    var rows = comparisonRows(loadSaved(window.localStorage));
    if (!rows.length) {
      box.innerHTML = '<p class="small">Nothing saved yet. Check a combination above and press “Save to My comparisons” — it will appear here, side by side with the others.</p>';
      return;
    }
    var dossier = dossierData(loadSaved(window.localStorage));
    var html = '<div class="dossier-only"><h2>Family Rights Atlas — comparison dossier</h2>' +
      "<p>" + dossier.disclaimer + "</p><p>Checked: " + dossier.checked + "</p></div>" +
      '<div style="overflow-x:auto"><table class="data compare-table"><thead><tr>' +
      "<th>Destination</th><th>Your course</th><th>Family can come</th><th>Spouse can work</th><th>Extra funds</th><th>Note</th><th></th>" +
      "</tr></thead><tbody>";
    dossier.rows.forEach(function (row) {
      html += "<tr><td>" + row.dest + "</td><td>" + row.level + "</td><td>" + row.come + "</td><td>" + row.work +
        "</td><td>" + row.funds + "</td><td>" + row.note + "</td>" +
        '<td><button type="button" class="btn btn-small" data-remove="' + row.key + '">Remove</button></td></tr>';
    });
    html += "</tbody></table></div>" +
      '<p class="small">Same checked answers as the checker above — nothing added, nothing summarised away. ' + NOT_LEGAL_ADVICE + "</p>" +
      '<p><button type="button" class="btn print-btn">Print comparison dossier</button></p>';
    box.innerHTML = html;
    var printBtn = box.querySelector(".print-btn");
    if (printBtn) printBtn.addEventListener("click", function () { window.print(); });
    box.querySelectorAll("[data-remove]").forEach(function (b) {
      b.addEventListener("click", function () {
        removeSaved(window.localStorage, b.getAttribute("data-remove"));
        render();
        renderSaved();
      });
    });
  }

  function coupleCard(r, label) {
    var C = COME[r.come];
    var fundsLabel = (r.come === "no") ? "Extra funds (if a qualifying route applied)" : "Extra funds";
    return '<div class="verdict ' + C[1] + '"><span class="v-tag">' + C[0] + '</span>' +
      "<h3>" + label + " — " + r.dest + "</h3><p>" + r.note + "</p>" +
      (r.watch ? '<p class="v-watch"><strong>Exception to check:</strong> ' + r.watch + "</p>" : "") +
      "<p><strong>Work:</strong> " + WORK[r.work] + "</p>" +
      "<p><strong>" + fundsLabel + ":</strong> " + r.funds + "</p></div>";
  }

  function renderCouple() {
    var destEl = document.getElementById("fr-couple-dest");
    var aEl = document.getElementById("fr-couple-level-a");
    var bEl = document.getElementById("fr-couple-level-b");
    var out = document.getElementById("fr-couple-result");
    if (!destEl || !aEl || !bEl || !out) return;
    var res = coupleCheck(destEl.value, aEl.value, bEl.value);
    if (!res) { out.innerHTML = ""; return; }
    var html = '<div class="couple-grid">' + coupleCard(res.a, "Partner A") + coupleCard(res.b, "Partner B") + "</div>";
    if (res.combined) {
      html += '<div class="couple-combined"><h3>What this means together</h3><p>' + res.combined + "</p></div>";
    }
    if (res.a.source) {
      html += '<p class="small">Official source: <a href="' + res.a.source[1] + '" target="_blank" rel="noopener">' + res.a.source[0] + "</a></p>";
    }
    html += '<p class="small">' + NOT_LEGAL_ADVICE + "</p>";
    out.innerHTML = html;
  }


  /* Funds calculator DOM (extra-funds page). Live preview on every input;
     the result is exactly fundsCalc() of the visitor's own selections. */
  function initFundsCalc() {
    var country = document.getElementById("fc-country");
    if (!country) return;
    var spouse = document.getElementById("fc-spouse"), children = document.getElementById("fc-children"),
        school = document.getElementById("fc-school"), months = document.getElementById("fc-months"),
        london = document.getElementById("fc-london"), out = document.getElementById("fc-result");
    function run() {
      var r = fundsCalc({ country: country.value, spouse: spouse.checked,
        children: children.value, schoolChildren: school.value,
        months: months.value, london: london.checked });
      if (!r) { out.innerHTML = ""; return; }
      if (!r.calculable) {
        out.innerHTML = '<div class="verdict v-declare"><span class="v-tag">No fixed figure</span>' +
          "<h3>" + r.country + "</h3><p>" + r.funds + "</p><p>" + r.note + "</p>" +
          '<p class="small">' + NOT_LEGAL_ADVICE + "</p></div>";
        return;
      }
      var rows = r.lines.map(function (l) {
        return "<tr><td>" + l[0] + "</td><td>" + (l[1] < 0 ? "−" : "") +
          Math.abs(l[1]).toLocaleString("en-GB") + "</td></tr>";
      }).join("");
      out.innerHTML = '<div class="verdict v-allowed"><span class="v-tag">Extra funds to show</span>' +
        "<h3>" + r.country + "</h3>" +
        '<p class="big-figure">' + r.totalLabel + "</p>" +
        "<p>" + r.period + ".</p>" +
        '<div class="table-wrap"><table class="data"><tbody>' + rows + "</tbody></table></div>" +
        "<p>" + r.note + "</p>" +
        '<p class="small">' + NOT_LEGAL_ADVICE + "</p></div>";
    }
    [country, spouse, children, school, months, london].forEach(function (el) {
      el.addEventListener("change", run); el.addEventListener("input", run);
    });
    run();
  }

  /* Matrix filter (all-countries page): level buttons highlight one column.
     The full table is in the HTML — this only enhances, never gates. */
  function initMatrixFilter() {
    var table = document.getElementById("fr-matrix");
    if (!table) return;
    var btns = document.querySelectorAll("[data-matrix-level]");
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        var lvl = b.getAttribute("data-matrix-level");
        btns.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        table.querySelectorAll("[data-level]").forEach(function (cell) {
          cell.classList.toggle("matrix-dim", lvl !== "all" && cell.getAttribute("data-level") !== lvl);
        });
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    var sd = document.getElementById("fr-dest"), sl = document.getElementById("fr-level");
    function fillDest(sel) {
      if (!sel) return;
      Object.keys(DESTS).forEach(function (k) {
        var o = document.createElement("option"); o.value = k; o.textContent = DESTS[k].name; sel.appendChild(o);
      });
    }
    function fillLevel(sel) {
      if (!sel) return;
      LEVELS.forEach(function (l) {
        var o = document.createElement("option"); o.value = l[0]; o.textContent = l[1]; sel.appendChild(o);
      });
    }
    if (sd && sl) { fillDest(sd); fillLevel(sl); }
    /* Arriving from a guide page (/?dest=canada#checker) preselects that
       destination, so the reader lands on the country they just read. */
    if (sd && sl) {
      try {
        var want = new URLSearchParams(window.location.search).get("dest");
        if (want && DESTS[want]) sd.value = want;
      } catch (e) { /* no query string — defaults stand */ }
      sd.addEventListener("change", render); sl.addEventListener("change", render);
      render();
      renderSaved();
    }
    initFundsCalc();
    initMatrixFilter();
    var cd = document.getElementById("fr-couple-dest"),
        ca = document.getElementById("fr-couple-level-a"),
        cb = document.getElementById("fr-couple-level-b");
    if (cd && ca && cb) {
      fillDest(cd); fillLevel(ca); fillLevel(cb);
      cd.addEventListener("change", renderCouple);
      ca.addEventListener("change", renderCouple);
      cb.addEventListener("change", renderCouple);
      renderCouple();
    }
  });
})();
