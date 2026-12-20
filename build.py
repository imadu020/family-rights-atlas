#!/usr/bin/env python3
"""Family Rights Atlas — can your family come on your student visa?
Static build, fleet pattern. Colour #37474F. Checked 5 December 2026,
re-verified 8 December 2026 (REVIEW_8DEC.md: 4 release-blocking fact
fixes — UK worked total, Australia partner work rights + exemption list,
Ireland funds figure — plus official-source links on every verdict).
Facts from official immigration sources (GOV.UK, IRCC, Home Affairs,
German missions, US State Dept, ISD Ireland, IND, INZ, ISA, Migrationsverket)."""
import json, os, re

BASE = "https://family-rights-atlas.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "8 December 2026"
CHECKED_ISO = "2026-12-08"
DISCLAIMER = ("Family Rights Atlas gives general information from official immigration sources, "
              "checked on the date shown. It is not legal advice. Family cases turn on individual "
              "facts — confirm with the immigration authority or a licensed adviser before you apply.")

NAV = [("Checker", "/"), ("UK 2024", "/uk-dependants-2024/"), ("Canada 2025", "/canada-sowp-2025/"),
       ("Australia 2026", "/australia-october-2026/"), ("All countries", "/countries-that-allow-spouse-on-student-visa/"),
       ("Funds table", "/extra-funds-table/"), ("About", "/about/")]


# Brand head integrated 18 Dec 2026: 13 Dec brand fix was hand-injected into
# HTML only (root og-image/favicon set); a rebuild would have reverted it.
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
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:alt" content="Family Rights Atlas — can your family come on your student visa?">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#37474F">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Nunito:wght@700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-head">
  <a class="brand" href="/"><img class="brand-logo" src="/assets/logo.svg" alt="" width="38" height="38">Family Rights <span>Atlas</span></a>
  <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
</header>
<main id="main" tabindex="-1">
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
        if path != "/privacy/":
            art = {"@context": "https://schema.org", "@type": "Article",
                   "headline": title.split(" — ")[0].split(" | ")[0],
                   "dateModified": CHECKED_ISO,
                   "mainEntityOfPage": BASE + path,
                   "publisher": {"@type": "Organization", "name": "Family Rights Atlas"}}
            ld_extra = ld_extra + '<script type="application/ld+json">' + json.dumps(art) + '</script>'
    return head(title, desc, path, ld_extra) + body + (directory() if path == "/" else "") + foot()


def checked_line(source_label=None, source_url=None):
    """The standard in-body trust line for guide pages: check date +
    the official source + the not-legal-advice line, on the first
    screen — not only in the footer (Phase 1 finding I-5)."""
    src = ""
    if source_label and source_url:
        src = f' · Official source: <a href="{source_url}" target="_blank" rel="noopener">{source_label}</a>'
    return (f'<p class="checked-line">Checked {CHECKED} against official immigration sources{src}'
            ' · Information, not legal advice.</p>')


TOOL_LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication",'
           '"name":"Family Rights Atlas checker","applicationCategory":"TravelApplication","operatingSystem":"Any",'
           '"offers":{"@type":"Offer","price":"0"},"url":"' + BASE + '/"}</script>')

TOOL_HTML = """<section class="tool" id="checker">
  <p class="eyebrow">01 · Checker</p>
  <h2>The family checker</h2>
  <p>Pick the destination and what you will study — the verdict updates as you choose. You get the three answers families actually ask for: can they come, can your spouse work, and what extra money must you show.</p>
  <noscript><div class="warn-box"><p><strong>The checker needs JavaScript.</strong> Without it, use the country guides: <a href="/uk-dependants-2024/">UK</a>, <a href="/canada-sowp-2025/">Canada</a>, <a href="/australia-october-2026/">Australia</a>, <a href="/germany-family-reunification/">Germany</a>, <a href="/usa-f2-rules/">USA</a>, <a href="/denmark-october-2026/">Denmark</a>, <a href="/finland-family-permit/">Finland</a>, <a href="/norway-family-immigration/">Norway</a> — and the <a href="/extra-funds-table/">extra-funds table</a>.</p></div></noscript>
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
  <p>Both of you studying? Pick one destination and each partner’s course. You each get your own checked verdict — exactly the same one the checker above gives — shown side by side: whether family could join each of you, and whether a spouse could work. The line underneath is the two verdicts’ own notes together (shown once if they are identical). Nothing new is worked out and nothing is reinterpreted.</p>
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
 '{"@type":"Question","name":"Which countries let a student spouse work in 2026?","acceptedAnswer":{"@type":"Answer","text":"Germany, Finland, Sweden and Norway (on a family immigration permit) allow a student spouse to work at every degree level in this checker. New Zealand allows it at master’s (level 9) and PhD level and for Green List qualifications; Japan allows limited work (up to 28 hours a week, with permission). Denmark allows it only for PhD students’ families since 1 October 2026. The USA (F-2), Spain (student family stay) and the Netherlands (partner of a student) do not allow the spouse to work."}},'
 '{"@type":"Question","name":"Can a taught master student bring dependants to the UK?","acceptedAnswer":{"@type":"Answer","text":"No. Since 1 January 2024, UK student dependants are limited to research-based postgraduate students (RQF level 7+, at least 9 months) and government-sponsored students starting courses that last longer than 6 months."}},'
 '{"@type":"Question","name":"Can my spouse work in Spain on a student family stay?","acceptedAnswer":{"@type":"Answer","text":"No. Under Royal Decree 1155/2024, in force since 20 May 2025, family members of higher-education students can be granted a stay to accompany the student, but that stay does not authorise them to work."}},'
 '{"@type":"Question","name":"What changed in Denmark on 1 October 2026?","acceptedAnswer":{"@type":"Answer","text":"For students in state-approved bachelor and master programmes who apply on or after 1 October 2026, accompanying family members can no longer be granted a residence permit. PhD students are not affected, per SIRI."}},'
 '{"@type":"Question","name":"How much extra money must a student family show in Finland?","acceptedAnswer":{"@type":"Answer","text":"Migri requires 800 euros a month for the student, plus, in the Helsinki metropolitan area, 610 euros a month for a spouse, 610 for the first child and 480 for the second child; amounts are lower in other municipality groups."}},'
 '{"@type":"Question","name":"Can my spouse work in the Netherlands if I study there?","acceptedAnswer":{"@type":"Answer","text":"No. The IND states that the partner of a person with a residence permit for study is not allowed to work in the Netherlands."}}]}</script>')

FAQ_HTML = """
<section>
  <p class="eyebrow">Official answers</p>
  <h2>Family questions, answered from the official rules</h2>
  <h3>Which countries let a student’s spouse work in 2026?</h3>
  <p>Germany, Finland, Sweden and Norway (on a family immigration permit) allow it at every degree level in this checker. New Zealand allows it at master’s (level 9) and PhD level and for Green List qualifications; Japan allows limited work (up to 28 hours a week, with permission). Denmark allows it only for PhD students’ families since 1 October 2026. The USA (F-2), Spain (student family stay) and the Netherlands (partner of a student) do not allow the spouse to work at all.</p>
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
    "Student Visa Family Rights Checker — Family Rights Atlas",
    "Free checker — can your family come on your student visa? 60 checked combinations, 15 destinations: who can come, spouse work rights, extra funds.",
    "/", f"""
<section class="hero hero-home">
  <div class="hero-grid">
    <div>
      <p class="eyebrow on-deep">Family Rights Atlas</p>
      <h1>Can your family come <span>with you.</span></h1>
      <p class="lede">Pick a destination and your course. Get the three answers that decide a family’s move — can they come, can your spouse work, and what extra funds must you show — read against official immigration sources. The UK, Canada and Australia rewrote these rules between 2024 and 2026. Free, no sign-up.</p>
      <div class="proof-stats">
        <div class="stat"><b>60</b><span>checked combinations</span></div>
        <div class="stat"><b>15</b><span>destinations</span></div>
        <div class="stat"><b>4</b><span>study levels</span></div>
      </div>
    </div>
    <div class="hero-panel" aria-label="A real checked verdict from the checker">
      <span class="v-tag" style="background:#1B7A43;color:#fff;display:inline-block;font-weight:800;text-transform:uppercase;letter-spacing:.05em;font-size:.8rem;padding:3px 10px;border-radius:999px">Your family can come</span>
      <h2>Germany — Bachelor’s degree</h2>
      <p>Family reunification is open to students at every level: your spouse applies for a family-reunification residence permit, and that permit allows unrestricted work in Germany.</p>
      <p><strong>Work:</strong> Your spouse can work.</p>
      <p><strong>Extra funds:</strong> No fixed family figure: you must show the household’s livelihood is secured and housing is adequate — your blocked account covers you; your family’s costs must be covered on top.</p>
      <p class="small">A real verdict from the checker below — checked {CHECKED} against official immigration sources; UK, Canada, Australia, Denmark and Finland re-verified 20 December 2026.</p>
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
    <div class="card"><h3>Finland — family can work, for now</h3><p>A family-ties permit gives your spouse an unrestricted right to work — but from 5 April 2027 a student must generally have lived in Finland a year before family can be granted a permit (Migri). <a href="/finland-family-permit/">Finland →</a></p></div>
    <div class="card"><h3>Norway — family immigration</h3><p>University students can be joined by family if the income test is met — and a spouse on the permit can work. <a href="/norway-family-immigration/">Norway →</a></p></div>
    <div class="card"><h3>Ireland — PhD only</h3><p>Dependants are generally not permitted for students — PhD study and some sponsored programmes are the exceptions. <a href="/ireland-student-dependants/">Ireland →</a></p></div>
    <div class="card"><h3>France — the visitor route</h3><p>No dependant visa attaches to a student visa; a spouse usually comes as a visitor, without work rights. <a href="/france-student-family/">France →</a></p></div>
    <div class="card"><h3>Netherlands — come, no work</h3><p>A partner can join if the IND income norm is met — and is not allowed to work while you study. <a href="/netherlands-student-partner/">Netherlands →</a></p></div>
    <div class="card"><h3>New Zealand — level 9 opens work</h3><p>A master’s or PhD student’s partner gets an open work visa; Green List bachelor’s qualifications qualify too. <a href="/new-zealand-student-family/">New Zealand →</a></p></div>
    <div class="card"><h3>Japan — dependant status</h3><p>Family can hold Dependant status at every level; a spouse may work up to 28 hours a week with permission. <a href="/japan-dependant-status/">Japan →</a></p></div>
    <div class="card"><h3>Sweden — family can work</h3><p>Family permits run alongside the student permit, and family members are generally allowed to work. <a href="/sweden-student-family/">Sweden →</a></p></div>
    <div class="card"><h3>Spain — come, no work</h3><p>Family can accompany a higher-education student since May 2025 — the family stay carries no work right. <a href="/spain-student-family-stay/">Spain →</a></p></div>
    <div class="card"><h3>Taught master’s rescue plan</h3><p>Already holding a taught-master’s offer? The honest routes that still keep a family together. <a href="/taught-masters-with-family/">The guide →</a></p></div>
  </div>
  <h2>Before you choose a country</h2>
  <p>Three questions decide a family’s life abroad: <strong>can they come, can your spouse work, and what extra funds must you prove?</strong> The <a href="/countries-that-allow-spouse-on-student-visa/">all-countries comparison</a> puts every destination side by side, <a href="/can-my-spouse-work-on-a-student-visa/">can my spouse work?</a> answers the income question country by country, the <a href="/extra-funds-table/">extra-funds calculator and table</a> puts the money side by side, <a href="/children-and-schooling/">children and schooling</a> covers the school question, and the <a href="/change-log-2024-2026/">2024–2026 change log</a> shows how fast these rules are moving — which is why every page here carries its check date.</p>
</section>
<section>
  <p class="eyebrow">Answer in 10 seconds</p>
  <h2>Answer in 10 seconds</h2>
  <h3>Can a bachelor’s student bring a spouse anywhere?</h3>
  <p>Yes — in 7 of the 15 destinations checked here family can come at bachelor’s level (Germany, the United States, Japan, Sweden, Spain, Finland and Norway), with conditions in France, the Netherlands and New Zealand. The UK, Canada, Australia, Ireland and Denmark are closed on this route outside defined exceptions. <a href="/can-bachelor-students-bring-spouse/">The bachelor’s map →</a></p>
  <h3>Which countries are best for PhD students with family?</h3>
  <p>Research students get the widest choice: family can come in 13 of 15 destinations, and a spouse can work in most of them. The honest comparison, including the one-income traps, is on the <a href="/best-countries-phd-students-with-family/">PhD + family page →</a></p>
  <h3>What changes in Finland on 5 April 2027?</h3>
  <p>Migri: for family applications submitted on or after 5 April 2027, the student must generally have lived in Finland on a residence permit for at least one year before a family member can be granted a permit. Applications before that date are not caught by the wait. <a href="/finland-family-permit/">Finland rules →</a></p>
  <p class="small">Free · No sign-up · Checker runs on your device · Information, not legal advice.</p>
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
    "UK Student Dependants 2024 — Who Can Still Bring Family",
    "Since 1 January 2024 only research-based postgraduates and government-sponsored students can bring UK dependants. Funds £845/£680 a month; work rights.",
    "/uk-dependants-2024/", """
