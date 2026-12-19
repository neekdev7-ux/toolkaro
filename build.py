#!/usr/bin/env python3
"""ToolKaro static site generator. Run: python3 build.py
Outputs plain HTML in this folder (index.html, <slug>/index.html, ...).
Swap brand/domain/contact in CONFIG below, re-run, deploy the folder as-is."""
import html
import importlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

CONFIG = {
    "brand": "ToolKaro",
    # GitHub Pages URL; swap to a custom domain here if bought later, then re-run build.py.
    "domain": "https://neekdev7-ux.github.io/toolkaro",
    # Path prefix for GitHub Pages project site; set to "" when moving to a custom domain root.
    "base_path": "/toolkaro",
    # TODO(Neil): replace with a real mailbox you control.
    "contact_email": "contact@example.com",
    "updated": "2026-12-20",
    "updated_human": "20 December 2026",
    # TODO(Neil): paste AdSense publisher id / GA4 id here after approval, e.g. "ca-pub-XXXX".
    "adsense_id": "",
    "ga4_id": "",
    # Cache-bust query for CSS/JS/favicon; bump on every design change.
    "asset_version": "saas1",
    "facebook_url": "https://facebook.com/61593654343927",
    # Google Search Console HTML-tag verification token (Neil's property, added 2026-12-20).
    "gsc_verification": "OGFYv67lOMqq_28FdyAUey5IpFpQnQCVHwxlWlci7xY",
}

CATEGORIES = [
    ("Student & exam tools", "cat-student",
     "CGPA converters, marks percentage, attendance and exam-age calculators for Indian students."),
    ("Land unit converters", "cat-land",
     "Cent, marla, kanal and guntha to square feet — the units plots are actually sold in."),
    ("Shop & payment tools", "cat-shop",
     "UPI payment links, WhatsApp chat links and QR codes for shops and freelancers."),
    ("Gaming name generators", "cat-gaming",
     "Stylish BGMI and Free Fire names that fit the in-game character limit."),
    ("Everyday converters", "cat-everyday",
     "Amount in words, cups to grams and date duration — small jobs, done instantly."),
]
CAT_CLASS = {name: cls for name, cls, _ in CATEGORIES}

BLURBS = {
    "age-calculator-for-government-exam": "Exact age on the cut-off date, with min/max limit check and born-between dates.",
    "gpa-to-percentage-india": "CBSE, Anna, VTU, JNTUH, AKTU and custom formulas — plus percentage back to CGPA.",
    "cgpa-to-percentage-calculator-vtu": "Both VTU scheme formulas: CGPA x 10 and (CGPA - 0.75) x 10, with table.",
    "cgpa-to-percentage-calculator-anna-university": "Anna University CGPA x 10 conversion with ready table.",
    "percentage-calculator-for-exam-marks": "Subject-wise marks to percentage, plus marks needed for your target.",
    "best-of-5-percentage-calculator-cbse": "CBSE Class 10 best-of-five by the official rule or school convention.",
    "internal-marks-calculator": "Weighted internals and the external marks you need to reach your target.",
    "how-many-classes-can-i-bunk-calculator": "Your attendance buffer at 75% or 85%, per subject, before you skip.",
    "bgmi-stylish-name-generator": "Stylish BGMI names counted against the 14-character limit. Tap to copy.",
    "stylish-name-generator-free-fire": "Free Fire stylish names that fit 12 characters, frames included.",
    "upi-payment-link-generator": "Payment link with fixed amount plus a printable QR for your counter.",
    "qr-code-generator-for-whatsapp-link": "wa.me chat link with prefilled message, plus QR code download.",
    "cent-to-square-feet-converter-kerala": "Cent, are and acre conversions, plus plot length x width to cents.",
    "marla-to-square-feet-converter": "Revenue marla (272.25) and society marla (225), kanal and gaj included.",
    "guntha-to-square-feet-converter-maharashtra": "Guntha conversions and a 7/12 record area parser.",
    "number-to-words-converter-rupees": "Rupees and paise in words, Indian lakh/crore system, cheque-ready.",
    "cooking-measurement-converter-cups-to-grams": "Cups to grams by ingredient — atta, maida, rice, sugar and more.",
    "date-duration-calculator": "Years, months, days, weeks and business days between two dates.",
}

