#!/usr/bin/env python3
"""ToolKaro static site generator. Run: python3 build.py
Outputs plain HTML in this folder (index.html, <slug>/index.html, ...).
Readable CSS/JS sources live in src/; the build minifies them into assets/.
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
    # Neil's real contact mailbox (set 2026-12-20).
    "contact_email": "borahkalyan909@gmail.com",
    "updated": "2026-12-20",
    "updated_human": "20 December 2026",
    # TODO(Neil): paste AdSense publisher id / GA4 id here after approval, e.g. "ca-pub-XXXX".
    "adsense_id": "",
    "ga4_id": "",
    # Cache-bust query for CSS/JS/favicon; bump on every design change.
    "asset_version": "aeo2",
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

# Direct answers (AEO): one self-contained 40-80 word answer per tool page,
# written only from facts/formulas already on that page. Rendered visibly near
# the top, reused in llms.txt / llms-full.txt, and marked Speakable.
ANSWERS = {
    "age-calculator-for-government-exam": "Government exams count your age on a fixed cut-off date named in the notification, not on the exam day. Enter your date of birth and that cut-off date to get your exact age in years, months and days, check it against the post's minimum and maximum limits, and see the born-between dates that qualify.",
    "gpa-to-percentage-india": "India has no single CGPA to percentage formula. CBSE multiplies CGPA by 9.5, Anna University and AKTU multiply by 10, and VTU and JNTUH use scheme variants such as (CGPA - 0.75) x 10. Use the formula issued by the board or university that awarded your CGPA, and this converter applies each one correctly.",
    "cgpa-to-percentage-calculator-vtu": "VTU percentage depends on your scheme: the 2021 and 2022 schemes use percentage = CGPA x 10, while the 2015, 2017 and 2018 schemes use percentage = (CGPA - 0.75) x 10. Pick your scheme in the calculator, enter your CGPA, and it converts with the right formula and shows a ready table.",
    "cgpa-to-percentage-calculator-anna-university": "Anna University percentage = CGPA x 10, as stated in clause 15.5.3 of Regulations 2021. Nothing is subtracted before multiplying, so a CGPA of 8.36 is 83.6 percent and 6.75 is 67.5 percent. Enter your CGPA for the instant conversion, or use the ready table on this page.",
    "percentage-calculator-for-exam-marks": "Exam percentage = total marks obtained divided by total maximum marks, multiplied by 100. For example, 413 out of 500 is 82.6 percent. Enter subject-wise marks to get your weighted percentage, and add a target percentage to see exactly how many more marks that target needs.",
    "best-of-5-percentage-calculator-cbse": "CBSE does not print one overall Class 10 percentage. Its 10 January 2025 skill-education circular says best five including two languages plus the best three remaining subjects, including a skill subject, can be considered. This calculator counts that official mode, plus English plus best 4, plain best 5, and all subjects.",
    "internal-marks-calculator": "Each internal component contributes marks scored divided by its maximum, multiplied by its weight: 18 out of 20 in a 10 percent component gives 9 marks toward 100. Add every component with its weight to see your internal contribution and the external exam marks needed to reach your target total.",
    "how-many-classes-can-i-bunk-calculator": "Classes you can miss at 75 percent attendance = floor(attended / 0.75 - total classes). Attending 45 of 55 classes gives floor(60 - 55) = 5 classes, leaving exactly 75 percent. Enter attended and total classes to see your buffer at 75 or 85 percent, or how many you must attend to recover.",
    "bgmi-stylish-name-generator": "BGMI names are widely reported to allow 14 characters, including symbols, spaces and any clan tag, though Krafton has not published an official limit. Type your name here to get stylish small-caps, bold and symbol-frame ideas counted against that 14-character limit, then tap to copy and confirm on the rename screen.",
    "stylish-name-generator-free-fire": "Free Fire nicknames are widely reported to allow 3 to 12 characters, including symbols, spaces and frame characters. Enter your name to generate stylish small-caps and framed ideas that fit 12 characters with the fit filter on, tap to copy your favourite, and confirm the count on the in-game rename screen.",
    "upi-payment-link-generator": "A UPI payment link opens the customer's own UPI app with your UPI ID, name, amount and note prefilled; the payer can usually still edit the amount, so always confirm receipt in your account. Enter your details to create a free link and printable QR for WhatsApp, Instagram or your shop counter.",
    "qr-code-generator-for-whatsapp-link": "A WhatsApp wa.me link or QR code opens a chat with your number directly, so customers message you without saving your number first. Enter your number and an optional prefilled message to get a free tappable link and downloadable QR for your shop counter, Instagram bio, packaging or visiting card.",
    "cent-to-square-feet-converter-kerala": "One cent = 435.6 square feet, because a cent is one hundredth of an acre of 43,560 square feet; it is also about 40.47 square metres. Multiply cents by 435.6 for square feet, or enter a plot's length and width here to convert between cent, are, acre and square feet.",
    "marla-to-square-feet-converter": "One revenue marla in Punjab and Haryana = 272.25 square feet, equal to 30.25 square yards or gaj, while some colonies use a 225 square feet marla. Check which value your sale deed follows, then convert marla, kanal, gaj, square metres and acre instantly with the table on this page.",
    "guntha-to-square-feet-converter-maharashtra": "One guntha = 1,089 square feet, a 33 by 33 feet square, equal to 121 square yards, about 101.17 square metres, and one fortieth of an acre. Convert guntha to square feet, are, hectare and acre here, with a helper for reading the hectare.are area on a 7/12 extract.",
    "number-to-words-converter-rupees": "One lakh = 1,00,000 and one crore = 1,00,00,000 in the Indian system, which groups the first comma after three digits and then every two digits. Enter any amount to get rupees and paise in words in Indian lakh-crore or international style, in cheque-ready Rupees Only format.",
    "cooking-measurement-converter-cups-to-grams": "There is no single cups to grams conversion, because a cup measures volume and grams measure weight: a cup of flour is about 120 grams, sugar about 200 grams and honey about 340 grams. Pick your ingredient first, then type in either box to convert cups to grams or grams to cups.",
    "date-duration-calculator": "The duration between two dates can be read as total days for deadlines, or as a calendar breakdown of years, months and remaining days for ages and tenures. Pick a start and end date to get both, plus weeks and business days, with leap years handled and an option to include the end date.",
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
            "email": CONFIG["contact_email"],
            "contactPoint": {"@type": "ContactPoint",
                             "email": CONFIG["contact_email"],
                             "contactType": "customer support"},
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
    # Noindex pages (404) get no canonical/hreflang: their URL does not exist,
    # so pointing alternates at it is wrong. og:url falls back to the homepage.
    hreflang = "" if noindex else (
        f'<link rel="alternate" hreflang="en-IN" href="{esc(url)}">\n'
        f'<link rel="alternate" hreflang="x-default" href="{esc(url)}">')
    og_url = domain + "/" if noindex else url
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
{hreflang}
<meta name="google-site-verification" content="{CONFIG['gsc_verification']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{esc(CONFIG['brand'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(meta)}">
<meta property="og:url" content="{esc(og_url)}">
<meta property="og:image" content="{domain}/assets/og.svg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:updated_time" content="{CONFIG['updated']}T00:00:00+05:30">
<meta property="article:modified_time" content="{CONFIG['updated']}T00:00:00+05:30">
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
<a class="fb-link" href="{CONFIG['facebook_url']}" target="_blank" rel="noopener">{FB_SVG} Follow on Facebook</a>
<p class="footer-email">Email: <a href="mailto:{CONFIG['contact_email']}">{CONFIG['contact_email']}</a></p></div>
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
         "publisher": org_schema(), "author": org_schema(),
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
         "dateModified": CONFIG["updated"]},
        {"@context": "https://schema.org", "@type": "WebPage",
         "name": p["h1"], "url": url, "inLanguage": "en-IN",
         "description": ANSWERS[p["slug"]], "dateModified": CONFIG["updated"],
         "author": org_schema(), "publisher": org_schema(),
         "speakable": {"@type": "SpeakableSpecification",
                       "cssSelector": [".direct-answer", ".faq details p"]}},
        {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "en-IN",
         "dateModified": CONFIG["updated"], "author": org_schema(),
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
        f"<details><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>" for q, a in p["faq"])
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
<section class="direct-answer" aria-label="Quick answer"><h2>Quick answer</h2><p>{esc(ANSWERS[p['slug']])}</p></section>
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
         "inLanguage": "en-IN", "dateModified": CONFIG["updated"],
         "author": org_schema(), "publisher": org_schema()},
        org_schema(),
        {"@context": "https://schema.org", "@type": "WebPage",
         "name": title, "url": CONFIG["domain"] + "/", "inLanguage": "en-IN",
         "description": meta, "dateModified": CONFIG["updated"],
         "author": org_schema(), "publisher": org_schema(),
         "speakable": {"@type": "SpeakableSpecification",
                       "cssSelector": [".direct-answer", ".faq details p"]}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "inLanguage": "en-IN", "dateModified": CONFIG["updated"],
         "author": org_schema(),
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in home_faq]},
    ]
    faq_html = "\n".join(
        f"<details><summary><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>" for q, a in home_faq)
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
<section class="direct-answer" aria-label="Quick answer"><h2>Quick answer</h2>
<p>ToolKaro is a free collection of 18 browser-based calculators and generators for students,
shops, plot buyers and gamers in India. Every tool is free, needs no sign-up or app install,
and runs entirely on your phone: marks, dates of birth, UPI IDs and phone numbers are never
uploaded or stored. Each page shows its formula, a worked example and its source.</p></section>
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
    # Breadcrumb schema points at the page URL, so skip it on the noindex 404.
    jsonld = [] if noindex else [{"@context": "https://schema.org", "@type": "BreadcrumbList",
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
counter, or picking a game name that fits. It is made in India, it is free to use, and every tool
works on an ordinary phone browser — no app to install and no account to create.</p></section>
<section><h2>Why {CONFIG['brand']} exists</h2>
<p>Most calculator sites bury a one-line formula under pop-ups, sign-up walls and ten paragraphs
of filler before you reach the answer. Students filling an admission or job form, or a shopkeeper
who needs a payment QR before the next customer, do not have time for that. {CONFIG['brand']} does
the opposite: the tool is the first thing on the page, the result appears as you type, and the
formula, a worked example and the source sit right below it so you can check the answer instead
of trusting it blindly.</p>
<p>The site may show advertising to cover its costs. That is the whole business model — there is
no paid tier hiding the real answer, and no tool asks for your phone number, email or payment
details.</p></section>
<section><h2>Who it is for</h2>
<ul>
<li><strong>Students</strong> converting CGPA and GPA to percentage for university and job forms,
working out CBSE best-of-five, internal marks, attendance buffers and age on an exam cut-off
date.</li>
<li><strong>Shops, freelancers and home sellers</strong> who take UPI payments or WhatsApp orders
and need a payment link, a chat link or a printable QR code with the amount already filled in.</li>
<li><strong>Families and plot buyers</strong> reading land listings in cent, marla, kanal or
guntha and converting them to square feet before comparing prices.</li>
<li><strong>Gamers</strong> who want a stylish BGMI or Free Fire name that actually fits the
in-game character limit, instead of finding out on the rename screen.</li>
<li><strong>Anyone</strong> who needs an amount in words for a cheque, cups converted to grams
for a recipe, or the exact duration between two dates.</li>
</ul></section>
<section><h2>How formulas are checked</h2>
<p>Where an official rule exists, the page follows it and names it: a university regulation or
circular for CGPA conversion, the board rule for best-of-five, the exam notification pattern for
age limits. Each tool page shows the formula it uses, a worked example you can verify by hand,
and the date the page was last checked.</p>
<p>Rules are not always single or settled, and the pages say so rather than pretending otherwise.
Some universities have changed their conversion formula between admission schemes, so those pages
show both versions and tell you to check your marksheet scheme. Land units vary by state and
sometimes by society, so the variants are shown side by side. Game name limits are not published
by the game makers, so those pages label the limit as reported and ask you to confirm on the
rename screen. Cooking conversions are chart values and are labelled approximate, because a cup
of atta does not weigh the same in every kitchen.</p></section>
<section><h2>Corrections and updates</h2>
<p>Exam age limits change with new notifications, universities revise regulations, and boards
update circulars. When a rule changes — or a reader spots a mistake — the page is corrected and
its &ldquo;last updated&rdquo; date changes with it. Corrections backed by an official source
(a regulation, circular or notification link) are fixed first, because they can be verified
immediately. If you find a wrong formula, the <a href="{u('/contact/')}">contact page</a> explains
exactly what to send so it can be checked quickly.</p></section>
<section><h2>Privacy by design</h2>
<p>Every calculation runs in your browser, on your device. The marks, dates of birth, UPI IDs,
phone numbers and names you type are never sent to a server and never stored by this site. The
share bar under each result only opens WhatsApp, Facebook, X or Telegram when you tap it, and it
shares only the result text you can see. The <a href="{u('/privacy/')}">privacy policy</a> covers
cookies and advertising in plain language.</p></section>
<section><h2>What {CONFIG['brand']} is not</h2>
<p>{CONFIG['brand']} is a calculator, not an authority. It is not affiliated with any university,
board, exam body, bank, or with BGMI, Free Fire, WhatsApp or any UPI app — those names belong to
their owners. A result here is guidance for filling a form or comparing a plot, not an official
document: always confirm eligibility with the official notification, conversion rules with your
institution, land area with the sale deed and records, and payment details with your bank before
acting on a result.</p>
<p>Questions, corrections or a tool you wish existed? Write to
<a class="email-link" href="mailto:{email}">{email}</a> — what to include is listed on the
<a href="{u('/contact/')}">contact page</a>.</p></section>"""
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
<p>Questions about this policy: <a class="email-link" href="mailto:{email}">{email}</a>.</p></section>"""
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
Email <a class="email-link" href="mailto:{email}">{email}</a>. The notes below explain what to
include for each kind of message, so your mail can be checked and acted on quickly.</p></section>
<section><h2>Report a wrong formula or result</h2>
<p>Formula corrections are the most valuable mail this site receives, and the ones backed by an
official source get fixed first. Please include:</p>
<ul>
<li>The page address (URL) of the tool.</li>
<li>The values you entered and the result the tool gave you.</li>
<li>The result you expected, and how you calculated it.</li>
<li>A link to the official source — university regulation, board circular or exam notification —
if the rule itself is in question.</li>
</ul>
<p>For example: &ldquo;CGPA page, entered 8.2, got 82%, expected 74.5% under the old scheme,
regulation link attached.&rdquo; With that, the page can be verified and corrected in one pass,
and its &ldquo;last updated&rdquo; date will change when the fix goes live.</p></section>
<section><h2>Request a new tool</h2>
<p>Tell us the job, not just the tool name: what you are trying to work out, who needs it
(students, shops, plot buyers), the values you would type in, and the answer you want back.
Requests that many people search for — another university conversion, another state land unit,
another board rule — are built first.</p></section>
<section><h2>A tool is broken or a page will not load</h2>
<p>Send the page address, your phone or computer model, the browser you used, and what happened
when you tapped or typed. A screenshot helps if you can attach one. Before writing, one quick
check: refresh the page once — tools are updated in place, and an old cached copy is the most
common cause of a button that suddenly stops responding.</p></section>
<section><h2>Privacy questions</h2>
<p>Every tool on this site runs in your browser; the values you type are not uploaded or stored,
so there is no account or saved data to delete. Cookies and advertising are explained in the
<a href="{u('/privacy/')}">privacy policy</a>. If anything there is unclear, ask by email and it
will be answered in plain language.</p></section>
<section><h2>What to expect back</h2>
<p>{CONFIG['brand']} is a small site, so mail is read in order and formula corrections with an
official source jump the queue. There is no support desk and no guaranteed reply time — but every
correction that checks out is fixed on the page itself, which is where it helps the next reader
too. For things this site cannot decide — a payment stuck in your UPI app, admission eligibility,
a marksheet dispute — your bank, university or the exam body is the right contact; no calculator
site can resolve those.</p>
<p>One safety rule: never send your UPI PIN, OTP, passwords or identity documents by email.
Nobody from this site will ever ask for them, and you never need a PIN to receive money.</p></section>"""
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