<section class="hero"><h1>The UK after January 2024: <span>research degrees only</span></h1>
<p class="lede">For courses starting on or after 1 January 2024, the UK limited student dependants to two groups: students on research-based higher degrees, and government-sponsored students. Everyone else studies alone.</p></section>
<section>
<h2>Who can bring a partner or children</h2>
<ul>
<li><strong>PhD and doctorate students</strong> — yes.</li>
<li><strong>Research-based higher degrees</strong> — a master’s by research or similar at RQF level 7 or above, lasting at least 9 months — yes.</li>
<li><strong>Government-sponsored students</strong> starting a course that lasts longer than 6 months — yes.</li>
<li><strong>Taught master’s, bachelor’s, diplomas</strong> — no, whatever the university’s ranking.</li>
</ul>
<h2>The money</h2>
<p>Each dependant needs <strong>£845 a month in London</strong> or <strong>£680 a month outside London</strong>, for up to 9 months, held for 28 days like your own maintenance. A partner and child in London therefore add up to <strong>£15,210</strong> of evidence (£845 × 9 months × 2 dependants). The calculator at <a href="https://fundsproof.pages.dev">FundsProof</a> adds dependants to your UK total.</p>
<h2>The work</h2>
<p>A dependant partner can usually work full-time, including self-employment — with narrow exclusions such as professional sportsperson roles. That second income is exactly why the route mattered, and why its closure changed so many families’ plans.</p>
<p><a href="/?dest=united-kingdom#checker">Check another destination →</a></p>
</section>""")

PAGES["canada-sowp-2025/index.html"] = page(
    "Canada SOWP 2025 — Which Students’ Spouses Still Qualify",
    "From 21 January 2025, spousal open work permits require a master’s of 16+ months, a doctorate, or a listed professional degree. Children are out of the measure.",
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
<p><a href="/?dest=canada#checker">Check another destination →</a></p>
</section>""")

PAGES["australia-october-2026/index.html"] = page(
    "Australia’s Oct 2026 Family Change — Exemptions Only",
    "From 2 October 2026, family on an Australian student visa is exemptions-only — PhD, sponsored, Pacific/ASEAN nationals — and adding family later is closed.",
    "/australia-october-2026/", """
<section class="hero"><h1>Australia, 2 October 2026: <span>family by exemption only</span></h1>
<p class="lede">Australia’s change is the sharpest of the three: from 2 October 2026, family members can be included on a student visa only where an exemption applies — and the old fallback, adding family later as subsequent entrants, is closed.</p></section>
<section>
<h2>Who is inside the exemptions</h2>
<ul>
<li><strong>PhD students</strong> — family inclusion remains available.</li>
<li><strong>Certain sponsored and scholarship students</strong> named in the exemption list.</li>
<li><strong>Eligible nationals of Pacific Island and ASEAN countries</strong> named in the exemption list.</li>
<li><strong>Students whose family is already included</strong> on a current student visa.</li>
<li>Everyone else — bachelor’s, taught master’s, vocational — is generally outside, whatever the course length.</li>
</ul>
<h2>What “no subsequent entrants” means</h2>
<p>Before, a student could arrive alone and apply to bring family later. That sequencing is gone: if your family is not includable at the start under an exemption, there is no later door. Families must decide before the first application, not after the first semester.</p>
<h2>Work rights where family is included</h2>
<p>Under Home Affairs condition 8104, the partner of a student studying a <strong>master’s — coursework, extended or by research — or a PhD</strong> has unlimited work rights. Partners of other students who hold family status are capped at <strong>48 hours per fortnight</strong> — and for family members that cap applies <strong>at all times, including course breaks</strong>, unlike the student’s own cap, which pauses when the course is out of session.</p>
<h2>The money</h2>
<p>Where family is included: your A$29,710 base, plus <strong>A$10,394</strong> for a partner, <strong>A$4,449</strong> per child and <strong>A$13,502</strong> per school-age child, plus course fees and travel. <a href="https://fundsproof.pages.dev/australia-funds/">The Australia funds stack →</a></p>
<p><a href="/?dest=australia#checker">Check another destination →</a></p>
</section>""")