ORDER = list(BLURBS.keys())


def load_pages():
    pages = []
    for mod_name in ("content.student_a", "content.student_b",
                     "content.shop_gaming", "content.land_global"):
        mod = importlib.import_module(mod_name)
        pages.extend(mod.PAGES)
    by_slug = {p["slug"]: p for p in pages}
    missing = [s for s in ORDER if s not in by_slug]
    if missing:
        raise SystemExit(f"Missing pages: {missing}")
    return [by_slug[s] for s in ORDER]


def esc(s):
    return html.escape(str(s), quote=True)


def u(path):
    """Prefix an internal root-absolute path with CONFIG base_path (e.g. /toolkaro)."""
    return CONFIG["base_path"].rstrip("/") + path


LOGO_SVG = """<svg class="mark" width="40" height="40" viewBox="0 0 40 40" aria-hidden="true">
<rect x="2" y="2" width="36" height="36" rx="9" fill="#ffffff"/>
<path d="M11 12h18M20 12v16" stroke="#000000" stroke-width="4.5" stroke-linecap="round"/>
<circle cx="29.5" cy="28.5" r="3" fill="#000000"/></svg>"""

RULE_SVG = '<div class="header-rule" aria-hidden="true"></div>'

SEARCH_SVG = """<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">
<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.8-3.8"/></svg>"""

SHIELD_SVG = """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">
<path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>"""


FB_SVG = """<svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
<path d="M13.5 21v-7h2.4l.4-3h-2.8V9.1c0-.9.3-1.5 1.6-1.5h1.3V4.9c-.3 0-1.1-.1-2.1-.1-2.1 0-3.6 1.3-3.6 3.7V11H8.3v3h2.4v7z"/></svg>"""

SHARE_SVG = """<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true">
<circle cx="6" cy="12" r="2.5"/><circle cx="17.5" cy="5.5" r="2.5"/><circle cx="17.5" cy="18.5" r="2.5"/>
<path d="M8.2 10.8l7-4M8.2 13.2l7 4"/></svg>"""


def org_schema():
    return {"@context": "https://schema.org", "@type": "Organization",
            "name": CONFIG["brand"], "url": CONFIG["domain"] + "/",
            "logo": CONFIG["domain"] + "/assets/og.svg",
            "sameAs": [CONFIG["facebook_url"]]}


def share_row(p):
    """Result share bar; assets/tools.js fills links from the live result."""
    return f"""<section class="share-bar" data-share data-share-title="{esc(p['h1'])}" aria-label="Share this result">
<div class="share-text"><strong>{SHARE_SVG} Share your result</strong>
<span data-share-status>Calculate first, then send the answer to WhatsApp, Facebook or anywhere.</span></div>
<div class="share-btns">
<button type="button" class="share-btn primary" data-share-native hidden>Share…</button>
<a class="share-btn" data-share-net="whatsapp" href="#" target="_blank" rel="noopener">WhatsApp</a>
<a class="share-btn" data-share-net="facebook" href="#" target="_blank" rel="noopener">Facebook</a>
<a class="share-btn" data-share-net="x" href="#" target="_blank" rel="noopener">X</a>
<a class="share-btn" data-share-net="telegram" href="#" target="_blank" rel="noopener">Telegram</a>
<button type="button" class="share-btn" data-share-copy>Copy result</button>
</div></section>"""