# ---------- asset minification (src/ -> assets/) ----------
# Small dependency-free minifiers. CSS: strip comments, collapse whitespace
# (string-aware; space before ':' kept so descendant pseudo-selectors like
# ".hero :focus-visible" survive). JS: tokeniser that drops comments and
# unneeded whitespace, preserving newlines where ASI could bite.

def _css_segments(css):
    """Yield (is_string, text) segments; comments outside strings dropped."""
    i, n, buf = 0, len(css), []
    while i < n:
        c = css[i]
        if c in "\"'":
            if buf:
                yield False, "".join(buf); buf = []
            j = i + 1
            while j < n and css[j] != c:
                j += 2 if css[j] == "\\" else 1
            yield True, css[i:j + 1]
            i = j + 1
        elif c == "/" and css[i + 1:i + 2] == "*":
            j = css.find("*/", i + 2)
            i = n if j < 0 else j + 2
            buf.append(" ")
        else:
            buf.append(c); i += 1
    if buf:
        yield False, "".join(buf)


def minify_css(css):
    out = []
    for is_str, seg in _css_segments(css):
        if is_str:
            out.append(seg)
            continue
        seg = re.sub(r"\s+", " ", seg)
        seg = re.sub(r"\s*([{};,>~+])\s*", r"\1", seg)
        seg = re.sub(r":\s+", ":", seg)          # keep space BEFORE ':' (selectors)
        seg = re.sub(r"\(\s+", "(", seg)
        seg = re.sub(r"\s+\)", ")", seg)
        seg = re.sub(r"\s+!important", "!important", seg)
        seg = seg.replace(";}", "}")
        out.append(seg)
    return "".join(out).strip() + "\n"