PAGES["germany-family-reunification/index.html"] = page(
    "Germany Family Reunification for Students — The Open Door",
    "Germany lets students at every level bring a spouse, and the family permit allows unrestricted work. The real tests: livelihood, housing and insurance.",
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
<p><a href="/?dest=germany#checker">Check another destination →</a></p>
</section>""")

PAGES["usa-f2-rules/index.html"] = page(
    "USA F-2 Rules — Family Can Come; a Spouse Can Never Work",
    "F-2 dependants can accompany any F-1 student at any level. The price is absolute: an F-2 spouse may not work in the United States, in any job, on that status.",
    "/usa-f2-rules/", """
<section class="hero"><h1>The F-2 bargain: <span>together, on one income</span></h1>
<p class="lede">The United States is the mirror image of the new UK rules: any F-1 student — bachelor’s, master’s, PhD — may bring a spouse and unmarried children under 21. But the F-2 spouse’s work ban is total.</p></section>
<section>
<h2>The rules</h2>
<ul>
<li><strong>Who:</strong> spouse and unmarried children under 21, each with their own F-2 I-20 from your school.</li>
<li><strong>Work:</strong> an F-2 spouse may <strong>never</strong> be employed in the US — no part-time work, and no remote work for any employer, US or foreign, while physically in the US. No exceptions on F-2 status.</li>
<li><strong>Study:</strong> an F-2 spouse may study part-time or recreationally; full-time study needs their own F-1.</li>
<li><strong>Children:</strong> F-2 children may attend elementary and secondary school full-time.</li>
<li><strong>Money:</strong> your school adds a stated amount per dependant to your I-20 funding evidence — amounts are set school by school, not nationally.</li>
</ul>
<h2>Planning around the ban</h2>
<p>Families who thrive on F-2 plan the whole degree on one income plus savings: assistantships (which only the F-1 can hold), lower-cost cities, and a spouse using the years for part-time study toward their own status later. What does not work is assuming the ban will bend — it is the oldest, hardest line in US student immigration.</p>
<p><a href="/?dest=united-states#checker">Check another destination →</a></p>
</section>""")

PAGES["extra-funds-table/index.html"] = page(
    "Dependant Funds Calculator — Extra Money by Country",
    "Free calculator: how much extra proof of funds a spouse and children add in the UK, Canada, Australia, Sweden, Spain, Finland and Denmark — checked figures.",
    "/extra-funds-table/", """
<section class="hero"><h1>Dependant funds calculator: <span>what a family adds</span></h1>
<p class="lede">Every country that lets family come charges for it in evidence. These are the verified dependant amounts, checked 8 December 2026 — full calculators live at <a href="https://fundsproof.pages.dev">FundsProof</a>.</p></section>
<section class="tool" id="funds-calculator">
  <p class="eyebrow">Free calculator</p>
  <h2>How much extra must your family show?</h2>
  <p>Pick the destination and your family — the extra proof of funds updates as you choose. Only countries with a published per-family-member figure are calculated; where no fixed figure exists, the calculator says so instead of inventing one. Figures checked 8 December 2026 against official sources.</p>
  <noscript><div class="warn-box"><p><strong>The calculator needs JavaScript.</strong> The full verified table below works without it.</p></div></noscript>
  <div class="tool-grid">
    <label>Destination
      <select id="fc-country">
        <option value="united-kingdom">United Kingdom</option>
        <option value="canada">Canada</option>
        <option value="australia">Australia</option>
        <option value="germany">Germany</option>
        <option value="united-states">United States (F-2)</option>
        <option value="ireland">Ireland</option>
        <option value="france">France</option>
        <option value="netherlands">Netherlands</option>
        <option value="new-zealand">New Zealand</option>
        <option value="japan">Japan</option>
        <option value="sweden">Sweden</option>
        <option value="spain">Spain</option>
        <option value="finland">Finland</option>
        <option value="norway">Norway</option>
        <option value="denmark">Denmark</option>
      </select>
    </label>
    <label>Children coming with you
      <input id="fc-children" type="number" min="0" max="10" step="1" value="1" inputmode="numeric">
    </label>
    <label>Of those, school-age (Australia)
      <input id="fc-school" type="number" min="0" max="10" step="1" value="0" inputmode="numeric">
    </label>
    <label>Months to evidence
      <input id="fc-months" type="number" min="1" max="24" step="1" value="9" inputmode="numeric">
    </label>
  </div>
  <div class="tool-grid">
    <label class="check-field"><input id="fc-spouse" type="checkbox" checked> Spouse / partner coming too</label>
    <label class="check-field"><input id="fc-london" type="checkbox" checked> Studying in London (UK rate)</label>
  </div>
  <div id="fc-result" aria-live="polite"></div>
  <p class="small">Worked example: a UK research student in London with a spouse and one child evidences 2 × £845 × 9 months = <strong>£15,210</strong> extra — the calculator above gives exactly that. Information, not legal advice.</p>
</section>
<script src="/assets/js/tool.js"></script>

<section>
<div class="table-wrap">
<table class="data">
<tr><th>Destination</th><th>Partner adds</th><th>Each child adds</th></tr>
<tr><td>United Kingdom</td><td>£845/month (London) or £680/month, up to 9 months</td><td>Same rate per child</td></tr>
<tr><td>Canada</td><td colspan="2">Family table: CAD 23,448 (1 person) → 29,192 (2) → 35,888 (3) → 43,572 (4) → 49,419 (5) → 55,736 (6) → 62,054 (7)</td></tr>
<tr><td>Australia</td><td>A$10,394 per year</td><td>A$4,449 per year, plus A$13,502 if school-age</td></tr>
<tr><td>Germany</td><td colspan="2">No fixed family table — household livelihood and housing must be evidenced. The student’s own blocked account is €11,904 for 2026; family costs sit on top</td></tr>
<tr><td>United States</td><td colspan="2">Set by your school on the I-20 — varies by institution</td></tr>
<tr><td>Ireland</td><td colspan="2">Household evidence on top of €10,000/year (Immigration Service Delivery) — only where dependants are permitted (mainly PhD)</td></tr>
<tr><td>France</td><td colspan="2">No student-dependant route; a visitor spouse shows their own resources</td></tr>
<tr><td>Netherlands</td><td colspan="2">Student study norm (higher education, 2026): €1,130.77/month (IND). A partner application carries its own IND income requirement, published half-yearly</td></tr>
<tr><td>New Zealand</td><td colspan="2">Support funds for the family’s first year at INZ-published rates</td></tr>
<tr><td>Japan</td><td colspan="2">Stable household support evidenced over several months; university guidance applies</td></tr>
<tr><td>Sweden</td><td>SEK 4,440/month</td><td>SEK 2,664/month per child (on top of SEK 10,656/month for the student, 2026 applications)</td></tr>
<tr><td>Spain</td><td>€450/month (75% of IPREM) for the first family member</td><td>€300/month (50% of IPREM) for each additional family member; student shows €600/month (100% of IPREM)</td></tr>
<tr><td>Finland</td><td>€610/month (Helsinki area; €550/€520 in other municipality groups)</td><td>€610/month first child, €480/month second child, €360/month for a third and each further child (Helsinki area), on top of €800/month for the student</td></tr>
<tr><td>Norway</td><td colspan="2">Household test, not per person: the student sponsor must show at least NOK 368,683/year before tax (UDI checklist)</td></tr>
<tr><td>Denmark</td><td colspan="2">PhD families only since Oct 2026: DKK 7,426/month per family member (2026 level, up to 12 months); waived if the PhD student is salaried by a university or company</td></tr>
</table>
</div>
<p class="small">Where a country publishes norms through its own calculator or yearly notice rather than a fixed table, we say so instead of inventing a number. Course fees, insurance and travel sit on top of every figure here.</p>
<p class="checked-line">Official sources for this table: <a href="https://www.gov.uk/student-visa/family-members" target="_blank" rel="noopener">GOV.UK</a> · <a href="https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/help-your-spouse-common-law-partner-work-canada.html" target="_blank" rel="noopener">IRCC</a> · <a href="https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500" target="_blank" rel="noopener">Home Affairs</a> · <a href="https://www.make-it-in-germany.com/en/visa-residence/family-reunification" target="_blank" rel="noopener">Make it in Germany</a> · <a href="https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html" target="_blank" rel="noopener">US Dept. of State</a> · <a href="https://www.irishimmigration.ie/coming-to-study-in-ireland/" target="_blank" rel="noopener">ISD Ireland</a> · <a href="https://france-visas.gouv.fr/en/" target="_blank" rel="noopener">France-Visas</a> · <a href="https://ind.nl/en/residence-permits/family-and-partner/residence-permit-for-partner" target="_blank" rel="noopener">IND</a> · <a href="https://www.immigration.govt.nz/visas/partner-of-a-student-work-visa/" target="_blank" rel="noopener">Immigration NZ</a> · <a href="https://www.moj.go.jp/isa/applications/status/dependent.html" target="_blank" rel="noopener">ISA Japan</a> · <a href="https://www.migrationsverket.se/en/you-want-to-apply/study.html" target="_blank" rel="noopener">Migrationsverket</a> · <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2024-24099" target="_blank" rel="noopener">BOE (Spain)</a> · <a href="https://migri.fi/en/income-requirement" target="_blank" rel="noopener">Migri</a> · <a href="https://www.udi.no/en/want-to-apply/family-immigration/" target="_blank" rel="noopener">UDI</a> · <a href="https://nyidanmark.dk/en-GB/You-want-to-apply/Family/Accompanying-family-members" target="_blank" rel="noopener">SIRI</a></p>
<p><a href="/#checker">Back to the checker →</a></p>
</section>""")

PAGES["change-log-2024-2026/index.html"] = page(
    "Student Dependant Rules — The 2024–2026 Change Log",
    "Three years that redrew the family map: UK January 2024, Canada January 2025, Australia October 2026 — dated, sourced, and kept current.",
    "/change-log-2024-2026/", """
<section class="hero"><h1>2024–2026: <span>three years that redrew the map</span></h1>
<p class="lede">Student-family rules used to change slowly. Then three of the biggest destinations rewrote them in three consecutive years. This log keeps the dates straight — because which rule applies to you depends on when your course starts.</p></section>
<section>
<div class="table-wrap">
<table class="data">
<tr><th>Date</th><th>Change</th></tr>
<tr><td>1 Jan 2024</td><td><strong>UK:</strong> dependants limited to research-based postgraduate and government-sponsored students, for courses starting on or after this date.</td></tr>
<tr><td>21 Jan 2025</td><td><strong>Canada:</strong> spousal open work permits limited to master’s (16+ months), doctoral, listed professional programmes and IRCC eligible programmes; dependent children leave the family measure.</td></tr>
<tr><td>20 May 2025</td><td><strong>Spain:</strong> new immigration regulation (Royal Decree 1155/2024) takes effect: higher-education students’ family members can be granted a stay to accompany them — and that stay does <strong>not</strong> authorise the family members to work. (This corrects our launch entry, which repeated early summaries claiming work authorisation had opened; the official text and the Ministry of Inclusion sheet say otherwise.) Family funds: 75% of IPREM for the first family member, 50% for each additional one.</td></tr>
<tr><td>1 Oct 2026</td><td><strong>Denmark:</strong> for students in state-approved bachelor’s and master’s programmes applying on or after this date, accompanying family members can no longer be granted a residence permit; the post-study job-seeking period falls from 3 years to 1 year. PhD students are not affected (SIRI, published 30 September 2026).</td></tr>
<tr><td>2 Oct 2026</td><td><strong>Australia:</strong> family inclusion restricted to exemptions; subsequent-entrant family applications closed.</td></tr>
<tr><td>5 Dec 2026</td><td><strong>Netherlands (verified, no rule change):</strong> IND confirms the partner of a study-permit holder is not allowed to work. Our checker previously described Dutch partner work rights as “following the permit endorsement” — corrected to a plain no.</td></tr>
<tr><td>5 Apr 2027<br>(announced Dec 2026)</td><td><strong>Finland:</strong> for student-family applications submitted on or after this date, the student must generally have lived in Finland on a residence permit for at least one year before a family member can be granted a permit; maximum processing time rises from 3 to 9 months. Applications before 5 April 2027 are not caught by the wait (Migri, checked 18 Dec 2026). <a href="/finland-family-permit/">Finland page →</a></td></tr>
<tr><td>8 Dec 2026</td><td><strong>Our corrections (re-verification against official sources):</strong> Australia — partner work rights corrected: partners of master’s students (coursework, extended or by research) have unlimited work rights under condition 8104, not only master’s-by-research partners, and the family 48-hour cap applies at all times including course breaks; the exemption list now also names eligible Pacific Island and ASEAN nationals. Ireland — the student living figure is <strong>€10,000</strong> a year (Immigration Service Delivery), not €12,000. UK — a worked total on the UK page mixed the London and outside-London rates; a partner and child in London add up to <strong>£15,210</strong>, not £13,725.</td></tr>
</table>
</div>
<h2>How to use a change log</h2>
<p>Find your course start date, then read the rule that was in force for that start — transitional protection often covers students already enrolled. And assume the log will grow: family rules are now an active policy lever in every major destination. We re-check this atlas on a rolling basis and date every page.</p>
<p class="checked-line">Official sources behind this log: <a href="https://www.gov.uk/student-visa/family-members" target="_blank" rel="noopener">GOV.UK</a> · <a href="https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/help-your-spouse-common-law-partner-work-canada.html" target="_blank" rel="noopener">IRCC</a> · <a href="https://www.boe.es/buscar/act.php?id=BOE-A-2024-24099" target="_blank" rel="noopener">BOE — RD 1155/2024</a> · <a href="https://nyidanmark.dk/en-GB/You-want-to-apply/Family/Accompanying-family-members" target="_blank" rel="noopener">SIRI</a> · <a href="https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500" target="_blank" rel="noopener">Home Affairs</a> · <a href="https://ind.nl/en/residence-permits/family-and-partner/residence-permit-for-partner" target="_blank" rel="noopener">IND</a> · <a href="https://migri.fi/en/-/legislative-amendments-affecting-students-and-their-family-members-to-enter-into-force-during-the-year-2027" target="_blank" rel="noopener">Migri (2027 amendments)</a></p>
<p><a href="/#checker">Check your destination →</a></p>
</section>""")

PAGES["taught-masters-with-family/index.html"] = page(
    "Taught Master’s With a Family — Routes That Still Work",
    "A taught master’s plus a family is the profile the 2024–2026 rules hit hardest. What still works: Canada 16+ months, NZ level 9, Germany, Finland, research.",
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
<p class="checked-line">Official sources for the routes above: <a href="https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/help-your-spouse-common-law-partner-work-canada.html" target="_blank" rel="noopener">IRCC</a> · <a href="https://www.immigration.govt.nz/visas/partner-of-a-student-work-visa/" target="_blank" rel="noopener">Immigration NZ</a> · <a href="https://migri.fi/en/income-requirement" target="_blank" rel="noopener">Migri</a> · <a href="https://www.udi.no/en/want-to-apply/family-immigration/" target="_blank" rel="noopener">UDI</a> · <a href="https://www.make-it-in-germany.com/en/visa-residence/family-reunification" target="_blank" rel="noopener">Make it in Germany</a> · <a href="https://www.gov.uk/student-visa/family-members" target="_blank" rel="noopener">GOV.UK</a> · <a href="https://nyidanmark.dk/en-GB/You-want-to-apply/Family/Accompanying-family-members" target="_blank" rel="noopener">SIRI</a></p>
<p><a href="/#checker">Run your combination through the checker →</a></p>
</section>""")