def head(title, meta, path, jsonld=None, noindex=False):
    domain = CONFIG["domain"]
    url = domain + path
    ld = ""
    if jsonld:
        ld = "\n".join(
            f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'
            for obj in jsonld)
    ads = ""
    if CONFIG["adsense_id"]:
        ads = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
               f'?client={CONFIG["adsense_id"]}" crossorigin="anonymous"></script>')
    ga = ""
    if CONFIG["ga4_id"]:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={CONFIG["ga4_id"]}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}'
              f'gtag("js",new Date());gtag("config","{CONFIG["ga4_id"]}");</script>')
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    canonical = "" if noindex else f'<link rel="canonical" href="{esc(url)}">'
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#000000">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<meta name="robots" content="{robots}">
{canonical}
<link rel="alternate" hreflang="en-IN" href="{esc(url)}">
<link rel="alternate" hreflang="x-default" href="{esc(url)}">
<meta name="google-site-verification" content="{CONFIG['gsc_verification']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{esc(CONFIG['brand'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{domain}/assets/og.svg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ToolKaro — free online tools that run in your browser">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(meta)}">
<meta name="twitter:image" content="{domain}/assets/og.svg">
<link rel="icon" href="{u('/assets/favicon.svg')}?v={CONFIG['asset_version']}" type="image/svg+xml">
<link rel="stylesheet" href="{u('/assets/style.css')}?v={CONFIG['asset_version']}">
{ads}{ga}
{ld}
</head>
<body>"""


def header():
    cats = "".join(f'<a href="{u("/#" + cls)}">{esc(name.split(" tools")[0].split(" converters")[0].split(" generators")[0])}</a>'
                   for name, cls, _ in CATEGORIES[:3])
    return f"""<header class="site-header"><div class="wrap">
<a class="logo" href="{u('/')}">{LOGO_SVG}<span>Tool<span class="karo">Karo</span></span></a>
<nav class="site-nav" aria-label="Main">
{cats}<a href="{u('/about/')}">About</a><a href="{u('/contact/')}">Contact</a>
<a class="nav-cta" href="{u('/#all-tools')}">Browse tools</a>
</nav></div></header>{RULE_SVG}"""


def footer(pages, scripts="tools"):
    popular_slugs = ["how-many-classes-can-i-bunk-calculator", "gpa-to-percentage-india",
                     "age-calculator-for-government-exam", "upi-payment-link-generator",
                     "bgmi-stylish-name-generator"]
    by_slug = {p["slug"]: p for p in pages}
    popular = "\n".join(f'<li><a href="{u("/" + slug + "/")}">{esc(by_slug[slug]["h1"])}</a></li>'
                         for slug in popular_slugs if slug in by_slug)
    cats = "\n".join(f'<li><a href="{u("/#" + cls)}">{esc(name)}</a></li>' for name, cls, _ in CATEGORIES)
    script_tags = ""
    if scripts in ("tools", "qr"):
        if scripts == "qr":
            script_tags += f'<script src="{u("/assets/qr.js")}?v={CONFIG["asset_version"]}" defer></script>\n'
        script_tags += f'<script src="{u("/assets/tools.js")}?v={CONFIG["asset_version"]}" defer></script>\n'
    return f"""<section class="cta-band"><div class="wrap">
