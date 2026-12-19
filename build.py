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
    "asset_version": "bw1",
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


def head(title, meta, path, jsonld=None):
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
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#000000">
<title>{esc(title)}</title>
<meta name="description" content="{esc(meta)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(CONFIG['brand'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{domain}/assets/og.svg">
<meta name="twitter:card" content="summary">
<link rel="icon" href="{u('/assets/favicon.svg')}?v={CONFIG['asset_version']}" type="image/svg+xml">
<link rel="stylesheet" href="{u('/assets/style.css')}?v={CONFIG['asset_version']}">
{ads}{ga}
{ld}
</head>
<body>"""


def header():
    return f"""<header class="site-header"><div class="wrap">
<a class="logo" href="{u('/')}">{LOGO_SVG}<span>Tool<span class="karo">Karo</span></span></a>
<p class="tagline">Free tools that just work — no sign-up, nothing uploaded.</p>
<nav class="site-nav" aria-label="Main">
<a href="{u('/')}">All tools</a><a href="{u('/about/')}">About</a><a href="{u('/contact/')}">Contact</a>
</nav></div></header>{RULE_SVG}"""


def footer(pages):
    student = [p for p in pages if p["category"] == "Student & exam tools"][:5]
    others = [p for p in pages if p["category"] != "Student & exam tools"][:5]
    def links(items):
        return "\n".join(f'<li><a href="{u('/' + p["slug"] + '/')}">{esc(p["h1"])}</a></li>' for p in items)
    return f"""<footer class="site-footer"><div class="wrap">
<div class="footer-grid">
<div><h2>{esc(CONFIG['brand'])}</h2>
<p>Free calculators and generators for students, shops and everyday jobs in India and beyond.
Every tool runs in your browser — your numbers, names and UPI ID never leave your phone.</p></div>
<div><h2>Student tools</h2><ul>{links(student)}</ul></div>
<div><h2>More tools</h2><ul>{links(others)}
<li><a href="{u('/about/')}">About</a></li><li><a href="{u('/privacy/')}">Privacy</a></li>
<li><a href="{u('/terms/')}">Terms</a></li><li><a href="{u('/contact/')}">Contact</a></li></ul></div>
</div>
<p class="footer-note">© 2026 {esc(CONFIG['brand'])}. Formulas are checked against official sources where
available and dated on each page, but always confirm eligibility, land records and payment details
with the official notification, deed or your bank. BGMI, Free Fire, WhatsApp and UPI app names belong
to their owners; this site is not affiliated with them.</p>
</div></footer>
<script src="{u('/assets/qr.js')}?v={CONFIG['asset_version']}" defer></script>
<script src="{u('/assets/tools.js')}?v={CONFIG['asset_version']}" defer></script>
</body></html>"""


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
         "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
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
{p['tool_html']}
{AD_SLOT}
<div class="content">
{sections}
<section class="faq"><h2>Frequently asked questions</h2>{faq}</section>
</div>
<section class="related"><h2>Related tools</h2>
<div class="tool-grid">{related}</div></section>
<p class="updated">Last updated: {CONFIG['updated_human']} · Formula checked against the sources named on this page.</p>
</main>
{footer(pages)}"""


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
                f'<a class="tool-card {cls}" data-cat="{cls}" data-search="{esc(search_text)}" href="{u('/' + p["slug"] + '/')}">'
                f'<h3>{esc(p["h1"])}</h3><p>{esc(BLURBS[p["slug"]])}</p></a>')
        sections.append(f"""<section class="cat-section" id="{cls}"><h2>{esc(name)}</h2>
<p class="cat-sub">{esc(sub)}</p><div class="tool-grid">{''.join(cards)}</div></section>""")
    title = "ToolKaro — Free Online Tools for Students, Shops & Everyday Jobs"
    meta = ("Free calculators and generators that run in your browser: CGPA to percentage, "
            "exam marks, attendance, land converters, UPI and WhatsApp QR, stylish game names.")
    jsonld = [{"@context": "https://schema.org", "@type": "WebSite",
               "name": CONFIG["brand"], "url": CONFIG["domain"] + "/"}]
    return f"""{head(title, meta, "/", jsonld)}
{header()}
<main class="wrap">
<div class="hero">
<h1>Small tools, sorted in seconds.</h1>
<p>CGPA stuck in a form? Attendance buffer before bunking? A UPI QR for the shop counter?
Pick a tool — it runs entirely on your phone, with no sign-up and nothing uploaded.</p>
<div class="search-box">{SEARCH_SVG}
<input type="search" data-tool-search placeholder="Search tools — try CGPA, bunk, UPI, marla…"
 aria-label="Search tools"></div>
<div class="chips">{''.join(chips)}</div>
<p class="no-results" style="display:none">No tool matches that search yet. Try a shorter word.</p>
</div>
{''.join(sections)}
{AD_SLOT}
<section class="content"><h2>Why these tools exist</h2>
<p>Most calculator sites bury a one-line formula under pop-ups and sign-up walls. ToolKaro does the
opposite: the tool is first, the formula and a worked example sit right below it, and every page
names its source and update date. If a university changes its conversion rule or an exam changes its
age limit, the page says so instead of quietly going stale.</p>
<p>Start with the student tools if you are filling a form, the land converters if you are reading a
plot listing, or the shop tools if you take UPI and WhatsApp orders.</p></section>
</main>
{footer(pages)}"""


def static_page(slug, title, meta, h1, body_html, pages):
    return f"""{head(title, meta, f'/{slug}/')}
{header()}
<main class="wrap">
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="{u('/')}">Home</a> › {esc(h1)}</nav>
<h1>{esc(h1)}</h1>
<div class="content">{body_html}</div>
<p class="updated">Last updated: {CONFIG['updated_human']}</p>
</main>
{footer(pages)}"""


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
                       "Page not found", body, pages)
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