_JS_WORD = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*")
_JS_NUM = re.compile(r"(?:0[xX][0-9a-fA-F]+|(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)")
_JS_PUNCT = sorted(
    [">>>=", "===", "!==", "**=", "<<=", ">>=", "...", ">>>", "<<", ">>", "**",
     "=>", "++", "--", "&&", "||", "??", "?.", "<=", ">=", "==", "!=", "+=",
     "-=", "*=", "/=", "%=", "&=", "|=", "^="], key=len, reverse=True)
_JS_REGEX_AFTER_WORD = {"return", "typeof", "instanceof", "in", "of", "new",
                        "delete", "void", "case", "do", "else", "yield", "await"}


def _js_tokens(src):
    """Yield (kind, text, newline_before); kind: word/num/str/regex/punct."""
    i, n, prev, nl = 0, len(src), None, False
    while i < n:
        c = src[i]
        if c in " \t\r\f\v":
            i += 1; continue
        if c == "\n":
            nl = True; i += 1; continue
        if c == "/" and src[i + 1:i + 2] == "/":
            j = src.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == "/" and src[i + 1:i + 2] == "*":
            j = src.find("*/", i + 2)
            j = n if j < 0 else j + 2
            nl = nl or "\n" in src[i:j]
            i = j; continue
        if c in "\"'`":
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == "\\" else 1
            tok, kind = src[i:j + 1], "str"; i = j + 1
        elif c == "/" and (prev is None or prev[1] in _JS_REGEX_AFTER_WORD
                           or (prev[0] == "punct" and prev[1] not in (")", "]", "}", "++", "--"))):
            j, in_class = i + 1, False
            while j < n:
                if src[j] == "\\":
                    j += 2; continue
                if src[j] == "[":
                    in_class = True
                elif src[j] == "]":
                    in_class = False
                elif src[j] == "/" and not in_class:
                    break
                j += 1
            j += 1
            while j < n and src[j].isalpha():
                j += 1
            tok, kind = src[i:j], "regex"; i = j
        elif c.isalpha() or c in "_$":
            m = _JS_WORD.match(src, i)
            tok, kind = m.group(0), "word"; i = m.end()
        elif c.isdigit() or (c == "." and src[i + 1:i + 2].isdigit()):
            m = _JS_NUM.match(src, i)
            tok, kind = m.group(0), "num"; i = m.end()
        else:
            tok = next((p for p in _JS_PUNCT if src.startswith(p, i)), c)
            kind = "punct"; i += len(tok)
        yield kind, tok, nl
        prev, nl = (kind, tok), False