<h2>Your next form, plot or counter — sorted in seconds.</h2>
<p>18 free tools. No sign-up, no app install, nothing uploaded.</p>
<a class="btn inverse" href="{u('/#all-tools')}">Browse all tools</a>
</div></section>
<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
<div><p class="footer-brand">{esc(CONFIG['brand'])}</p>
<p>Free calculators and generators for students, shops and everyday jobs in India and beyond.
Every tool runs in your browser — your numbers, names and UPI ID never leave your phone.</p>
<a class="fb-link" href="{CONFIG['facebook_url']}" target="_blank" rel="noopener">{FB_SVG} Follow on Facebook</a></div>
<div><p class="footer-h">Categories</p><ul>{cats}</ul></div>
<div><p class="footer-h">Popular tools</p><ul>{popular}</ul></div>
<div><p class="footer-h">Company</p><ul>
<li><a href="{u('/about/')}">About</a></li><li><a href="{u('/privacy/')}">Privacy</a></li>
<li><a href="{u('/terms/')}">Terms</a></li><li><a href="{u('/contact/')}">Contact</a></li></ul></div>
</div>
<div class="footer-bottom"><span>© 2026 {esc(CONFIG['brand'])}. Made in India.</span>
<span>Formulas checked against official sources where available — always confirm eligibility,
land records and payment details with the official notification, deed or your bank.</span></div>
<p class="footer-note">BGMI, Free Fire, WhatsApp and UPI app names belong to their owners;
this site is not affiliated with them.</p>
</div></footer>
{script_tags}</body></html>"""


AD_SLOT = """<!-- AdSense slot: paste ad unit code here after approval. Reserved to avoid layout shift. -->
<div class="ad-slot" aria-hidden="true"></div>"""


def wrap_tables(html_str):
    return re.sub(r"(<table.*?</table>)", r'<div class="table-scroll">\1</div>',
                  html_str, flags=re.S)


def tool_page(p, pages):
    by_slug = {x["slug"]: x for x in pages}
    path = f'/{p["slug"]}/'
    url = CONFIG["domain"] + path
    jsonld = [
        {"@context": "https://schema.org", "@type": "WebApplication",
         "name": p["h1"], "url": url, "applicationCategory": "UtilitiesApplication",
         "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
         "isAccessibleForFree": True, "inLanguage": "en-IN", "description": p["meta"],
         "publisher": org_schema(),
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
         "dateModified": CONFIG["updated"]},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home", "item": CONFIG["domain"] + "/"},
             {"@type": "ListItem", "position": 2, "name": p["category"], "item": CONFIG["domain"] + "/#" + CAT_CLASS[p["category"]]},
             {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]},
    ]
    sections = "\n".join(
        f"<section><h2>{esc(h2)}</h2>{wrap_tables(body)}</section>" for h2, body in p["sections"])
    faq = "\n".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
    related = "\n".join(
        f'<a class="tool-card {CAT_CLASS[by_slug[s]["category"]]}" href="{u('/' + s + '/')}">'
        f'<h3>{esc(by_slug[s]["h1"])}</h3><p>{esc(BLURBS[s])}</p></a>'
        for s in p["related"] if s in by_slug)
    return f"""{head(p['title'], p['meta'], path, jsonld)}
{header()}
<main class="wrap">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{u('/')}">Home</a> ›
<a href="{u('/#' + CAT_CLASS[p['category']])}">{esc(p['category'])}</a> › {esc(p['h1'])}</nav>
<h1>{esc(p['h1'])}</h1>
<p class="intro">{p['intro']}</p>
<p class="trust">{SHIELD_SVG} Runs in your browser — nothing you type is uploaded or stored.</p>
<div class="app-shell">
{p['tool_html']}
{share_row(p)}
</div>
{AD_SLOT}
<div class="content">
{sections}
<section class="faq"><h2>Frequently asked questions</h2>{faq}</section>
</div>
<section class="related"><h2>Related tools</h2>
<div class="tool-grid">{related}</div></section>
<p class="updated">Last updated: {CONFIG['updated_human']} · Formula checked against the sources named on this page.</p>
</main>
{footer(pages, scripts="qr" if p["slug"] in ("upi-payment-link-generator", "qr-code-generator-for-whatsapp-link") else "tools")}"""


def home_page(pages):
    chips = ['<button type="button" class="chip active" data-filter-cat="all">All tools</button>']
    for name, cls, _ in CATEGORIES:
        chips.append(f'<button type="button" class="chip" data-filter-cat="{cls}">{esc(name)}</button>')
    sections = []
    for name, cls, sub in CATEGORIES:
        cards = []
        for p in pages:
            if p["category"] != name:
                continue
            search_text = (p["h1"] + " " + p["keyword"] + " " + BLURBS[p["slug"]]).lower()
            cards.append(
                f'<a class="tool-card {cls}" data-cat="{cls}" data-search="{esc(search_text)}" href="{u("/" + p["slug"] + "/")}">'
                f'<h3>{esc(p["h1"])}</h3><p>{esc(BLURBS[p["slug"]])}</p>'
                f'<span class="card-cta">Open tool →</span></a>')
        sections.append(f"""<section class="cat-section" id="{cls}"><h2>{esc(name)}</h2>
