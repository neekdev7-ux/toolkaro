# ToolKaro — Phase 1

Free English tool website for India + global SEO traffic. 18 tools (student/exam first),
homepage hub with search, About/Privacy/Terms/Contact, 404, sitemap, robots, llms.txt.
Pure static HTML/CSS/vanilla JS — every tool runs in the browser, nothing is uploaded.
Brand name "ToolKaro" is a working name; domain/trademark availability is **not** checked.

Built 2026-12-20 from `keyword-research-en.md` (70 live SERPs, lead niche India student/exam tools).

## Preview locally

```bash
cd toolkaro
python3 -m http.server 8000
# open http://localhost:8000
```

On a phone, unzip `toolkaro-phase1.zip` anywhere and use the deploy steps below —
the site needs no build step to serve.

## Rebuild after edits

Page content lives in `content/*.py`, templates in `build.py`, readable
styles/tool logic/QR encoder in `src/style.css`, `src/tools.js`, `src/qr.js`
(written for this project, no third-party code or licence obligations).
`python3 build.py` minifies them into `assets/` — edit `src/`, never `assets/`
directly, and bump `asset_version` in CONFIG when assets change.

```bash
python3 build.py            # regenerates all HTML + sitemap/robots/llms
node tests/test_tools.js    # 83 unit tests: formulas, links, words, QR/RS
python3 tests/check_site.py # serves locally; checks 200s, links, titles, JSON-LD
```

## Placeholder swaps before going live (all in `build.py` CONFIG)

1. `domain` — set to `https://neekdev7-ux.github.io/toolkaro` (GitHub Pages).
   If a custom domain is bought later, swap it here, set `base_path` to `""`
   (currently `"/toolkaro"` for the GitHub Pages project subpath), and re-run `python3 build.py`.
2. `contact_email` — currently `contact@example.com`. Replace with a mailbox you control.
3. `adsense_id` / `ga4_id` — empty. Paste after AdSense approval / GA4 setup;
   ad slots are already reserved as commented placeholders in every tool page.
4. Brand — change `brand` in CONFIG plus the logo text in `build.py` header if renamed.

## Deploy (GitHub Pages, free)

Site is pushed to `neekdev7-ux/toolkaro` (branch `main`, index.html at root).
To make it live: repo **Settings → Pages → Build and deployment**: Source =
*Deploy from a branch*, Branch = `main`, folder = `/ (root)`. Save.
Wait 1–2 minutes — live at `https://neekdev7-ux.github.io/toolkaro/`.

Alternative: import the same repo into Vercel from your Vercel account
(Add New → Project → import `toolkaro`) — no settings needed, it is static.

## After launch checklist

- Google Search Console: add the property, submit `sitemap.xml`.
- Verify top keywords on Google.co.in (incognito) — research samples may
  under-represent Google India.
- AdSense: apply after pages are indexed; paste the publisher ID into CONFIG.
- Re-check dated facts yearly: exam age-limit presets, VTU/CBSE rules.

## Formula sources (checked 2026-12-20)

- VTU: 2015/2017/2018 schemes `(CGPA − 0.75) × 10`; 2021 (final, cl. 21OB13.2) /
  2022 (cl. 22OB6.7) `CGPA × 10`. Secondary sources conflict — pages say check your scheme.
- Anna University: `CGPA × 10`, Regulations 2021 cl. 15.5.3 + ACoE letter (R-2015/18/19).
- CBSE best-of-five: skill-education circular 10 Jan 2025 (two languages + best 3 of
  the rest incl. skill subject); English + best 4 shown separately as school convention.
  CBSE CGPA × 9.5 per Circular 24/2010 (indicative).
- Land: cent 435.6, marla 272.25 (society 225 variant), kanal 5,445, guntha 1,089 sq ft.
- Game name limits: BGMI 14 reported (16 disputed — designed for 14), Free Fire 12.
  Neither publisher prints an official nickname limit; pages say confirm on rename screen.
- Cups→grams: common chart values (flour 120, sugar 200, butter 227, rice 185 g/cup),
  labelled approximate; besan/rava/coconut/nuts are approximate chart values.
- Exam age presets are typical recent general-category limits, labelled
  "check official notification" — not eligibility guarantees.