def minify_js(src):
    out, prev = [], None
    for kind, tok, nl in _js_tokens(src):
        if prev is not None:
            pk, pt = prev
            if nl and pt in ("return", "throw", "break", "continue", "yield"):
                out.append("\n")  # restricted production: keep ASI semantics
            elif nl and (pk in ("word", "num", "str", "regex")
                         or pt in (")", "]", "}", "++", "--")) \
                    and tok[:1] in "([`+-/":
                out.append("\n")  # possible ASI / continuation boundary
            elif (pt[-1].isalnum() or pt[-1] in "_$") and (tok[0].isalnum() or tok[0] in "_$"):
                out.append(" ")
            elif pt[-1] == "+" and tok[0] == "+" or pt[-1] == "-" and tok[0] == "-":
                out.append(" ")
            elif pt[-1] == "/" and tok[0] in "/*":
                out.append(" ")
        out.append(tok)
        prev = (kind, tok)
    return "".join(out) + "\n"


def build_assets():
    """Minify src/{style.css,tools.js,qr.js} into assets/; return size report."""
    report = []
    for name, fn in (("style.css", minify_css), ("tools.js", minify_js),
                     ("qr.js", minify_js)):
        with open(os.path.join(ROOT, "src", name), encoding="utf-8") as f:
            source = f.read()
        minified = fn(source)
        write(os.path.join("assets", name), minified)
        report.append((name, len(source.encode()), len(minified.encode())))
    return report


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
    for name, before, after in build_assets():
        print(f"  assets/{name}: {before} -> {after} bytes "
              f"({before - after} saved, {100 * (before - after) / before:.1f}%)")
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
    ai_bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web",
               "PerplexityBot", "Google-Extended", "CCBot", "Applebot-Extended",
               "Meta-ExternalAgent"]
    robots = ["User-agent: *", "Allow: /", ""]
    for bot in ai_bots:
        robots += [f"User-agent: {bot}", "Allow: /", ""]
    robots.append(f"Sitemap: {domain}/sitemap.xml")
    write("robots.txt", "\n".join(robots) + "\n")
    llms = [f"# {CONFIG['brand']}", "",
            "ToolKaro is a free collection of 18 browser-based calculators and generators,",
            "built mainly for students, shops, plot buyers and gamers in India, with everyday",
            "converters for global users. Every tool is free, needs no sign-up or app install,",
            "and runs entirely in the browser: marks, dates of birth, UPI IDs and phone numbers",
            "are never uploaded or stored. Each page shows its formula, a worked example, the",
            "official source where one exists, and its last-updated date.",
            "",
            "Key facts: free for every tool; no account; nothing typed is uploaded;",
            "formulas and sources shown on each page; results can be shared to WhatsApp,",
            "Facebook, X or Telegram from the share bar under each result.",
            f"Full plain-text answers and FAQs: {domain}/llms-full.txt",
            f"Contact: {CONFIG['contact_email']} | Facebook: {CONFIG['facebook_url']}",
            f"Last updated: {CONFIG['updated']}",
            "",
            "## Tools"]
    for p in pages:
        llms.append(f"- [{p['h1']}]({domain}/{p['slug']}/): {ANSWERS[p['slug']]}")
    llms += ["", "## Pages", f"- [About]({domain}/about/)", f"- [Privacy]({domain}/privacy/)",
             f"- [Terms]({domain}/terms/)", f"- [Contact]({domain}/contact/)"]
    write("llms.txt", "\n".join(llms) + "\n")
    full = [f"# {CONFIG['brand']} - full answers", "",
            "Free browser-based calculators and generators for India + global users.",
            "Every tool runs client-side; nothing typed is uploaded or stored.",
            f"Last updated: {CONFIG['updated']}",
            f"Contact: {CONFIG['contact_email']}", ""]
    for p in pages:
        full += [f"## {p['h1']}", f"URL: {domain}/{p['slug']}/", "",
                 ANSWERS[p["slug"]], "", "Frequently asked questions:"]
        for q, a in p["faq"]:
            full += [f"Q: {html.unescape(q)}", f"A: {html.unescape(a)}", ""]
    write("llms-full.txt", "\n".join(full) + "\n")
    print(f"Built {len(written)} HTML pages + sitemap/robots/llms")
    for w in written:
        print(" ", w)


if __name__ == "__main__":
    main()