<p class="cat-sub">{esc(sub)}</p><div class="tool-grid">{''.join(cards)}</div></section>""")
    title = "ToolKaro — Free Online Tools for Students & Shops"
    meta = ("Free calculators and generators that run in your browser: CGPA to percentage, "
            "exam marks, attendance, land converters, UPI/WhatsApp QR and game names.")
    home_faq = [
        ("Is ToolKaro really free?",
         "Yes. Every tool is free, with no sign-up, no app install and no account. The site may show ads to cover costs."),
        ("Does ToolKaro store my marks, UPI ID or phone number?",
         "No. Every calculation runs in your browser on your device. Nothing you type is uploaded to or stored by this site."),
        ("Which tools do students use most?",
         "CGPA to percentage converters, the CBSE best-of-five calculator, the internal marks calculator and the attendance or bunk calculator."),
        ("Can I share my result?",
         "Yes. Every tool has a share bar under the result for WhatsApp, Facebook, X, Telegram, your phone's share sheet, or copy-paste."),
    ]
    jsonld = [
        {"@context": "https://schema.org", "@type": "WebSite",
         "name": CONFIG["brand"], "url": CONFIG["domain"] + "/",
         "inLanguage": "en-IN", "publisher": org_schema()},
        org_schema(),
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in home_faq]},
    ]
    faq_html = "\n".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in home_faq)
    return f"""{head(title, meta, "/", jsonld)}
{header()}
<main class="wrap">
<section class="hero">
<div class="hero-copy">
<p class="eyebrow">Free · No sign-up · Runs in your browser</p>
<h1>Small tools, sorted in seconds.</h1>
<p>CGPA stuck in a form? Attendance buffer before bunking? A UPI QR for the shop counter?
Pick a tool — it runs entirely on your phone, with the formula shown right below it.</p>
<div class="hero-ctas">
<a class="btn inverse" href="#all-tools">Browse 18 free tools</a>
<a class="btn outline-inverse" href="#cat-student">Student tools</a>
</div>
<ul class="trust-row">
<li>No account</li><li>Nothing uploaded</li><li>Formulas shown</li><li>Works on any phone</li>
</ul>
</div>
<div class="preview" aria-label="Example tool preview">
<div class="preview-bar"><span></span><span></span><span></span><em>toolkaro · bunk calculator</em></div>
<div class="preview-body">
<p class="preview-q">Classes attended <strong>45 of 55</strong> · target 75%</p>
<div class="result-main"><span class="result-label">Your attendance</span>
<span class="result-value">81.8%</span>
<span class="result-sub">You can miss 5 more classes and stay at 75%.</span></div>
<a class="btn small" href="{u('/how-many-classes-can-i-bunk-calculator/')}">Try the bunk calculator</a>
</div></div>
</section>
<div class="toolbar" id="all-tools">
<div class="search-box">{SEARCH_SVG}
<input type="search" data-tool-search placeholder="Search tools — try CGPA, bunk, UPI, marla…"
 aria-label="Search tools"></div>
<div class="chips">{''.join(chips)}</div>
<p class="no-results" style="display:none">No tool matches that search yet. Try a shorter word.</p>
</div>
{''.join(sections)}
{AD_SLOT}
<section class="features"><h2>Built like a product, priced like a favour</h2>
<div class="feature-grid">
<div class="feature"><h3>Tool first, always</h3><p>The calculator sits above the explanation.
No pop-up, no sign-up wall, no ten-paragraph intro before the answer.</p></div>
<div class="feature"><h3>Private by design</h3><p>Marks, dates of birth, UPI IDs and phone numbers
are processed on your device. They never reach a server.</p></div>
<div class="feature"><h3>Formulas with sources</h3><p>Every page shows its formula, a worked example,
the official source where one exists, and the date it was checked.</p></div>
<div class="feature"><h3>Share the answer</h3><p>Send any result straight to WhatsApp, Facebook,
X or Telegram — the share bar sits under every result.</p></div>
</div></section>
<section class="how"><h2>How it works</h2>
<ol class="steps">
<li><strong>Pick a tool.</strong> Search or browse the categories above.</li>
<li><strong>Type your numbers.</strong> The result updates instantly, on your device.</li>
<li><strong>Share or copy.</strong> Send the answer to a friend, a class group or your shop chat.</li>
</ol></section>
<section class="free-plan"><h2>Free, without the catch</h2>
<div class="table-scroll"><table>
<thead><tr><th></th><th>ToolKaro</th><th>Typical calculator sites</th></tr></thead>
<tbody>
<tr><td>Price</td><td>Free, every tool</td><td>Free tier, then paywalls</td></tr>
<tr><td>Sign-up</td><td>Never</td><td>Often required</td></tr>
<tr><td>Your data</td><td>Stays on your device</td><td>Sent to their server</td></tr>
<tr><td>Formula shown</td><td>Yes, with source + date</td><td>Rarely</td></tr>
</tbody></table></div></section>
<section class="content faq"><h2>Frequently asked questions</h2>{faq_html}</section>
<section class="content"><h2>Why these tools exist</h2>
<p>Most calculator sites bury a one-line formula under pop-ups and sign-up walls. ToolKaro does the
opposite: the tool is first, the formula and a worked example sit right below it, and every page
names its source and update date. If a university changes its conversion rule or an exam changes its
age limit, the page says so instead of quietly going stale.</p>
<p>Start with the student tools if you are filling a form, the land converters if you are reading a
plot listing, or the shop tools if you take UPI and WhatsApp orders.</p></section>
</main>
{footer(pages)}"""


def static_page(slug, title, meta, h1, body_html, pages, noindex=False):
    jsonld = [{"@context": "https://schema.org", "@type": "BreadcrumbList",
               "itemListElement": [
                   {"@type": "ListItem", "position": 1, "name": "Home", "item": CONFIG["domain"] + "/"},
                   {"@type": "ListItem", "position": 2, "name": h1,
                    "item": CONFIG["domain"] + f"/{slug}/"}]}]
    return f"""{head(title, meta, f'/{slug}/', jsonld, noindex=noindex)}
{header()}
<main class="wrap">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{u('/')}">Home</a> › {esc(h1)}</nav>
<h1>{esc(h1)}</h1>
<div class="content">{body_html}</div>
<p class="updated">Last updated: {CONFIG['updated_human']}</p>
</main>
{footer(pages, scripts="none")}"""


def static_pages(pages):
    email = CONFIG["contact_email"]
    about = f"""<section><p>{CONFIG['brand']} is a small collection of free tools built for the