PAGES["children-and-schooling/index.html"] = page(
    "Children & Schooling on a Student Visa — Parents’ Guide",
    "Can your children attend school abroad, is it free, and what changed for children in Canada’s 2025 rules and Australia’s 2026 rules — the parent’s page.",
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
<p>Even where school is “free”, the funds evidence is not: Australia prices a school-age child at A$13,502 a year before fees, and Canada’s family table rises by roughly CAD 5,700–7,700 per person. Run the whole household through <a href="https://fundsproof.pages.dev">FundsProof</a> before the school conversation, not after.</p>
<p class="checked-line">Official sources for this page: <a href="https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html" target="_blank" rel="noopener">US Dept. of State</a> · <a href="https://www.gov.uk/student-visa/family-members" target="_blank" rel="noopener">GOV.UK</a> · <a href="https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/help-your-spouse-common-law-partner-work-canada.html" target="_blank" rel="noopener">IRCC</a> · <a href="https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500" target="_blank" rel="noopener">Home Affairs</a> · <a href="https://www.immigration.govt.nz/visas/partner-of-a-student-work-visa/" target="_blank" rel="noopener">Immigration NZ</a> · <a href="https://nyidanmark.dk/en-GB/You-want-to-apply/Family/Accompanying-family-members" target="_blank" rel="noopener">SIRI</a></p>
<p><a href="/#checker">Back to the checker →</a></p>
</section>""")

PAGES["denmark-october-2026/index.html"] = page(
    "Denmark Oct 2026 — Family Closed for New Students Below PhD",
    "From 1 October 2026, no accompanying-family permits for new bachelor’s and master’s students in Denmark. PhD exempt — SIRI rules, funds, work rights.",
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
<p><a href="/?dest=denmark#checker">Check another destination →</a></p>
</section>""")

PAGES["finland-family-permit/index.html"] = page(
    "Finland Family Permit for Students — Spouse Can Work Freely",
    "Finland lets a student’s spouse, partner and children under 18 apply on family ties — with an unrestricted right to work. Migri income figures inside.",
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
<h2>Changing on 5 April 2027: the one-year wait</h2>
<div class="warn-box"><p><strong>Plan around this date.</strong> Migri announced in December 2026 that, for applications submitted <strong>on or after 5 April 2027</strong>, granting a residence permit to a student’s family member will as a rule require the student to have lived in Finland with a residence permit for <strong>at least one year</strong> first. Family applications submitted before 5 April 2027 are not caught by the wait. The maximum processing time for student family applications also rises from 3 to 9 months from the same date. Source: <a href="https://migri.fi/en/-/legislative-amendments-affecting-students-and-their-family-members-to-enter-into-force-during-the-year-2027" target="_blank" rel="noopener">Migri — legislative amendments affecting students and their family members (2027)</a>, checked 18 December 2026.</p></div>
<p>Until then the current rules above apply. If your family’s timing straddles April 2027, the application date — not your course start — is what Migri says decides which rule you are under. Confirm on Migri before you book anything: information, not legal advice.</p>
<p><a href="/?dest=finland#checker">Check another destination →</a></p>
</section>""")

PAGES["norway-family-immigration/index.html"] = page(
    "Norway Family Immigration for Students — Income Test & Work",
    "University students in Norway can be joined by spouse, cohabitant and children through family immigration. UDI income test: NOK 368,683 a year; spouse works.",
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
<p><a href="/?dest=norway#checker">Check another destination →</a></p>
</section>""")

PAGES["ireland-student-dependants/index.html"] = page(
    "Ireland Student Dependants — PhD and Sponsored Cases Only",
    "Ireland generally does not permit student dependants — the exceptions are PhD study and some government-sponsored programmes. Student figure: €10,000 a year.",
    "/ireland-student-dependants/", """
<section class="hero"><h1>Ireland: <span>dependants are the exception</span></h1>
<p class="lede">Ireland runs one of the tightest family policies in this atlas: students generally cannot bring dependants at all. The door exists — but it opens mainly for PhD students and some government-sponsored programmes.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Bachelor’s:</strong> Ireland generally does not permit dependants of students, outside limited cases such as PhD study and some government-sponsored programmes.</li>
<li><strong>Taught master’s (either length):</strong> student dependants are generally not permitted; a taught master’s is not one of the limited exceptions, and length does not change it.</li>
<li><strong>Research master’s / PhD:</strong> PhD students fall inside Ireland’s limited exceptions and can apply to bring family. A partner’s permission to work depends on the stamp granted — check the current ISD guidance before relying on it.</li>
</ul>
<h2>The money</h2>
<p>Where dependants are permitted at all, you must show funds for the whole household on top of the <strong>€10,000-a-year</strong> student living figure (Immigration Service Delivery).</p>
<p><a href="/?dest=ireland#checker">Check Ireland in the checker →</a></p>
</section>""")

PAGES["france-student-family/index.html"] = page(
    "France Student Family — No Dependant Visa; Visitor Route",
    "France has no dependant visa on a student visa: a spouse usually comes as a long-stay visitor, with no right to work. The Talent Passport family exception.",
    "/france-student-family/", """
<section class="hero"><h1>France: <span>no dependant visa on a student visa</span></h1>
<p class="lede">France never attached a family visa to its student visa. A spouse who wants to live with a student in France usually applies for a long-stay visitor visa in their own right — and that visa carries no right to work.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Bachelor’s and taught master’s:</strong> no automatic family route exists for students, whatever the course length. Your spouse’s realistic options are a visitor long-stay visa (no work) or a status of their own.</li>
<li><strong>Research master’s / PhD:</strong> doctoral candidates hosted under a research agreement can fall under the Talent Passport family route instead — worth checking, as it does carry family and work rights. On the plain student visa, a spouse is a visitor without work rights.</li>
</ul>
<h2>The money</h2>
<p>No dependant amount exists on the student route — a spouse on a visitor visa must show their own resources.</p>
<p><a href="/?dest=france#checker">Check France in the checker →</a></p>
</section>""")

PAGES["netherlands-student-partner/index.html"] = page(
    "Netherlands Student Partner — Can Come; Cannot Work (IND)",
    "A student’s partner can join in the Netherlands if the IND household income norm is met — but the IND states a student’s partner is not allowed to work.",
    "/netherlands-student-partner/", """
<section class="hero"><h1>Netherlands: <span>your partner can come — and cannot work</span></h1>
<p class="lede">The Netherlands splits the two family questions cleanly. Joining you is possible if the household meets the IND income requirement. Working is not: the IND states plainly that the partner of a study-permit holder is not allowed to work.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Bachelor’s and taught master’s:</strong> family reunification is possible for students who meet the IND income requirement — you must prove sufficient, sustainable means for the household, which is the real barrier on a student budget. Plan on one income: your partner cannot work.</li>
<li><strong>Research master’s / PhD:</strong> possible if the household meets the IND income norm; employed PhD candidates usually clear it through salary. Note the IND rule covers study-permit holders — a researcher-permit route is different, so check which permit you actually hold.</li>
</ul>
<h2>The money</h2>
<p>The IND’s 2026 study norm for higher education is <strong>€1,130.77 a month</strong> for the student. A partner application carries its own IND income requirement, published half-yearly in the IND required-amounts table — check the current figure before you apply.</p>
<p><a href="/?dest=netherlands#checker">Check the Netherlands in the checker →</a></p>
</section>""")

PAGES["new-zealand-student-family/index.html"] = page(
    "New Zealand Student Family — Partner Work Visa From Level 9",
    "A master’s (level 9) or PhD student’s partner can get an open work visa in NZ; Green List bachelor’s qualifications also qualify. Visitor route below that.",
    "/new-zealand-student-family/", """
<section class="hero"><h1>New Zealand: <span>level 9 opens the work visa</span></h1>
<p class="lede">New Zealand ties the family answer to the qualification level. Study at level 9 or 10 — a master’s or doctorate — and your partner can apply for a Partner of a Student Work Visa with open work rights. Below that, the partner route is a visitor visa.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Bachelor’s:</strong> a partner can usually only come on a visitor visa — the Partner of a Student Work Visa is reserved for higher and Green List qualifications. A visitor cannot work. <em>Exception:</em> if your bachelor’s is a Green List qualification, your partner can apply for the work visa.</li>
<li><strong>Taught master’s (either length):</strong> a master’s is level 9 — your partner can apply for a Partner of a Student Work Visa and work in any job. Children can apply as dependants.</li>
<li><strong>Research master’s / PhD:</strong> your partner can apply for the work visa with open work rights, and PhD students pay domestic-level fees — the strongest family package in this guide.</li>
</ul>
<h2>The money</h2>
<p>You must show funds for yourself plus support for your family for the first year, at the rates Immigration New Zealand publishes.</p>
<p><a href="/?dest=new-zealand#checker">Check New Zealand in the checker →</a></p>
</section>""")

