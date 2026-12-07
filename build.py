#!/usr/bin/env python3
"""Family Rights Atlas — can your family come on your student visa?
Static build, fleet pattern. Colour #37474F. Checked 5 December 2026.
Facts from official immigration sources (GOV.UK, IRCC, Home Affairs,
German missions, US State Dept, ISD Ireland, IND, INZ, ISA, Migrationsverket)."""
import json, os, re

BASE = "https://family-rights-atlas.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 December 2026"
DISCLAIMER = ("Family Rights Atlas gives general information from official immigration sources, "
              "checked on the date shown. It is not legal advice. Family cases turn on individual "
              "facts — confirm with the immigration authority or a licensed adviser before you apply.")

NAV = [("Checker", "/"), ("UK 2024", "/uk-dependants-2024/"), ("Canada 2025", "/canada-sowp-2025/"),
       ("Australia 2026", "/australia-october-2026/"), ("Funds table", "/extra-funds-table/"), ("About", "/about/")]


def head(title, desc, path, ld_extra="", noindex=False):
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"Family Rights Atlas","url":"' + BASE + '/"}')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CMVW0M0G58"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-CMVW0M0G58');
</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="Family Rights Atlas">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/icons/favicon-16.png">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/icons/favicon-48.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/icons/apple-touch-icon.png">
<meta name="theme-color" content="#37474F">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <a class="brand" href="/"><img class="brand-logo" src="/assets/logo.svg" alt="" width="38" height="38">Family Rights <span>Atlas</span></a>
  <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
</header>
<main>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""