jobs Indian students, shopkeepers and families actually search for: converting CGPA for a form,
checking an attendance buffer, reading a plot size in cent or marla, printing a UPI QR for the
counter, or picking a game name that fits.</p>
<p>Three rules guide every page. First, the tool comes before the explanation. Second, the formula
is shown with its source and the date it was checked — if a rule comes from a university regulation
or a board circular, the page names it. Third, everything runs in your browser: the numbers, names
and UPI IDs you type are never sent to a server.</p>
<p>Found a wrong formula or a tool you wish existed? Write to
<a href="mailto:{email}">{email}</a> and it will be checked against the official source.</p></section>"""
    privacy = f"""<section><h2>What this site collects</h2>
<p>The tools on this site run entirely in your browser. Values you type — marks, dates of birth,
UPI IDs, phone numbers, names — are processed on your device and are not transmitted to or stored
by this site.</p>
<h2>Cookies and advertising</h2>
<p>This site may display advertising served by Google AdSense. Google and its partners may use
cookies to serve ads based on your visits to this and other websites. You can opt out of
personalised advertising in your Google Ads Settings. If analytics is enabled, it collects
aggregate, anonymised usage statistics such as pages visited and device type.</p>
<h2>Third-party links</h2>
<p>Payment and chat links you generate open in your own UPI or WhatsApp app. Those apps handle your
data under their own privacy policies.</p>
<h2>Contact</h2>
<p>Questions about this policy: <a href="mailto:{email}">{email}</a>.</p></section>"""
    terms = """<section><h2>Using the tools</h2>
<p>These tools are free for personal and business use. Results are calculations based on the
formulas and sources named on each page; they are guidance, not official documents.</p>
<h2>Accuracy</h2>
<p>University conversion rules, exam age limits, board rules and land-unit conventions change and
vary by institution and district. Always confirm with the official notification, your marksheet,
the sale deed or the relevant authority before acting on a result. This site is not liable for
decisions taken solely on a calculator result.</p>
<h2>Payments and names</h2>
<p>UPI and WhatsApp links are generated on your device; this site never receives or moves money.
You never need to enter a UPI PIN to receive money. Game-name generators are fan tools — BGMI,
Free Fire and WhatsApp belong to their respective owners, who set their own name rules.</p></section>"""
    contact = f"""<section><p>Spotted a wrong formula, a broken tool, or want a new calculator?