PAGES["japan-dependant-status/index.html"] = page(
    "Japan Dependant Status for Students — Spouse Works 28 Hours",
    "A student’s spouse and children can hold Dependant status in Japan; a spouse may work up to 28 hours a week with the activity permission. Funds: stable support.",
    "/japan-dependant-status/", """
<section class="hero"><h1>Japan: <span>dependant status, part-time work</span></h1>
<p class="lede">Japan’s answer is the same at every study level: your spouse and children can hold Dependant status, and a dependant spouse may work part-time — up to 28 hours a week — after receiving permission to engage in other activities.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Every level — bachelor’s, taught master’s, research master’s / PhD:</strong> Dependant status is available for your spouse and children; your spouse may work up to 28 hours a week with the activity permission.</li>
</ul>
<h2>The money</h2>
<p>No single national figure: your university and immigration look for stable support for the household, evidenced over several months.</p>
<p><a href="/?dest=japan#checker">Check Japan in the checker →</a></p>
</section>""")

PAGES["sweden-student-family/index.html"] = page(
    "Sweden Student Family Permits — Family Can Come and Work",
    "Family members can get residence permits alongside a Swedish student permit and are generally allowed to work. Maintenance: SEK 10,656 + 4,440 + 2,664 a month.",
    "/sweden-student-family/", """
<section class="hero"><h1>Sweden: <span>family comes, family can work</span></h1>
<p class="lede">Sweden keeps the open model at every degree level: family members can get residence permits alongside a student permit, and accompanying family members are generally allowed to work. The test is the household maintenance requirement.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Every level — bachelor’s, taught master’s, research master’s / PhD:</strong> your family can apply with you; family members are generally allowed to work. Doctoral students’ families can accompany them on the same terms.</li>
</ul>
<h2>The money</h2>
<p>For 2026 applications the Migration Agency maintenance requirement is <strong>SEK 10,656 a month</strong> for you, plus <strong>SEK 4,440 a month</strong> for a spouse or cohabiting partner and <strong>SEK 2,664 a month</strong> for each child.</p>
<p><a href="/?dest=sweden#checker">Check Sweden in the checker →</a></p>
</section>""")

PAGES["spain-student-family-stay/index.html"] = page(
    "Spain Student Family Stay — Family Can Come; Cannot Work",
    "Under RD 1155/2024, higher-education students’ families can be granted a stay to accompany them — but it does not authorise work. Funds: IPREM 100/75/50%.",
    "/spain-student-family-stay/", """
<section class="hero"><h1>Spain: <span>family can come — the stay carries no work right</span></h1>
<p class="lede">Spain’s 2025 immigration regulation (Royal Decree 1155/2024, in force since 20 May 2025) lets higher-education students’ family members be granted a stay to accompany them. What it does not do — despite early summaries claiming otherwise — is authorise those family members to work.</p></section>
<section>
<h2>The verdicts, level by level</h2>
<ul>
<li><strong>Every level — bachelor’s, taught master’s, research master’s / PhD:</strong> families can accompany the student under the 2025 regulation, and the family stay carries no right to work. A spouse who wants to work needs a route of their own.</li>
</ul>
<h2>The money</h2>
<p>IPREM-based, per the Spanish Ministry of Inclusion: you show 100% of IPREM (<strong>€600 a month</strong>), plus 75% of IPREM (<strong>€450 a month</strong>) for the first family member and 50% (<strong>€300 a month</strong>) for each additional family member.</p>
<p><a href="/?dest=spain#checker">Check Spain in the checker →</a></p>
</section>""")


# ------------------------------------------------------------ 11 Dec 2026
# SEO/query pass: the 60 verdicts were JS-only, so search engines could not
# read them. These two pages render the SAME verified checker data as static
# HTML (loaded from assets/js/tool.js at build time — single source of
# truth, zero drift), targeting the comparison / spouse-work queries.
import subprocess as _sp
_ATLAS = json.loads(_sp.check_output(
    ["node", "-e", "const a=require('./assets/js/tool.js');"
     "console.log(JSON.stringify({LEVELS:a.LEVELS,DESTS:a.DESTS,GUIDES:a.GUIDES}))"],
    cwd=ROOT, text=True))
_COME_CHIP = {"yes": ("Can come", "chip-yes"), "limited": ("With conditions", "chip-limited"),
              "no": ("Cannot come", "chip-no")}
_WORK_CHIP = {"yes": ("Spouse can work", "chip-yes"), "limited": ("Work limited", "chip-limited"),
              "no": ("Spouse cannot work", "chip-no"), "na": ("—", "chip-na")}


def _chip(mapping, key):
    label, cls = mapping[key]
    return f'<span class="chip {cls}">{label}</span>'


def _names_where(level, field, value):
    return [d["name"] for d in _ATLAS["DESTS"].values() if d["by"][level][field] == value]