SISTERS = [
    ("ScholarPath", "S", "#008000", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students, checked by a person, with deadlines and eligibility"),
    ("Descent Atlas", "D", "#008080", "https://citizenship-atlas.pages.dev", "Citizenship by descent: check if you qualify through a parent or grandparent"),
    ("Work-Abroad Finder", "W", "#283593", "https://work-abroad-finder.pages.dev", "Official work-abroad schemes matched to your passport and age"),
    ("PaperChain", "P", "#0D47A1", "https://paperchain.pages.dev", "Apostille and attestation chain builder: the exact ordered steps for your document and your two countries"),
    ("FundsProof", "F", "#F57F17", "https://fundsproof.pages.dev", "Proof-of-funds calculator: how much bank balance your visa needs, and for how long it must sit there"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters wrap">
  <p class="eyebrow">Keep exploring</p>
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""



# ------------------------------------------------------------ fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# Live since 5 Dec 2026: excluded from its own directory; all other 45 fleet sites listed.
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire',
    'https://scholarship-deadline-wire.pages.dev',
    'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire',
    'https://gulf-settlement-wire.pages.dev',
    'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Food & customs packing checker'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire',
    'https://anime-watch-order-wire.pages.dev',
    'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <p class="eyebrow">The fleet</p>\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')
def foot():
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <p><strong>Family Rights Atlas</strong> — study abroad, with your family in the picture. Rules checked {CHECKED}.</p>
  <p class="small">{DISCLAIMER}</p>
  <p class="small"><a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/d4a31209aee55e5687912eca4b30fccf" target="_blank" rel="sponsored noopener">Sponsored</a></p>
</footer>
<script src="/assets/js/ads.js" defer></script>
</body>
</html>
"""



def breadcrumb_ld(title, path):
    label = title.split(" \u2014 ")[0].split(" | ")[0]
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Family Rights Atlas", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": label, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'

def page(title, desc, path, body, ld_extra=""):
    if path != "/":
        ld_extra = ld_extra + breadcrumb_ld(title, path)
    return head(title, desc, path, ld_extra) + body + (directory() if path == "/" else "") + foot()


TOOL_LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication",'
           '"name":"Family Rights Atlas checker","applicationCategory":"TravelApplication","operatingSystem":"Any",'
           '"offers":{"@type":"Offer","price":"0"},"url":"' + BASE + '/"}</script>')

TOOL_HTML = """<section class="tool" id="checker">
  <p class="eyebrow">01 · Checker</p>
  <h2>The family checker</h2>
  <p>Pick the destination and what you will study. You get the three answers families actually ask for: can they come, can your spouse work, and what extra money must you show.</p>
  <div class="tool-grid">
    <label>Destination
      <select id="fr-dest"></select>
    </label>
    <label>Your course
      <select id="fr-level"></select>
    </label>
  </div>
  <div id="fr-result" aria-live="polite"></div>
</section>
<section class="tool" id="couple-checker">
  <p class="eyebrow">02 · Couples</p>
  <h2>The couple checker</h2>
  <p>Both of you studying? Pick one destination and each partner’s course. Each partner gets exactly the same checked verdict the checker above gives them on their own — shown side by side, with the two verdicts’ own notes together underneath. Nothing new is worked out and nothing is reinterpreted.</p>
  <div class="tool-grid">
    <label>Destination
      <select id="fr-couple-dest"></select>
    </label>
    <label>Partner A’s course
      <select id="fr-couple-level-a"></select>
    </label>
    <label>Partner B’s course
      <select id="fr-couple-level-b"></select>
    </label>
  </div>
  <div id="fr-couple-result" aria-live="polite"></div>
  <p class="small">Information, not legal advice — family cases turn on individual facts, and immigration offices decide.</p>
</section>
<section class="tool saved-tool" id="my-comparisons">
  <p class="eyebrow">03 · Compare</p>
  <h2>My comparisons</h2>
  <p>Checking more than one country? Save each combination and compare them side by side — can they come, can your spouse work, and the extra funds — using exactly the same checked answers as the checker above. <strong>Saved on this device only</strong>, in your browser’s storage: nothing is uploaded, there is no account, and clearing your browser data clears the list. Use <strong>Print comparison dossier</strong> under the table to print the saved comparisons with their check date as a tidy dossier.</p>
  <div id="fr-saved" aria-live="polite"></div>
</section>
<script src="/assets/js/tool.js"></script>"""

PAGES = {}

FAQ_LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['
 '{"@type":"Question","name":"Which countries let a student spouse work in 2026?","acceptedAnswer":{"@type":"Answer","text":"Germany, Finland, Sweden and Norway (on a family immigration permit) allow a student spouse to work at every degree level in this checker, and New Zealand allows it for level 9/10 and Green List qualifications. Denmark allows it only for PhD students families since 1 October 2026. The USA (F-2), Spain (student family stay) and the Netherlands (partner of a student) do not allow the spouse to work."}},'
 '{"@type":"Question","name":"Can a taught master student bring dependants to the UK?","acceptedAnswer":{"@type":"Answer","text":"No. Since 1 January 2024, UK student dependants are limited to research-based postgraduate students (RQF level 7+, at least 9 months) and government-sponsored students on courses of 6 months or more."}},'
 '{"@type":"Question","name":"Can my spouse work in Spain on a student family stay?","acceptedAnswer":{"@type":"Answer","text":"No. Under Royal Decree 1155/2024, in force since 20 May 2025, family members of higher-education students can be granted a stay to accompany the student, but that stay does not authorise them to work."}},'
 '{"@type":"Question","name":"What changed in Denmark on 1 October 2026?","acceptedAnswer":{"@type":"Answer","text":"For students in state-approved bachelor and master programmes who apply on or after 1 October 2026, accompanying family members can no longer be granted a residence permit. PhD students are not affected, per SIRI."}},'
 '{"@type":"Question","name":"How much extra money must a student family show in Finland?","acceptedAnswer":{"@type":"Answer","text":"Migri requires 800 euros a month for the student, plus, in the Helsinki metropolitan area, 610 euros a month for a spouse, 610 for the first child and 480 for the second child; amounts are lower in other municipality groups."}},'
 '{"@type":"Question","name":"Can my spouse work in the Netherlands if I study there?","acceptedAnswer":{"@type":"Answer","text":"No. The IND states that the partner of a person with a residence permit for study is not allowed to work in the Netherlands."}}]}</script>')

FAQ_HTML = """
<section>
  <p class="eyebrow">Official answers</p>
  <h2>Family questions, answered from the official rules</h2>
  <h3>Which countries let a student’s spouse work in 2026?</h3>
  <p>Germany, Finland, Sweden and Norway (on a family immigration permit) allow it at every degree level in this checker, and New Zealand allows it for level 9/10 and Green List qualifications. Denmark allows it only for PhD students’ families since 1 October 2026. The USA (F-2), Spain (student family stay) and the Netherlands (partner of a student) do not allow the spouse to work at all.</p>
  <h3>Can a taught master’s student bring dependants to the UK?</h3>
  <p>No — since 1 January 2024, UK student dependants are limited to research-based postgraduate students and government-sponsored students. <a href="/uk-dependants-2024/">The UK page →</a></p>
  <h3>Can my spouse work in Spain on a student family stay?</h3>
  <p>No. Family members of higher-education students can accompany the student under the regulation in force since 20 May 2025, but the family stay does not authorise work.</p>
  <h3>What changed in Denmark on 1 October 2026?</h3>
  <p>New bachelor’s and master’s students in state-approved programmes can no longer bring accompanying family; PhD students are exempt. <a href="/denmark-october-2026/">The Denmark page →</a></p>
  <h3>How much extra must a family show in Finland?</h3>
  <p>Migri: €800 a month for the student, plus €610 a month for a spouse in the Helsinki area (less elsewhere), €610 for the first child and €480 for the second. <a href="/finland-family-permit/">The Finland page →</a></p>
  <h3>Can my spouse work in the Netherlands if I study there?</h3>
  <p>No — the IND states the partner of a study-permit holder is not allowed to work.</p>
</section>"""

PAGES["index.html"] = page(
    "Family Rights Atlas — Can Your Family Come on Your Student Visa?",
    "Free checker — can your family come on your student visa? 60 checked combinations across 15 destinations and 4 study levels: who can bring a spouse and children, whether your spouse can work, and the extra funds each country demands.",
    "/", f"""
<section class="hero hero-home">
  <div class="hero-grid">
    <div>
      <p class="eyebrow on-deep">Family Rights Atlas</p>
      <h1>Can your family come <span>with you.</span></h1>
      <p class="lede">No sign-up, no fee: pick a destination and your course below and get the three answers that decide a family’s move — can they come, can your spouse work, and what extra funds must you show, every one read against official immigration sources. Between 2024 and 2026, the UK, Canada and Australia each rewrote these rules — check before you apply.</p>
      <div class="proof-stats">
        <div class="stat"><b>60</b><span>checked combinations</span></div>
        <div class="stat"><b>15</b><span>destinations</span></div>
        <div class="stat"><b>4</b><span>study levels</span></div>
      </div>
    </div>
    <div class="hero-panel" aria-label="A real checked verdict from the checker">
      <span class="v-tag" style="background:#1B7A43;color:#fff;display:inline-block;font-weight:800;text-transform:uppercase;letter-spacing:.05em;font-size:.8rem;padding:3px 10px;border-radius:999px">Your family can come</span>
      <h3>Germany — Bachelor’s degree</h3>
      <p>Family reunification is open to students at every level: your spouse applies for a family-reunification residence permit, and that permit allows unrestricted work in Germany.</p>
      <p><strong>Work:</strong> Your spouse can work.</p>
      <p><strong>Extra funds:</strong> No fixed family figure: you must show the household’s livelihood is secured and housing is adequate — your blocked account covers you; your family’s costs must be covered on top.</p>
      <p class="small">A real verdict from the checker below — checked 5 December 2026 against official immigration sources.</p>
      <p><a class="panel-link" href="#checker">Run the family checker ↓</a></p>
    </div>
  </div>
</section>
{TOOL_HTML}
<div class="ad-slot" data-slot="results"></div>
<section class="band-tint">
  <p class="eyebrow">What changed</p>
  <h2>The three doors that closed</h2>
  <div class="cards">
    <div class="card"><h3>United Kingdom — Jan 2024</h3><p>Dependants now only for research-based postgraduates and government-sponsored students. The taught master’s door closed. <a href="/uk-dependants-2024/">UK rules →</a></p></div>
    <div class="card"><h3>Canada — Jan 2025</h3><p>Spousal open work permits narrowed to master’s of 16+ months, doctorates and listed professional degrees. <a href="/canada-sowp-2025/">Canada rules →</a></p></div>
    <div class="card"><h3>Australia — Oct 2026</h3><p>Family inclusion restricted to exemptions; adding family later as subsequent entrants is closed. <a href="/australia-october-2026/">Australia rules →</a></p></div>
    <div class="card"><h3>Germany — the open door</h3><p>Spouses can join students at every level, and the family permit allows unrestricted work. <a href="/germany-family-reunification/">Germany →</a></p></div>
    <div class="card"><h3>USA — come, but no work</h3><p>F-2 family can accompany any student — and an F-2 spouse can never work. Plan for one income. <a href="/usa-f2-rules/">USA F-2 →</a></p></div>
    <div class="card"><h3>Denmark — Oct 2026</h3><p>From 1 October 2026, new bachelor’s and master’s students can no longer bring accompanying family — PhD students are exempt. <a href="/denmark-october-2026/">Denmark rules →</a></p></div>
    <div class="card"><h3>Finland — family can work</h3><p>A family-ties permit gives your spouse an unrestricted right to work, at every degree level. <a href="/finland-family-permit/">Finland →</a></p></div>
    <div class="card"><h3>Norway — family immigration</h3><p>University students can be joined by family if the income test is met — and a spouse on the permit can work. <a href="/norway-family-immigration/">Norway →</a></p></div>
    <div class="card"><h3>Taught master’s rescue plan</h3><p>Already holding a taught-master’s offer? The honest routes that still keep a family together. <a href="/taught-masters-with-family/">The guide →</a></p></div>
  </div>
  <h2>Before you choose a country</h2>
  <p>Three questions decide a family’s life abroad: <strong>can they come, can your spouse work, and what extra funds must you prove?</strong> The <a href="/extra-funds-table/">extra-funds table</a> puts the money side by side, <a href="/children-and-schooling/">children and schooling</a> covers the school question, and the <a href="/change-log-2024-2026/">2024–2026 change log</a> shows how fast these rules are moving — which is why every page here carries its check date.</p>
</section>""" + FAQ_HTML + """
<section class="closing-band">
  <p class="eyebrow on-deep">Before you apply</p>
  <h2>Check before you apply.</h2>
  <p>Can they come, can your spouse work, and what extra funds must you show — three answers, checked against official immigration sources, in seconds.</p>
  <p><a class="btn btn-light" href="#checker">Run the family checker</a></p>
  <p class="small">""" + DISCLAIMER + """</p>
</section>
""", TOOL_LD + FAQ_LD)

PAGES["uk-dependants-2024/index.html"] = page(
    "UK Student Dependants After January 2024 — Who Can Still Bring Family",
    "Since 1 January 2024 only research-based postgraduate students (RQF 7+, 9+ months) and government-sponsored students can bring dependants to the UK. Dependant funds £845/£680 a month, and dependant work rights.",
    "/uk-dependants-2024/", """
<section class="hero"><h1>The UK after January 2024: <span>research degrees only</span></h1>
<p class="lede">For courses starting on or after 1 January 2024, the UK limited student dependants to two groups: students on research-based higher degrees, and government-sponsored students. Everyone else studies alone.</p></section>
<section>
<h2>Who can bring a partner or children</h2>
<ul>
<li><strong>PhD and doctorate students</strong> — yes.</li>
<li><strong>Research-based higher degrees</strong> — a master’s by research or similar at RQF level 7 or above, lasting at least 9 months — yes.</li>
<li><strong>Government-sponsored students</strong> on courses of 6 months or more — yes.</li>
<li><strong>Taught master’s, bachelor’s, diplomas</strong> — no, whatever the university’s ranking.</li>
</ul>
<h2>The money</h2>
<p>Each dependant needs <strong>£845 a month in London</strong> or <strong>£680 a month outside London</strong>, for up to 9 months, held for 28 days like your own maintenance. A partner and child in London therefore add up to £13,725 of evidence. The calculator at <a href="https://fundsproof.pages.dev">FundsProof</a> adds dependants to your UK total.</p>
<h2>The work</h2>
<p>A dependant partner can usually work full-time, including self-employment — with narrow exclusions such as professional sportsperson roles. That second income is exactly why the route mattered, and why its closure changed so many families’ plans.</p>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["canada-sowp-2025/index.html"] = page(
    "Canada SOWP After 21 January 2025 — Which Students’ Spouses Still Qualify",
    "From 21 January 2025, spousal open work permits require a master's of 16+ months, a doctorate, or a listed professional degree. Dependent children are no longer in the family measure.",
    "/canada-sowp-2025/", """
<section class="hero"><h1>Canada after 21 January 2025: <span>the 16-month line</span></h1>
<p class="lede">Canada did not close the family door — it measured it. A spouse’s open work permit now turns on what you study and, for master’s students, exactly how long the programme runs.</p></section>
<section>
<h2>Spouses who still qualify for an open work permit</h2>
<ul>
<li><strong>Master’s programmes of 16 months or longer</strong> — yes.</li>
<li><strong>Doctoral programmes</strong> — yes.</li>
<li><strong>Listed professional degrees</strong> (such as medicine, law, pharmacy, engineering and others on IRCC’s list) — yes.</li>
<li>Bachelor’s programmes, short master’s, diplomas and certificates — no.</li>
</ul>
<h2>The children change</h2>
<p>Dependent children are no longer eligible under the family work-permit measure. A child who wants to study applies for their own study permit; a younger child applies as a visitor or student in their own right. Families who planned around “everyone on one application” must now run parallel applications.</p>
<h2>The money</h2>
<p>Your proof of funds scales with the whole family — from CAD 23,448 for you alone to CAD 62,054 for a family of seven, on the table in force since 1 September 2026. Run your family size through the <a href="https://fundsproof.pages.dev/canada-proof-of-funds/">Canada funds calculator</a>.</p>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["australia-october-2026/index.html"] = page(
    "Australia’s October 2026 Family Change — Exemptions Only, No Subsequent Entrants",
    "From 2 October 2026, including family on an Australian student visa is restricted to exemptions such as PhD and certain sponsored students — and adding family later is closed.",
    "/australia-october-2026/", """
<section class="hero"><h1>Australia, 2 October 2026: <span>family by exemption only</span></h1>
<p class="lede">Australia’s change is the sharpest of the three: from 2 October 2026, family members can be included on a student visa only where an exemption applies — and the old fallback, adding family later as subsequent entrants, is closed.</p></section>
<section>
<h2>Who is inside the exemptions</h2>
<ul>
<li><strong>PhD students</strong> — family inclusion remains available.</li>
<li><strong>Certain sponsored and scholarship students</strong> named in the exemption list.</li>
<li>Everyone else — bachelor’s, taught master’s, vocational — is generally outside, whatever the course length.</li>
</ul>
<h2>What “no subsequent entrants” means</h2>
<p>Before, a student could arrive alone and apply to bring family later. That sequencing is gone: if your family is not includable at the start under an exemption, there is no later door. Families must decide before the first application, not after the first semester.</p>
<h2>Work rights where family is included</h2>
<p>The partner of a student studying a <strong>master’s by research or a PhD</strong> has unlimited work rights. Partners of other students who hold family status are capped at <strong>48 hours per fortnight</strong> — the same cap as the student.</p>
<h2>The money</h2>
<p>Where family is included: your A$29,710 base, plus <strong>A$10,394</strong> for a partner, <strong>A$4,449</strong> per child and <strong>A$13,502</strong> per school-age child, plus course fees and travel. <a href="https://fundsproof.pages.dev/australia-funds/">The Australia funds stack →</a></p>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["germany-family-reunification/index.html"] = page(
    "Germany Family Reunification for Students — The Open Door",
    "Germany lets students at every level bring a spouse, and the family-reunification permit allows the spouse to work without restriction. The real tests: livelihood and housing.",
    "/germany-family-reunification/", """
<section class="hero"><h1>Germany: <span>the door that stayed open</span></h1>
<p class="lede">While the UK, Canada and Australia narrowed their family routes, Germany kept the classic model: a student’s spouse applies for family reunification — and the permit that arrives allows unrestricted work.</p></section>
<section>
<h2>How it works</h2>
<ul>
<li>Your spouse (and minor children) apply for a <strong>family-reunification residence permit</strong> at the German mission or, after arrival where allowed, the Ausländerbehörde.</li>
<li>The spouse’s permit carries <strong>unrestricted permission to work</strong> — employment or self-employment.</li>
<li>Basic German (A1) is normally expected of a joining spouse, with exemptions in defined cases — check the current list before assuming you are exempt.</li>
</ul>
<h2>The real tests</h2>
<ul>
<li><strong>Livelihood:</strong> the household must be able to live without state support. Your blocked account (€11,904 for 2026) covers you; your family’s living costs must be covered on top — a spouse’s job offer or your own income helps.</li>
<li><strong>Housing:</strong> adequate living space for the whole family, evidenced by a lease.</li>
<li><strong>Health insurance</strong> for every family member.</li>
</ul>
<h2>Why families choose it</h2>
<p>No tuition at most public universities, a working spouse from arrival, and an 18-month post-study job-seeker permit afterwards. The trade-off is paperwork and the German language — not a closed door. <a href="https://fundsproof.pages.dev/germany-blocked-account/">The blocked-account guide →</a></p>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["usa-f2-rules/index.html"] = page(
    "USA F-2 Rules — Your Family Can Come; Your Spouse Can Never Work",
    "F-2 dependants can accompany any F-1 student at any level. The price is absolute: an F-2 spouse may not work in the United States, in any job, ever, on that status.",
    "/usa-f2-rules/", """
<section class="hero"><h1>The F-2 bargain: <span>together, on one income</span></h1>
<p class="lede">The United States is the mirror image of the new UK rules: any F-1 student — bachelor’s, master’s, PhD — may bring a spouse and unmarried children under 21. But the F-2 spouse’s work ban is total.</p></section>
<section>
<h2>The rules</h2>
<ul>
<li><strong>Who:</strong> spouse and unmarried children under 21, each with their own F-2 I-20 from your school.</li>
<li><strong>Work:</strong> an F-2 spouse may <strong>never</strong> be employed in the US — no part-time work, no remote work for a US employer, no exceptions on F-2 status.</li>
<li><strong>Study:</strong> an F-2 spouse may study part-time or recreationally; full-time study needs their own F-1.</li>
<li><strong>Children:</strong> F-2 children may attend elementary and secondary school full-time.</li>
<li><strong>Money:</strong> your school adds a stated amount per dependant to your I-20 funding evidence — amounts are set school by school, not nationally.</li>
</ul>
<h2>Planning around the ban</h2>
<p>Families who thrive on F-2 plan the whole degree on one income plus savings: assistantships (which only the F-1 can hold), lower-cost cities, and a spouse using the years for part-time study toward their own status later. What does not work is assuming the ban will bend — it is the oldest, hardest line in US student immigration.</p>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["extra-funds-table/index.html"] = page(
    "Extra Funds for Dependants — The Table, Country by Country",
    "How much extra proof of funds a spouse and children add in the UK, Canada, Australia, Germany, the USA and beyond — verified figures with their check date.",
    "/extra-funds-table/", """
<section class="hero"><h1>The extra-funds table: <span>what a family adds to the bill</span></h1>
<p class="lede">Every country that lets family come charges for it in evidence. These are the verified dependant amounts, checked 5 December 2026 — full calculators live at <a href="https://fundsproof.pages.dev">FundsProof</a>.</p></section>
<section>
<table>
<tr><th>Destination</th><th>Partner adds</th><th>Each child adds</th></tr>
<tr><td>United Kingdom</td><td>£845/month (London) or £680/month, up to 9 months</td><td>Same rate per child</td></tr>
<tr><td>Canada</td><td colspan="2">Family table: CAD 23,448 (1 person) → 29,192 (2) → 35,888 (3) → 43,572 (4) → 49,419 (5) → 55,736 (6) → 62,054 (7)</td></tr>
<tr><td>Australia</td><td>A$10,394 per year</td><td>A$4,449 per year, plus A$13,502 if school-age</td></tr>
<tr><td>Germany</td><td colspan="2">No fixed table — household livelihood and housing must be evidenced</td></tr>
<tr><td>United States</td><td colspan="2">Set by your school on the I-20 — varies by institution</td></tr>
<tr><td>Ireland</td><td colspan="2">Household evidence on top of €12,000/year — only where dependants are permitted (mainly PhD)</td></tr>
<tr><td>France</td><td colspan="2">No student-dependant route; a visitor spouse shows their own resources</td></tr>
<tr><td>Netherlands</td><td colspan="2">Student study norm (higher education, 2026): €1,130.77/month (IND). A partner application carries its own IND income requirement, published half-yearly</td></tr>
<tr><td>New Zealand</td><td colspan="2">Support funds for the family’s first year at INZ-published rates</td></tr>
<tr><td>Japan</td><td colspan="2">Stable household support evidenced over several months; university guidance applies</td></tr>
<tr><td>Sweden</td><td>SEK 4,440/month</td><td>SEK 2,664/month per child (on top of SEK 10,656/month for the student, 2026 applications)</td></tr>
<tr><td>Spain</td><td>€450/month (75% of IPREM) for the first family member</td><td>€300/month (50% of IPREM) for each additional family member; student shows €600/month (100% of IPREM)</td></tr>
<tr><td>Finland</td><td>€610/month (Helsinki area; €550/€520 in other municipality groups)</td><td>€610/month first child, €480/month second child (Helsinki area), on top of €800/month for the student</td></tr>
<tr><td>Norway</td><td colspan="2">Household test, not per person: the student sponsor must show at least NOK 368,683/year before tax (UDI checklist)</td></tr>
<tr><td>Denmark</td><td colspan="2">PhD families only since Oct 2026: DKK 7,426/month per family member (2026 level, up to 12 months); waived if the PhD student is salaried by a university or company</td></tr>
</table>
<p class="small">Where a country publishes norms through its own calculator or yearly notice rather than a fixed table, we say so instead of inventing a number. Course fees, insurance and travel sit on top of every figure here.</p>
<p><a href="/">Back to the checker →</a></p>
</section>""")

PAGES["change-log-2024-2026/index.html"] = page(
    "Student Dependant Rules — The 2024–2026 Change Log",
    "Three years that redrew the family map: UK January 2024, Canada January 2025, Australia October 2026 — dated, sourced, and kept current.",
    "/change-log-2024-2026/", """
<section class="hero"><h1>2024–2026: <span>three years that redrew the map</span></h1>
<p class="lede">Student-family rules used to change slowly. Then three of the biggest destinations rewrote them in three consecutive years. This log keeps the dates straight — because which rule applies to you depends on when your course starts.</p></section>
<section>
<table>
<tr><th>Date</th><th>Change</th></tr>
<tr><td>1 Jan 2024</td><td><strong>UK:</strong> dependants limited to research-based postgraduate and government-sponsored students, for courses starting on or after this date.</td></tr>
<tr><td>21 Jan 2025</td><td><strong>Canada:</strong> spousal open work permits limited to master’s (16+ months), doctoral and listed professional programmes; dependent children leave the family measure.</td></tr>
<tr><td>20 May 2025</td><td><strong>Spain:</strong> new immigration regulation (Royal Decree 1155/2024) takes effect: higher-education students’ family members can be granted a stay to accompany them — and that stay does <strong>not</strong> authorise the family members to work. (This corrects our launch entry, which repeated early summaries claiming work authorisation had opened; the official text and the Ministry of Inclusion sheet say otherwise.) Family funds: 75% of IPREM for the first family member, 50% for each additional one.</td></tr>
<tr><td>5 Dec 2026</td><td><strong>Netherlands (verified, no rule change):</strong> IND confirms the partner of a study-permit holder is not allowed to work. Our checker previously described Dutch partner work rights as “following the permit endorsement” — corrected to a plain no.</td></tr>
<tr><td>2 Oct 2026</td><td><strong>Australia:</strong> family inclusion restricted to exemptions; subsequent-entrant family applications closed.</td></tr>
<tr><td>1 Oct 2026</td><td><strong>Denmark:</strong> for students in state-approved bachelor’s and master’s programmes applying on or after this date, accompanying family members can no longer be granted a residence permit; the post-study job-seeking period falls from 3 years to 1 year. PhD students are not affected (SIRI, published 30 September 2026).</td></tr>
</table>
<h2>How to use a change log</h2>
<p>Find your course start date, then read the rule that was in force for that start — transitional protection often covers students already enrolled. And assume the log will grow: family rules are now an active policy lever in every major destination. We re-check this atlas on a rolling basis and date every page.</p>
<p><a href="/">Check your destination →</a></p>
</section>""")

PAGES["taught-masters-with-family/index.html"] = page(
    "Taught Master’s With a Family — The Honest Routes That Still Work",
    "A taught master's offer plus a family is the combination the 2024–2026 rules hit hardest. The real options: 16-month Canadian programmes, research conversion, Germany, NZ level 9, and sequencing.",
    "/taught-masters-with-family/", """
<section class="hero"><h1>Taught master’s, with a family: <span>what still works</span></h1>
<p class="lede">This is the exact profile the new rules were written about: a one-year taught master’s, a spouse, maybe a child. The UK door is shut and Australia’s nearly is — but the map is bigger than two countries.</p></section>
<section>
<h2>The routes, honestly assessed</h2>
<ol>
<li><strong>Canada, 16+ month master’s.</strong> The cleanest taught-master’s family route left among the big four: spouse gets an open work permit. Choose the programme by its registered length, not its marketing.</li>
<li><strong>New Zealand, level 9 master’s.</strong> Your partner gets an open work visa; fees and post-study rights are family-friendly. Smaller country, smaller job market — weigh both.</li>
<li><strong>Finland and Norway, any degree.</strong> Finland’s family-ties permit lets your spouse work without restriction; Norway’s family immigration does the same for university students who meet the NOK 368,683-a-year income test. Both ask for real money up front — Finland €800 a month for you plus €610 for a spouse in the Helsinki area.</li>
<li><strong>Germany, any master’s.</strong> Spouse joins and works without restriction; public universities charge no tuition. The cost is German paperwork and, for many jobs, German language.</li>
<li><strong>Convert to research.</strong> An MRes or research-track master’s reopens the UK — if a research degree genuinely fits your goals. Do not buy a research label for a course that is taught in substance; universities and UKVI classify by the course, not the brochure.</li>
<li><strong>Sequence the family.</strong> Study first, family after graduation on a work route — the Graduate and post-study visas change the dependant picture in several countries. It is a real plan, but price the separation honestly: a year apart is a cost no calculator shows.</li>
<li><strong>The PhD decision.</strong> If a doctorate was ever a genuine ambition, this is the moment it also becomes the family-friendly route in the UK, Canada and Australia alike.</li>
</ol>
<h2>What not to do</h2>
<p>Note what closed: Denmark joined the closed list on 1 October 2026 for new bachelor’s and master’s students (PhD exempt). Do not enrol a spouse as a “visitor” expecting them to live with you long-term — visitor status is for visits, and refusals follow families for years. Do not trust any agent who promises the old rules still apply. Check the checker, then check the official source it points to.</p>
<p><a href="/">Run your combination through the checker →</a></p>
</section>""")

PAGES["children-and-schooling/index.html"] = page(
    "Children & Schooling on a Student Visa — What Parents Must Know",
    "Can your children attend school, is it free, and what changed for children in Canada's 2025 rules and Australia's 2026 rules — the parent's page.",
    "/children-and-schooling/", """
<section class="hero"><h1>Children and schooling: <span>the parent’s page</span></h1>
<p class="lede">Work rights get the headlines, but for parents the first question is simpler: can my child go to school — and what will it cost?</p></section>
<section>
<h2>Country by country</h2>
<ul>
<li><strong>United States (F-2):</strong> children may attend public elementary and secondary school full-time — the clearest schooling right in this guide.</li>
<li><strong>United Kingdom:</strong> dependant children (research-route families) can attend state schools.</li>
<li><strong>Canada:</strong> children of students generally study on their own study permit or status; since January 2025 they are outside the family work-permit measure, so applications run in parallel.</li>
<li><strong>Australia:</strong> school-age children add A$13,502 a year to your funds evidence — the system prices schooling into the visa itself; state-school contribution fees vary by state.</li>
<li><strong>Germany:</strong> children attend local schools; schooling is free, and the Kita/school system is built for resident families.</li>
<li><strong>New Zealand:</strong> dependant children of work-visa-holding partners can be treated as domestic students in many cases — check your exact visa combination with INZ.</li>
<li><strong>Japan:</strong> dependant children can attend local schools; many families weigh international-school fees into the decision.</li>
<li><strong>Finland:</strong> children under 18 come on the family-ties permit alongside you; family members of higher-education students can receive a continuous A permit.</li>
<li><strong>Denmark:</strong> children under 18 of new bachelor’s/master’s students (applications on or after 1 October 2026) can no longer be granted an accompanying-family permit; children of students who applied before that date can still apply, and PhD students’ children are unaffected.</li>
</ul>
<h2>The budget line parents miss</h2>
<p>Even where school is “free”, the funds evidence is not: Australia prices a school-age child at A$13,502 a year before fees, and Canada’s family table rises by roughly CAD 6,300–7,700 per person. Run the whole household through <a href="https://fundsproof.pages.dev">FundsProof</a> before the school conversation, not after.</p>
<p><a href="/">Back to the checker →</a></p>
</section>""")

PAGES["denmark-october-2026/index.html"] = page(
    "Denmark's October 2026 Family Change — No Family for New Bachelor's and Master's Students",
    "From 1 October 2026, accompanying family members can no longer be granted a residence permit for new students in state-approved bachelor's and master's programmes in Denmark. PhD students are exempt — SIRI rules, funds and work rights.",
    "/denmark-october-2026/", """
<section class="hero"><h1>Denmark, 1 October 2026: <span>family closed below PhD level</span></h1>
<p class="lede">Denmark is the fourth door to close in three years. SIRI's new rules, published 30 September 2026, end accompanying-family permits for new bachelor's and master's students — while leaving PhD families untouched.</p></section>
<section>
<h2>Who is affected</h2>
<ul>
<li><strong>Third-country students in state-approved professional bachelor's, bachelor's, part-time master's and master's programmes</strong> — including Erasmus Mundus, Erasmus+ and Nordic Master joint programmes — who apply on or after 1 October 2026.</li>
<li>The date that counts is the <strong>application submission date</strong>, not the decision date.</li>
<li>The post-study job-seeking permit for these students also falls, from 3 years to 1 year.</li>
</ul>
<h2>The transitional cases</h2>
<ul>
<li><strong>You applied before 1 October 2026:</strong> your spouse or partner can be granted a family permit only if they also applied before 1 October 2026.</li>
<li><strong>Children under 18</strong> of a student who applied before 1 October 2026 can still apply as accompanying family even after that date.</li>
<li><strong>You apply on or after 1 October 2026:</strong> neither a spouse nor a child can be granted an accompanying-family permit, whenever they apply.</li>
</ul>
<h2>PhD families: what still applies</h2>
<ul>
<li>Your spouse, civil or cohabiting partner (1.5–2 years' cohabitation) or child under 18 can apply as an accompanying family member.</li>
<li><strong>Work:</strong> SIRI states the accompanying-family permit gives the family member the right to work in Denmark — no separate work permit — and to run their own business.</li>
<li><strong>Funds:</strong> the sponsor must show <strong>DKK 7,426 a month (2026 level) per family member</strong>, for up to 12 months — unless the PhD student is employed and paid by a university or company, in which case SIRI does not require the funds documentation.</li>
<li><strong>Fee:</strong> DKK 3,080 per family application (SIRI, at check date).</li>
<li>Family members must live at the same address as the sponsor and may not receive benefits under the Active Social Policy Act.</li>
</ul>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["finland-family-permit/index.html"] = page(
    "Finland Family-Ties Permit for Students — Spouse Can Work Without Restriction",
    "Finland lets a student's spouse, partner and children under 18 apply for a residence permit on the basis of family ties — with an unrestricted right to work. Migri income requirement: 800 euros a month for the student plus 610 for a spouse in the Helsinki area.",
    "/finland-family-permit/", """
<section class="hero"><h1>Finland: <span>family comes, spouse works freely</span></h1>
<p class="lede">Finland runs the classic open model at every degree level: your family applies for residence permits on the basis of family ties, and the permit that arrives carries an unrestricted right to work.</p></section>
<section>
<h2>Who can apply</h2>
<ul>
<li>Your <strong>spouse or registered partner</strong>, a <strong>cohabiting partner</strong> (normally two years living together, unless you have joint custody of a child), and <strong>unmarried children under 18</strong>.</li>
<li>Family members of a higher-education degree student can be granted a <strong>continuous A permit</strong> — a first family A permit lasts at most one year, an extended permit up to four.</li>
<li>Your family's application cannot be decided before yours: Migri advises family members to apply once the student has a positive decision, and processes a complete family application within a maximum of 90 days.</li>
</ul>
<h2>The work right</h2>
<p>Migri states it plainly: a person with a residence permit on the basis of family ties has an <strong>unrestricted right to work</strong> — any employer, any hours, and the right continues while a timely extended-permit application is processed.</p>
<h2>The money (Migri income requirement)</h2>
<ul>
<li><strong>You, the student:</strong> €800 a month.</li>
<li><strong>A spouse:</strong> +€610 a month in the Helsinki metropolitan area (group 1), +€550 in other large municipalities, +€520 elsewhere.</li>
<li><strong>Children:</strong> first child +€610, second +€480, third and each further +€360 (Helsinki-area figures; lower in other groups).</li>
<li>Income is counted net, and it cannot be based on social assistance, labour market subsidy, basic unemployment allowance or the general social security benefit.</li>
</ul>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["norway-family-immigration/index.html"] = page(
    "Norway Family Immigration With a Student — NOK 368,683 and a Working Spouse",
    "University and university-college students in Norway can be joined by a spouse, cohabitant and children through family immigration. UDI income requirement for a student sponsor: at least NOK 368,683 a year before tax — and the spouse can work.",
    "/norway-family-immigration/", """
<section class="hero"><h1>Norway: <span>family immigration, with an income test</span></h1>
<p class="lede">Norway lets university students bring their family — but it prices the invitation. The route is family immigration through UDI, and the student sponsor must clear a set income bar before a spouse or child can be granted a permit.</p></section>
<section>
<h2>Who can apply</h2>
<ul>
<li>UDI lists three student permits whose holders' families can apply: a <strong>study permit for a university or university college</strong>, a permit for a Norwegian language course for skilled workers, and a permit for additional education.</li>
<li>Other study permits — folk high school, for example — do <strong>not</strong> qualify the family.</li>
<li>Applicants are the <strong>spouse or cohabitant and children</strong> of the student.</li>
</ul>
<h2>The income requirement</h2>
<p>UDI's checklist for family immigration with a person who has a study permit requires income of at least <strong>NOK 368,683 a year before tax</strong>, documented for example by a statement of support from the State Education Loan Fund (Lånekassen), a bank statement from an account in a Norwegian bank, or a part-time work contract and payslips. The same figure is checked again at renewal.</p>
<h2>The work right</h2>
<p>UDI states that a person granted a residence permit to live with their spouse in Norway <strong>can work in Norway</strong> — the family immigration permit is not a sit-at-home status.</p>
<h2>The honest catch</h2>
<p>NOK 368,683 a year is a worker's income, not a typical student budget: most student families clear it with a scholarship-plus-loan package, savings in a Norwegian account, or part-time work combined — or they do not clear it at all. Run the numbers before the application, not after.</p>
<p><a href="/">Check another destination →</a></p>
</section>""")

PAGES["about/index.html"] = page(
    "About Family Rights Atlas — Sources and Method",
    "Family Rights Atlas tracks one question across 15 destinations: what happens to your family when you study abroad? Built from official immigration sources, dated on every page.",
    "/about/", f"""
<section class="hero"><h1>About the <span>Atlas</span></h1></section>
<section>
<p>Family Rights Atlas exists because the most consequential line in a student-visa application is the one most guides skip: the dependants box. Between 2024 and 2026 the UK, Canada and Australia each rewrote their family rules, and the old advice — “of course your spouse can come and work” — quietly became wrong.</p>
<h2>Sources</h2>
<p>Every verdict comes from the destination’s official immigration authority: GOV.UK and the UK Immigration Rules, IRCC, the Australian Department of Home Affairs, the German Federal Foreign Office and BAMF, the US Department of State, Ireland’s Immigration Service Delivery, the Dutch IND, Immigration New Zealand, Japan’s Immigration Services Agency, the Swedish Migration Agency, Spain’s official state bulletin and Ministry of Inclusion, Finland’s Migri, Norway’s UDI and Denmark’s SIRI (newtodenmark.dk). Rules checked {CHECKED} and re-checked on a rolling basis; the change log records every major shift we verify.</p>
<h2>Honest limits</h2>
<p>The checker answers the general rule for a course type. Sponsorships, scholarships, exchange agreements and individual circumstances create exceptions in both directions. Where a rule is genuinely unsettled, the page says so and tells you to check the current official text. Where we get a rule wrong, the change log records the correction — it already holds two: Spain’s family work rights and the Netherlands’ partner work ban, both corrected on 5 December 2026 after re-verification against the official sources.</p>
<p>{DISCLAIMER}</p>
</section>""")

PAGES["privacy/index.html"] = page(
    "Privacy — Family Rights Atlas",
    "The checker runs in your browser. No account, no family details uploaded — we neither need nor want them.",
    "/privacy/", """
<section class="hero"><h1>Privacy</h1></section>
<section>
<p>The checker runs entirely in your browser: the destination and course you pick never leave your device. We do not ask for names, passport details or family information, and there is no account to create. We do not collect, sell or share personal information. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
</section>""")

PAGES["404.html"] = head("Page not found — Family Rights Atlas", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero"><h1>404 — <span>wrong route</span></h1>
<p class="lede">That page does not exist. The checker does:</p>
<p><a class="btn" href="/">Open the family checker</a></p></section>""" + foot()


def build():
    _titles = {}
    for _rel, _h in PAGES.items():
        _m = re.search(r"<title>(.*?)</title>", _h)
        _titles[_rel] = _m.group(1) if _m else _rel
    _order = [_r for _r in PAGES if _r not in ("index.html", "404.html")]
    for rel, html in PAGES.items():
        if rel not in ("index.html", "404.html"):
            _idx = _order.index(rel)
            _picks = [_order[(_idx + _k) % len(_order)] for _k in range(1, len(_order))][:5]
            _links = "".join(
                f'<li><a href="/{_pp.replace("index.html", "")}">{_titles[_pp].split(" \u2014 ")[0].split(" | ")[0]}</a></li>'
                for _pp in _picks)
            _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
            html = html.replace('<div class="ad-slot" data-slot="page-bottom"></div>',
                                _block + '<div class="ad-slot" data-slot="page-bottom"></div>', 1)
            # Wave 3 ads: one in-content 300x250 right after the intro (hero)
            # section, where readers actually are — never over content.
            _hero = html.find('class="hero"')
            if _hero != -1:
                _close = html.find('</section>', _hero)
                if _close != -1:
                    _at = _close + len('</section>')
                    html = html[:_at] + '\n<div class="ad-slot" data-slot="in-content"></div>' + html[_at:]
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc></url>" for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"Family Rights Atlas built: {len(PAGES)} pages (incl. 404)")


if __name__ == "__main__":
    build()