Email <a href="mailto:{email}">{email}</a> with the page name and, for formula corrections, a link
to the official source — corrections backed by a regulation or circular get fixed first.</p>
<p>Please do not send your UPI PIN, OTP, passwords or identity documents. Nobody from this site
will ever ask for them.</p></section>"""
    return {
        "about": static_page("about", "About ToolKaro — Free Tools, Honest Formulas",
                             "Why ToolKaro exists: free browser tools with shown formulas, named sources and update dates. No sign-up, nothing uploaded.",
                             "About ToolKaro", about, pages),
        "privacy": static_page("privacy", "Privacy Policy | ToolKaro",
                               "ToolKaro tools run in your browser and collect nothing you type. Cookie and AdSense information inside.",
                               "Privacy policy", privacy, pages),
        "terms": static_page("terms", "Terms of Use | ToolKaro",
                             "Terms for using ToolKaro calculators: guidance not official documents, confirm with official sources.",
                             "Terms of use", terms, pages),
        "contact": static_page("contact", "Contact | ToolKaro",
                               "Report a wrong formula or request a tool. Corrections with official sources are fixed first.",
                               "Contact", contact, pages),
    }


def not_found(pages):
    body = f"""<section><p>That page does not exist — it may have moved, or the link had a typo.
Head back to the <a href="{u('/')}">full tool list</a> or try one of these:</p></section>"""
    page = static_page("404", "Page Not Found | ToolKaro",
                       "This page does not exist. Browse all free ToolKaro calculators and generators.",
                       "Page not found", body, pages, noindex=True)
    return page


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">
<rect x="2" y="2" width="36" height="36" rx="9" fill="#000000"/>
<path d="M11 12h18M20 12v16" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>
<circle cx="29.5" cy="28.5" r="3" fill="#ffffff"/></svg>"""

OG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#000000"/>
<rect x="90" y="130" width="150" height="150" rx="32" fill="#ffffff"/>
<path d="M128 176h74M165 176v66" stroke="#000000" stroke-width="17" stroke-linecap="round"/>
<circle cx="205" cy="246" r="13" fill="#000000"/>
<text x="90" y="420" font-family="Arial, sans-serif" font-size="96" font-weight="800" fill="#ffffff">ToolKaro</text>
<rect x="92" y="448" width="180" height="8" fill="#ffffff"/>
<text x="92" y="522" font-family="Arial, sans-serif" font-size="40" fill="#d4d4d4">Free tools that just work — no sign-up, nothing uploaded.</text>
</svg>"""


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path


def main():
    pages = load_pages()
    written = []
    written.append(write("index.html", home_page(pages)))
    for p in pages:
        written.append(write(os.path.join(p["slug"], "index.html"), tool_page(p, pages)))
    for slug, content in static_pages(pages).items():
        written.append(write(os.path.join(slug, "index.html"), content))
    written.append(write("404.html", not_found(pages)))
    write(os.path.join("assets", "favicon.svg"), FAVICON)
    write(os.path.join("assets", "og.svg"), OG)

    domain = CONFIG["domain"]
    urls = ["/"] + [f'/{p["slug"]}/' for p in pages] + ["/about/", "/privacy/", "/terms/", "/contact/"]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sitemap.append(f"<url><loc>{domain}{u}</loc><lastmod>{CONFIG['updated']}</lastmod></url>")
    sitemap.append("</urlset>")
    write("sitemap.xml", "\n".join(sitemap) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {domain}/sitemap.xml\n")
    llms = [f"# {CONFIG['brand']}", "",
            "Free browser-based calculators and generators for India + global users.",
            "Every tool runs client-side; formulas and sources are shown on each page.", "",
            "## Tools"]
    for p in pages:
        llms.append(f"- [{p['h1']}]({domain}/{p['slug']}/): {BLURBS[p['slug']]}")
    llms += ["", "## Pages", f"- [About]({domain}/about/)", f"- [Privacy]({domain}/privacy/)",
             f"- [Terms]({domain}/terms/)", f"- [Contact]({domain}/contact/)"]
    write("llms.txt", "\n".join(llms) + "\n")
    print(f"Built {len(written)} HTML pages + sitemap/robots/llms")
    for w in written:
        print(" ", w)


if __name__ == "__main__":
    main()