def _faq_ld(pairs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'


def _matrix_table():
    head = "".join(f'<th data-level="{lid}">{label}</th>' for lid, label in _ATLAS["LEVELS"])
    rows = ""
    for dest_id, d in _ATLAS["DESTS"].items():
        cells = ""
        for lid, _label in _ATLAS["LEVELS"]:
            r = d["by"][lid]
            cells += (f'<td data-level="{lid}">{_chip(_COME_CHIP, r["come"])}<br>'
                      f'<span class="chip chip-work {_WORK_CHIP[r["work"]][1]}">{_WORK_CHIP[r["work"]][0]}</span></td>')
        rows += (f'<tr><th scope="row"><a href="{_ATLAS["GUIDES"][dest_id]}">{d["name"]}</a><br>'
                 f'<a class="small" href="/?dest={dest_id}#checker">Check →</a></th>{cells}</tr>')
    return (f'<div class="matrix-wrap"><table class="data matrix" id="fr-matrix">'
            f'<thead><tr><th scope="col">Destination</th>{head}</tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


def _level_summary(level, label):
    come_yes = _names_where(level, "come", "yes")
    come_lim = _names_where(level, "come", "limited")
    come_no = _names_where(level, "come", "no")
    work_yes = _names_where(level, "work", "yes")
    return (f'<h3>{label}</h3><p>Family can come in <strong>{len(come_yes)} of 15</strong> destinations '
            f'({", ".join(come_yes)})'
            + (f'; possible with conditions in {", ".join(come_lim)}' if come_lim else '')
            + (f'; closed on this route in {", ".join(come_no)}' if come_no else '')
            + f'. A spouse can work in {", ".join(work_yes)}.</p>')


_MATRIX_FAQ = [
    ("Which countries allow a spouse on a student visa in 2026?",
     "Of the 15 destinations checked here, a bachelor's student's family can come in Germany, the United States (F-2), Japan, Sweden, Spain, Finland and Norway, and with conditions in France, the Netherlands and New Zealand. At research master's / PhD level family can come in 13 of 15 — France and the Netherlands are the conditional cases. The UK, Canada, Australia, Ireland and Denmark restrict family by course type since their 2024–2026 rule changes."),
    ("Can a taught master's student bring a spouse anywhere?",
     "Yes. On a taught master's under 16 months, family can come in Germany, the United States, New Zealand, Japan, Sweden, Spain, Finland and Norway. A taught master's of 16 months or more adds Canada, where the spouse can also get an open work permit. The UK and Australia do not allow it on a taught course outside exemptions."),
    ("Which country is best for studying abroad with a spouse who needs to work?",
     "There is no single best country — it depends on your course. Germany, Finland, Sweden and Norway allow a student spouse to work at every degree level in this comparison; New Zealand allows it from master's (level 9) level. The USA, Spain and the Netherlands let family come but do not allow the spouse to work, so those routes need a one-income budget."),
]

PAGES["countries-that-allow-spouse-on-student-visa/index.html"] = page(
    "Countries That Allow Spouse on Student Visa — Compared",
    "All 15 destinations compared: where your spouse and children can come on a student visa, by bachelor, taught master's and PhD — and where a spouse can work.",
    "/countries-that-allow-spouse-on-student-visa/", f"""
<section class="hero"><h1>Countries that allow a spouse <span>on a student visa</span></h1>
<p class="lede">The whole map on one page: 15 destinations × 4 study levels, checked {CHECKED} against official immigration sources. Green means family can come, amber means possible with conditions, red means closed on that route — the second chip is whether your spouse may work.</p></section>
<section>
<p class="eyebrow">The comparison</p>
<h2>Can your family come? All 15 destinations, side by side</h2>
<div class="filter-row" role="group" aria-label="Highlight a study level">
<button type="button" data-matrix-level="all" aria-pressed="true">All levels</button>
<button type="button" data-matrix-level="bachelor" aria-pressed="false">Bachelor’s</button>
<button type="button" data-matrix-level="taught-short" aria-pressed="false">Taught master’s &lt;16 mo</button>
<button type="button" data-matrix-level="taught-long" aria-pressed="false">Taught master’s 16+ mo</button>
<button type="button" data-matrix-level="phd" aria-pressed="false">Research / PhD</button>
</div>
<div class="legend-row"><span><span class="chip chip-yes">Can come</span> family route open</span><span><span class="chip chip-limited">With conditions</span> route exists, tests apply</span><span><span class="chip chip-no">Cannot come</span> closed on this route</span></div>
{_matrix_table()}
<p class="small">Exceptions can flip a red cell for a defined class — government-sponsored students in the UK, listed professional degrees in Canada, Green List qualifications in New Zealand, Pacific/ASEAN and sponsored exemptions in Australia. The <a href="/#checker">family checker</a> shows the exception line for your exact combination, with the official source.</p>
<h2>The short answer, level by level</h2>
{''.join(_level_summary(lid, label) for lid, label in _ATLAS["LEVELS"])}
<h2>Before you choose</h2>
<p>Coming is only half the decision. <a href="/can-my-spouse-work-on-a-student-visa/">Can my spouse work?</a> breaks down the income question, the <a href="/extra-funds-table/">dependant funds calculator</a> works out the extra money to show, and <a href="/children-and-schooling/">children and schooling</a> covers the school question. <a href="/can-bachelor-students-bring-spouse/">Can bachelor students bring a spouse?</a> maps the fewest-options level, and <a href="/best-countries-phd-students-with-family/">best countries for PhD students with family</a> maps the widest-choice level. Rules checked {CHECKED}; information, not legal advice — confirm with the immigration authority or a licensed adviser before you apply.</p>
<h2>Questions families ask</h2>
{''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in _MATRIX_FAQ)}
</section>
<script src="/assets/js/tool.js"></script>""", _faq_ld(_MATRIX_FAQ))

_WORK_FAQ = [
    ("Can my spouse work while I study abroad?",
     "It depends on the country and your course. Germany, Finland, Sweden and Norway (family immigration permit) allow a student spouse to work at every degree level in this comparison. New Zealand allows open work rights for partners of master's (level 9) and PhD students and Green List qualifications. Japan allows up to 28 hours a week with permission. The USA (F-2), Spain (student family stay), the Netherlands (partner of a student) and France (visitor route) do not allow the spouse to work."),
    ("Which countries give a student spouse an open work permit?",
     "Canada gives a spousal open work permit where the student is in a master's of 16 months or more, a doctorate, or a listed professional programme. New Zealand's Partner of a Student Work Visa is an open work visa from level 9. In Germany, Finland, Sweden and Norway the family permit itself carries the right to work."),
    ("Can an F-2 spouse work in the USA?",
     "No. An F-2 spouse may not work in the United States in any job on that status — the ban is absolute. F-2 children may attend school full-time. Families choosing the USA plan on one income for the whole course."),
]


def _work_groups(level, label):
    groups = [("Spouse can work", "yes"), ("Work rights limited", "limited"),
              ("Spouse cannot work on this route", "no"),
              ("Family cannot come on this route", "na")]
    out = f"<h3>{label}</h3>"
    for title, val in groups:
        names = _names_where(level, "work", val)
        if names:
            out += f'<p>{_chip(_WORK_CHIP, val)} <strong>{title}:</strong> {", ".join(names)}.</p>'
    return out


PAGES["can-my-spouse-work-on-a-student-visa/index.html"] = page(
    "Can My Spouse Work on a Student Visa? — By Country",
    "Where a student spouse can legally work in 2026: open work permits, limited hours, and the countries where family can come but a spouse cannot earn — checked.",
    "/can-my-spouse-work-on-a-student-visa/", f"""
<section class="hero"><h1>Can my spouse work <span>on a student visa?</span></h1>
<p class="lede">The income question decides more family moves than admissions do. Here is the checked answer for 15 destinations at every study level — including the trap countries where your family can come but your spouse cannot earn.</p></section>
<section>
<p class="eyebrow">Work rights, level by level</p>
<h2>Where a student spouse can work — and where they cannot</h2>
{''.join(_work_groups(lid, label) for lid, label in _ATLAS["LEVELS"])}
<h2>The traps: together, on one income</h2>
<ul>
<li><strong>United States (F-2):</strong> family can accompany any student, at any level — and an F-2 spouse may never work. <a href="/usa-f2-rules/">USA F-2 rules →</a></li>
<li><strong>Spain:</strong> the student family stay lets family accompany you and does not authorise work. <a href="/spain-student-family-stay/">Spain →</a></li>
<li><strong>Netherlands:</strong> a partner can join if the IND income norm is met; the IND states a student’s partner is not allowed to work. <a href="/netherlands-student-partner/">Netherlands →</a></li>
<li><strong>France:</strong> no dependant visa attaches to a student visa; a spouse usually comes as a visitor, without work rights. <a href="/france-student-family/">France →</a></li>
<li><strong>Japan:</strong> work is allowed but capped — up to 28 hours a week with the activity permission. <a href="/japan-dependant-status/">Japan →</a></li>
</ul>
<h2>Where the spouse’s income is part of the plan</h2>
<p>Germany, Finland, Sweden and Norway allow a student spouse to work at every degree level in this comparison. New Zealand opens partner work rights at master’s (level 9) and above, Canada from a 16-month master’s, and the UK, Australia and Denmark only where family can come at all — research and PhD routes. See the <a href="/countries-that-allow-spouse-on-student-visa/">all-countries comparison</a> for the full matrix, then run your exact combination in the <a href="/#checker">family checker</a> and price it with the <a href="/extra-funds-table/">dependant funds calculator</a>.</p>
<p class="small">Checked {CHECKED} against official immigration sources. Information, not legal advice — family cases turn on individual facts, and immigration offices decide.</p>
<h2>Questions families ask</h2>
{''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in _WORK_FAQ)}
</section>""", _faq_ld(_WORK_FAQ))


# ------------------------------------------------------------ 18 Dec 2026
# Fleet-push slot 36: mined Q7 (bachelor's honest map, NEW PAGE NEEDED) +
# Q6 PhD page and homepage Answer-in-10 were hand-injected orphans a rebuild
# would wipe/drop from the sitemap — both now generated from _ATLAS data.
def _level_rows(level):
    rows = ""
    for dest_id, d in _ATLAS["DESTS"].items():
        r = d["by"][level]
        watch = f'<br><span class="small"><strong>Exception to check:</strong> {r["watch"]}</span>' if r.get("watch") else ""
        rows += (f'<tr data-come="{r["come"]}" data-work="{r["work"]}" data-name="{d["name"]}">'
                 f'<th scope="row"><a href="{_ATLAS["GUIDES"][dest_id]}">{d["name"]}</a><br>'
                 f'<a class="small" href="/?dest={dest_id}#checker">Check →</a></th>'
                 f'<td>{_chip(_COME_CHIP, r["come"])}</td><td>{_chip(_WORK_CHIP, r["work"])}</td>'
                 f'<td>{r["note"]}{watch}</td></tr>')
    return rows

def _level_table(level, tid):
    return (f'<div class="matrix-wrap"><table class="data" id="{tid}">'
            '<thead><tr><th scope="col">Destination</th><th scope="col">Family can come?</th>'
            '<th scope="col">Spouse can work?</th><th scope="col">The checked rule</th></tr></thead>'
            f'<tbody>{_level_rows(level)}</tbody></table></div>')

_BACH_FAQ = [
    ("Can a bachelor's student bring a spouse on a student visa?",
     "Yes, in some countries. Of the 15 destinations checked here, family can come at bachelor's level in Germany, the United States (F-2), Japan, Sweden, Spain, Finland and Norway, and with conditions in France, the Netherlands and New Zealand. The UK, Canada, Australia, Ireland and Denmark do not allow it on this route outside defined exceptions such as government sponsorship or a listed professional degree."),
    ("Can an undergraduate bring dependants to the UK, Canada or Australia?",
     "Generally no. Since 1 January 2024 UK dependants are limited to research-based postgraduates and government-sponsored students. Since 21 January 2025 Canada's spousal open work permit covers master's (16+ months), doctoral and listed professional programmes, not ordinary bachelor's degrees. Since 2 October 2026 Australia restricts family inclusion to listed exemptions."),
    ("Where can a bachelor's student's spouse also work?",
     "Germany, Sweden, Finland and Norway allow a student spouse to work at bachelor's level in this comparison; Japan allows up to 28 hours a week with permission. In the United States (F-2), Spain, France, the Netherlands and New Zealand (visitor route) family may come or visit but the spouse cannot work on that status."),
    ("What changes for student families in Finland in 2027?",
     "Migri: for family applications submitted on or after 5 April 2027, the student must generally have lived in Finland on a residence permit for at least one year before a family member can be granted a permit. Applications submitted before 5 April 2027 are not caught by the wait."),
]

PAGES["can-bachelor-students-bring-spouse/index.html"] = page(
    "Can Bachelor Students Bring a Spouse? — 15 Countries",
    "Where a bachelor's student's spouse can come and work across 15 destinations — the open doors, the closed ones, and the exceptions that flip them.",
    "/can-bachelor-students-bring-spouse/", f"""
<section class="hero"><h1>Can bachelor students <span>bring a spouse?</span></h1>
<p class="lede">Undergraduates have the fewest options of any study level — but not zero. Of 15 destinations checked {CHECKED} against official immigration sources, family can come in <strong>7</strong>, with conditions in <strong>3</strong>, and the route is closed in <strong>5</strong>. Pick what your family needs and the map narrows honestly.</p></section>
<section>
<p class="eyebrow">Answer in 10 seconds</p>
<h2>Answer in 10 seconds</h2>
<p><strong>Yes, in 7 of 15:</strong> Germany, the United States, Japan, Sweden, Spain, Finland and Norway let a bachelor’s student’s family come. <strong>With conditions in 3:</strong> France (visitor route), the Netherlands (income norm, no spouse work) and New Zealand (visitor, unless Green List). <strong>Closed in 5:</strong> the UK, Canada, Australia, Ireland and Denmark, outside defined exceptions. A spouse can also <strong>work</strong> in Germany, Sweden, Finland and Norway, and up to 28 hours a week in Japan.</p>
<p class="small">Free · No sign-up · Runs on your device · Information, not legal advice — confirm with the immigration authority before you apply.</p>
<h2>Pick what matters most</h2>
<div class="filter-row" role="group" aria-label="Filter destinations by what your family needs">
<button type="button" data-bach-filter="all" aria-pressed="true">All 15 destinations</button>
<button type="button" data-bach-filter="work" aria-pressed="false">Spouse must be able to work</button>
<button type="button" data-bach-filter="together" aria-pressed="false">Together, even on one income</button>
<button type="button" data-bach-filter="closed" aria-pressed="false">Show the closed doors</button>
</div>
<p id="bach-count" aria-live="polite">Showing all 15 destinations.</p>
{_level_table("bachelor", "bach-table")}
<p><button type="button" class="btn btn-small" id="bach-copy">Copy this shortlist</button> <span id="bach-copied" class="small" aria-live="polite"></span></p>
<h2>The exceptions that flip a red cell</h2>
<ul class="notes">
<li><strong>United Kingdom:</strong> a government-sponsored student starting a course that lasts longer than 6 months can bring dependants at any level.</li>
<li><strong>Canada:</strong> a listed professional degree (such as medicine, law, pharmacy, engineering, nursing or education) qualifies for the spousal open work permit even at bachelor’s level.</li>
<li><strong>New Zealand:</strong> a Green List bachelor’s qualification lets your partner apply for the Partner of a Student Work Visa with open work rights.</li>
<li><strong>Australia:</strong> listed exemptions include certain sponsored/scholarship students and eligible Pacific Island and ASEAN nationals — check the full list before concluding.</li>
</ul>
<h2>Two timing traps</h2>
<div class="warn-box"><p><strong>Finland, 5 April 2027:</strong> Migri says family applications submitted on or after that date will generally require the student to have lived in Finland on a residence permit for at least one year first. Apply before the date and the wait does not catch you. <a href="/finland-family-permit/">Finland page →</a></p></div>
<p><strong>Denmark is already closed</strong> for new bachelor’s students who applied on or after 1 October 2026 — older guides still listing Denmark as open are stale. The same goes for any guide promising UK, Canada or Australia dependants on an ordinary bachelor’s degree.</p>
<h2>Honest limits</h2>
<p>This map covers the 15 destinations in the checker, at the general-rule level, checked {CHECKED} (Finland’s 2027 change checked 18 December 2026 against Migri). Sponsorships and individual facts create exceptions in both directions — each row links the country guide and the checker verdict with its official source. Price the move with the <a href="/extra-funds-table/">dependant funds calculator</a>, compare every level on the <a href="/countries-that-allow-spouse-on-student-visa/">all-countries matrix</a>, or see the widest-choice level on the <a href="/best-countries-phd-students-with-family/">PhD + family page</a>.</p>
<h2>Questions families ask</h2>
{''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in _BACH_FAQ)}
</section>
<script>
(function(){{
  var rows=[].slice.call(document.querySelectorAll('#bach-table tbody tr'));
  var count=document.getElementById('bach-count');
  var labels={{all:'Showing all 15 destinations.',work:'Spouse can work (full rights) at bachelor\\u2019s level:',together:'Family can come or visit, even if the spouse cannot work:',closed:'Closed on this route at bachelor\\u2019s level (exceptions below):'}};
  function show(mode){{
    var n=0;
    rows.forEach(function(r){{
      var ok = mode==='all' || (mode==='work' && r.dataset.work==='yes') ||
               (mode==='together' && r.dataset.come!=='no') || (mode==='closed' && r.dataset.come==='no');
      r.style.display = ok ? '' : 'none'; if(ok) n++;
    }});
    count.textContent = labels[mode] + (mode==='all' ? '' : ' ' + n + ' of 15 destinations.');
  }}
  document.querySelectorAll('[data-bach-filter]').forEach(function(b){{
    b.addEventListener('click',function(){{
      document.querySelectorAll('[data-bach-filter]').forEach(function(x){{x.setAttribute('aria-pressed','false');}});
      b.setAttribute('aria-pressed','true'); show(b.dataset.bachFilter);
    }});
  }});
  document.getElementById('bach-copy').addEventListener('click',function(){{
    var lines=['Bachelor\\u2019s student family shortlist — Family Rights Atlas (checked {CHECKED}; information, not legal advice)'];
    rows.forEach(function(r){{
      if(r.style.display!=='none') lines.push('- '+r.dataset.name+': '+r.cells[1].textContent.trim()+' / '+r.cells[2].textContent.trim());
    }});
    var text=lines.join('\\n'), done=document.getElementById('bach-copied');
    function ok(){{done.textContent='Copied — exactly the destinations shown above.';}}
    if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(text).then(ok,function(){{done.textContent=text;}});}}
    else{{var t=document.createElement('textarea');t.value=text;document.body.appendChild(t);t.select();try{{document.execCommand('copy');ok();}}catch(e){{done.textContent=text;}}t.remove();}}
  }});
}})();
</script>""", _faq_ld(_BACH_FAQ))

_PHD_FAQ = [
    ("Which countries are best for PhD students with family?",
     "There is no single best country, but research students get the widest choice: of 15 destinations checked here, family can come at research master's / PhD level in 13, with France and the Netherlands the conditional cases. Where a spouse must also work, Germany, Finland, Sweden, Norway, Canada, New Zealand, the UK and Denmark all allow it at this level in this comparison."),
    ("Can a PhD student bring dependants to the UK?",
     "Yes. Since 1 January 2024 UK student dependants are limited to research-based postgraduate students (including PhD) and government-sponsored students — a PhD is exactly the route that stayed open."),
    ("Where can a PhD student's family come but the spouse cannot work?",
     "The United States (F-2 spouse may never work) and Spain (student family stay carries no work right) are the one-income traps at every level, PhD included. France and the Netherlands are conditional cases at research level — check the country guide for your exact permit type."),
]

PAGES["best-countries-phd-students-with-family/index.html"] = page(
    "Best Countries for PhD Students With Family — Compared",
    "PhD students get the widest family choice: 13 of 15 destinations let family come. Spouse work rights and the one-income traps, checked per country.",
    "/best-countries-phd-students-with-family/", f"""
<section class="hero"><h1>Best countries for PhD students <span>with family</span></h1>
<p class="lede">Doctoral students get the widest choice of any study level — several countries that closed the door to taught-master’s families kept it open for researchers. Of 15 destinations checked {CHECKED}, family can come in <strong>13</strong>; France and the Netherlands are the conditional cases.</p></section>
<section>
<p class="eyebrow">Answer in 10 seconds</p>
<h2>Answer in 10 seconds</h2>
<p><strong>Widest choice:</strong> family can come at research level in 13 of 15 destinations, and a spouse can work in most of them — including the UK, Canada, Australia and Denmark, whose doors are shut or narrow at lower levels. <strong>One-income traps:</strong> the United States (F-2, spouse may never work) and Spain (no work right on the family stay). <strong>Timing trap:</strong> Finland’s one-year family wait starts for applications on or after 5 April 2027.</p>
<p class="small">Free · No sign-up · Runs on your device · Information, not legal advice — confirm with the immigration authority before you apply.</p>
<h2>The honest comparison, all 15 destinations</h2>
{_level_table("phd", "phd-table")}
<h2>How to choose</h2>
<ul class="notes">
<li><strong>Spouse must work:</strong> start from the green work chips, then price the household with the <a href="/extra-funds-table/">dependant funds calculator</a> — funds rules differ more than work rules.</li>
<li><strong>Children and schooling:</strong> the <a href="/children-and-schooling/">children and schooling page</a> covers where children can attend school and what it costs.</li>
<li><strong>Not a PhD yet?</strong> Compare your real level honestly: <a href="/can-bachelor-students-bring-spouse/">bachelor’s map</a> (fewest options) or the <a href="/taught-masters-with-family/">taught master’s routes</a>.</li>
</ul>
<h2>Honest limits</h2>
<p>“Best” here means family rights only — it says nothing about funding, supervisors, language or job markets, which usually decide a doctorate. Rules checked {CHECKED} against official immigration sources (Finland’s 2027 change checked 18 December 2026 against Migri); each row links the country guide and the checker verdict with its official source.</p>
<h2>Questions families ask</h2>
{''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in _PHD_FAQ)}
</section>""", _faq_ld(_PHD_FAQ))

PAGES["about/index.html"] = page(
    "About Family Rights Atlas — Sources and Method",
    "Family Rights Atlas tracks one question across 15 destinations: what happens to your family when you study abroad? Official sources, dated on every page.",
    "/about/", f"""
<section class="hero"><h1>About the <span>Atlas</span></h1></section>
<section>
<p>Family Rights Atlas exists because the most consequential line in a student-visa application is the one most guides skip: the dependants box. Between 2024 and 2026 the UK, Canada and Australia each rewrote their family rules, and the old advice — “of course your spouse can come and work” — quietly became wrong.</p>
<h2>Sources</h2>
<p>Every verdict comes from the destination’s official immigration authority: GOV.UK and the UK Immigration Rules, IRCC, the Australian Department of Home Affairs, the German Federal Foreign Office and BAMF, the US Department of State, Ireland’s Immigration Service Delivery, the Dutch IND, Immigration New Zealand, Japan’s Immigration Services Agency, the Swedish Migration Agency, Spain’s official state bulletin and Ministry of Inclusion, Finland’s Migri, Norway’s UDI and Denmark’s SIRI (newtodenmark.dk). Rules checked {CHECKED} and re-checked on a rolling basis; the change log records every major shift we verify.</p>
<h2>Honest limits</h2>
<p>The checker answers the general rule for a course type. Sponsorships, scholarships, exchange agreements and individual circumstances create exceptions in both directions — which is why verdicts now carry an “exception to check” line wherever a defined class flips the answer. Where a rule is genuinely unsettled, the page says so and tells you to check the current official text. Where we get a rule wrong, the change log records the correction — it holds five: Spain’s family work rights and the Netherlands’ partner work ban (corrected 5 December 2026), and Australia’s partner work rights, Ireland’s student funds figure and a UK worked total (corrected 8 December 2026), each after re-verification against the official sources. Every verdict and guide page now links the official source it was checked against.</p>
<p>{DISCLAIMER}</p>
</section>""")

PAGES["privacy/index.html"] = page(
    "Privacy — Family Rights Atlas",
    "The checker runs in your browser. No account, no family details uploaded — we neither need nor want them.",
    "/privacy/", """
<section class="hero"><h1>Privacy</h1></section>
<section>
<p>The checker runs entirely in your browser: the destination and course you pick never leave your device. We do not ask for names, passport details or family information, and there is no account to create. We do not collect, sell or share personal information. We use Google Analytics (GA4) to count visits in aggregate — Google may set cookies for that measurement; no checker selections are sent to it. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
</section>""")

PAGES["404.html"] = head("Page not found — Family Rights Atlas", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero"><h1>404 — <span>wrong route</span></h1>
<p class="lede">That page does not exist. The checker does:</p>
<p><a class="btn" href="/">Open the family checker</a></p></section>""" + foot()


GUIDE_SOURCES = {
    "/uk-dependants-2024/": ("GOV.UK — Student visa: your partner and children", "https://www.gov.uk/student-visa/family-members"),
    "/canada-sowp-2025/": ("IRCC — Help your spouse or common-law partner work in Canada", "https://www.canada.ca/en/immigration-refugees-citizenship/services/study-canada/work/help-your-spouse-common-law-partner-work-canada.html"),
    "/australia-october-2026/": ("Department of Home Affairs — Student visa (subclass 500)", "https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/student-500"),
    "/germany-family-reunification/": ("Make it in Germany — family reunification", "https://www.make-it-in-germany.com/en/visa-residence/family-reunification"),
    "/usa-f2-rules/": ("US Department of State — Student visa", "https://travel.state.gov/content/travel/en/us-visas/study/student-visa.html"),
    "/ireland-student-dependants/": ("Immigration Service Delivery — coming to study in Ireland", "https://www.irishimmigration.ie/coming-to-study-in-ireland/"),
    "/france-student-family/": ("France-Visas — the official French visa portal", "https://france-visas.gouv.fr/en/"),
    "/netherlands-student-partner/": ("IND — residence permit for partner", "https://ind.nl/en/residence-permits/family-and-partner/residence-permit-for-partner"),
    "/new-zealand-student-family/": ("Immigration New Zealand — Partner of a Student Work Visa", "https://www.immigration.govt.nz/visas/partner-of-a-student-work-visa/"),
    "/japan-dependant-status/": ("Immigration Services Agency of Japan — Dependent status", "https://www.moj.go.jp/isa/applications/status/dependent.html"),
    "/sweden-student-family/": ("Swedish Migration Agency — studying in Sweden", "https://www.migrationsverket.se/en/you-want-to-apply/study.html"),
    "/spain-student-family-stay/": ("BOE — Real Decreto 1155/2024 (Reglamento de Extranjería)", "https://www.boe.es/buscar/act.php?id=BOE-A-2024-24099"),
    "/finland-family-permit/": ("Migri — income requirement for family members", "https://migri.fi/en/income-requirement"),
    "/norway-family-immigration/": ("UDI — want to apply: family immigration", "https://www.udi.no/en/want-to-apply/family-immigration/"),
    "/denmark-october-2026/": ("SIRI / New to Denmark — accompanying family members", "https://nyidanmark.dk/en-GB/You-want-to-apply/Family/Accompanying-family-members"),
    "/extra-funds-table/": None, "/countries-that-allow-spouse-on-student-visa/": None,
    "/can-my-spouse-work-on-a-student-visa/": None, "/children-and-schooling/": None,
    "/taught-masters-with-family/": None, "/change-log-2024-2026/": None,
    "/can-bachelor-students-bring-spouse/": None,
    "/best-countries-phd-students-with-family/": None,
}




# --- Ads/design fix 16 Dec 2026 (batch7b) postprocessor ---
# Sequential-loader placements kept on rebuild: leader below hero,
# Native near tool/result (one/page), 300x250 mid/end, cache-busts.
# Idempotent; existing Adsterra keys only (keys live in ads.js).
from html.parser import HTMLParser as _HTMLParser
LEADER = '<div class="ad-slot leader-slot" data-slot="page-top"></div>'
NATIVE = '<div class="ad-slot native-slot" data-slot="native"></div>'
BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>'
SKIP_H2 = ("all our websites", "related sites", "answer in 10 seconds", "related pages")
HOME_ANCHORS = ["Browse it all instead", "Before you choose a country", "Changed recently",
                "Stickman video maker — FAQ"]
VOID = {"meta","link","img","br","hr","input","source","area","base","col","embed","track","wbr"}

class HeroFinder(_HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.html = html
        self.line_starts = [0]
        for m in re.finditer("\n", html): self.line_starts.append(m.end())
        self.stack = []          # (tag, is_hero)
        self.hero_end = None
        self.hero_seen = False
    def off(self):
        line, col = self.getpos()
        return self.line_starts[line-1] + col
    def handle_starttag(self, tag, attrs):
        if tag in VOID: return
        cls = dict(attrs).get("class", "") or ""
        toks = cls.split()
        is_hero = (not self.hero_seen) and any(t in toks for t in
                    ("hero", "hero-home", "hero-band", "page-hero", "showcase"))
        if is_hero: self.hero_seen = True
        self.stack.append((tag, is_hero))
    def handle_startendtag(self, tag, attrs): pass
    def handle_endtag(self, tag):
        # pop to matching tag
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                popped = self.stack[i:]
                del self.stack[i:]
                if any(h for _, h in popped) and self.hero_end is None:
                    end = self.html.find(">", self.off())
                    self.hero_end = end + 1 if end >= 0 else self.off()
                break

def hero_end(html):
    p = HeroFinder(html)
    try: p.feed(html)
    except Exception: pass
    if p.hero_end: return p.hero_end
    m = re.search(r"</h1>", html)
    if not m: return None
    end = m.end()
    m2 = re.match(r"\s*<p[^>]*>.*?</p>", html[end:], re.S)
    if m2: end += m2.end()
    return end

def insert_before_h2(html, h2_start):
    """Insert NATIVE before enclosing <section if it starts shortly before the h2."""
    sec = html.rfind("<section", 0, h2_start)
    if sec >= 0 and h2_start - sec < 500 and "</section>" not in html[sec:h2_start] \
       and "<h2" not in html[sec:h2_start]:
        return html[:sec] + NATIVE + "\n" + html[sec:]
    return html[:h2_start] + NATIVE + "\n" + html[h2_start:]

def fix_ads_html(html):
    # cache-bust
    html = re.sub(r'(style\.css|maker\.css|showcase\.css)(\?v=[^"\']*)?', r'\1?v=rounded18', html)
    html = re.sub(r'ads\.js(\?v=[^"\']*)?', 'ads.js?v=adsfix16b7', html)
    title = re.search(r"<title>([^<]*)</title>", html)
    is404 = bool(title and ("404" in title.group(1) or "not found" in title.group(1).lower()))
    he = hero_end(html)
    # --- leader: move below hero / add if missing (404: drop it, page is tiny)
    m = re.search(r'<div class="ad-slot leader-slot" data-slot="page-top"></div>', html)
    if is404 and m:
        html = html[:m.start()] + html[m.end():]
        m = None
    if he:
        if m and m.start() < he:
            html = html[:m.start()] + html[m.end():]
            he = hero_end(html)
            html = html[:he] + "\n" + LEADER + "\n" + html[he:]
        elif not m and not is404:
            html = html[:he] + "\n" + LEADER + "\n" + html[he:]
    # --- native: one per page, near tool/result
    if 'data-slot="native"' not in html and not is404:
        placed = False
        if "<!-- EXPORT -->" in html:  # SoundMint home: before export card, after studio/result
            html = html.replace("<!-- EXPORT -->", NATIVE + "\n  <!-- EXPORT -->", 1)
            placed = True
        if not placed and 'id="fr-result"' in html:
            i = html.find('id="fr-result"')
            j = html.find("</section>", i)
            if j >= 0:
                html = html[:j+len("</section>")] + "\n" + NATIVE + "\n" + html[j+len("</section>"):]
                placed = True
        if not placed:
            for anchor in HOME_ANCHORS:
                i = html.find(anchor)
                if i >= 0:
                    h2 = html.rfind("<h2", 0, i)
                    if h2 >= 0:
                        html = insert_before_h2(html, h2); placed = True; break
        if not placed:
            he = hero_end(html) or 0
            cands = []
            for m2 in re.finditer(r"<h2[^>]*>(.*?)</h2>", html, re.S):
                txt = re.sub(r"<[^>]+>", "", m2.group(1)).strip().lower()
                if m2.start() > he and not any(s in txt for s in SKIP_H2):
                    cands.append(m2.start())
            # candidate points: 2nd h2 onward, then 1st h2, then before
            # in-content/results, then before page-bottom. Pick the first
            # with real content between it and every other slot.
            points = [(p, True) for p in cands[1:]] + [(cands[0], True)] if cands else []
            for slot in ("in-content", "results", "page-bottom"):
                i = html.find('data-slot="%s"' % slot)
                if i >= 0:
                    points.append((html.rfind("<div", 0, i), False))
            slot_pos = [m3.start() for m3 in re.finditer(r'data-slot=', html)]
            def dist(pos, sp):
                lo, hi = min(pos, sp), max(pos, sp)
                return len(re.sub(r"<[^>]+>", "", html[lo:hi]).strip())
            def separated(pos):
                # ignore the slot this point sits directly in front of
                return all(dist(pos, sp) >= 240 for sp in slot_pos
                           if not (0 <= sp - pos < 80))
            for pos, is_h2 in points:
                if separated(pos):
                    html = insert_before_h2(html, pos) if is_h2 else \
                        html[:pos] + NATIVE + "\n" + html[pos:]
                    placed = True
                    break
            if not placed and points:  # short page: maximise distance to other slots
                def min_dist(pos):
                    ds = [dist(pos, sp) for sp in slot_pos if not (0 <= sp - pos < 80)]
                    return min(ds) if ds else 9999
                pos, is_h2 = max(points, key=lambda pt: min_dist(pt[0]))
                html = insert_before_h2(html, pos) if is_h2 else \
                    html[:pos] + NATIVE + "\n" + html[pos:]
    # --- page-bottom + loader script for pages that had no ads at all
    if 'data-slot="page-bottom"' not in html and not is404:
        i = html.find("</main>")
        if i < 0: i = html.find("<footer")
        if i >= 0: html = html[:i] + BOTTOM + "\n" + html[i:]
    if "ads.js" not in html and not is404 and 'data-slot=' in html:
        html = html.replace("</body>", '<script src="/assets/js/ads.js?v=adsfix16b7" defer></script>\n</body>', 1)
    return html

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
            # Checked line (8 Dec 2026): date + official source + disclaimer
            # at the top of the first content section of every guide page.
            _path = "/" + rel.replace("index.html", "")
            if _path in GUIDE_SOURCES:
                _gs = GUIDE_SOURCES[_path]
                _line = checked_line(*_gs) if _gs else checked_line()
                _sec = html.find('<section>', _at if _hero != -1 else 0)
                if _sec != -1:
                    _at2 = _sec + len('<section>')
                    html = html[:_at2] + "\n" + _line + html[_at2:]
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fix_ads_html(html))
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    _changed = {"/extra-funds-table/": "2026-12-11",
                "/countries-that-allow-spouse-on-student-visa/": "2026-12-18",
                "/can-my-spouse-work-on-a-student-visa/": "2026-12-11",
                "/": "2026-12-18", "/finland-family-permit/": "2026-12-18",
                "/change-log-2024-2026/": "2026-12-18",
                "/can-bachelor-students-bring-spouse/": "2026-12-18",
                "/best-countries-phd-students-with-family/": "2026-12-18",
                "/uk-dependants-2024/": "2026-12-20", "/canada-sowp-2025/": "2026-12-20",
                "/australia-october-2026/": "2026-12-20", "/denmark-october-2026/": "2026-12-20",
                "/finland-family-permit/": "2026-12-20", "/france-student-family/": "2026-12-20",
                "/change-log-2024-2026/": "2026-12-20", "/": "2026-12-20"}
    sm += [f"<url><loc>{u}</loc><lastmod>{_changed.get(u[len(BASE):], CHECKED_ISO)}</lastmod></url>" for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"Family Rights Atlas built: {len(PAGES)} pages (incl. 404)")


if __name__ == "__main__":
    build()
