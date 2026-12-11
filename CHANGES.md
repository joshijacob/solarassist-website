# solarassist.in – Update (11 Dec 2026)

This folder is a full copy of the live site (www.solarassist.in) with the changes below.
To publish: replace the repository's files with these (keep any repo-only files such as
`vercel.json` or `package.json` if they exist), commit, and push. Vercel deploys automatically.

## Bug fixes
- **WhatsApp links fixed (23 buttons)** – were `wa.me/8281770660` (no country code, broken).
  Now `wa.me/918281770660` with a pre-filled greeting.
- **Call links** – now `tel:+918281770660` (37 links).
- **Contact form fixed** – was posting to the placeholder `formspree.io/f/your-form-id`, so every
  enquiry was lost. Replaced with a "Book a Service" form that opens WhatsApp with the customer's
  details (name, phone, homeowner/installer, district, town, service, inverter brand, kW, details).
  Files: `contact/index.html`, `js/script.js`, `css/style.css`.
- **Canonical URLs** – 9 pages pointed to `https://solarassist.in/...`, which redirects to `www`.
  All now use `https://www.solarassist.in/...`.
- **Google Tag Manager (GTM-MBQN5N63)** – was missing on 5 pages (about, contact, testimonials,
  why-choose-us, solar-monitoring-support). Added.

- **Mobile Call/WhatsApp buttons** – below 992px the CSS hid *every* `.cta-buttons` block, so phones
  had no call or WhatsApp button at all, and the sticky call bar (styled in CSS) was never added to
  any page. Now only the header buttons hide on mobile, and every page has the sticky Call/WhatsApp
  bar. Fixed `script.js`, which would have shown that bar on desktop.

## Brand logo and colours
- New logo in the header of every page (`images/logo/solar-assist-logo.webp`, 2x version for sharp screens).
- Favicon (`favicon.ico`, `images/logo/favicon-32.png`) and phone home-screen icon (`apple-touch-icon.png`)
  made from the logo's S + sun mark.
- Site colours changed from orange/blue to the logo's dark green (#1B5E20) and gold (#F2B01E).
- Logo added to the district pages' business schema for Google.

## Service area: 2 → 4 districts
- Pathanamthitta, Kottayam, **Alappuzha**, **Kollam** in all titles, meta descriptions, intros,
  coverage cards, footers and the FAQ (visible text and FAQ schema).
- Removed "Expansion to nearby districts is planned."

## New pages
- `/solar-service-pathanamthitta/`, `/solar-service-kottayam/`, `/solar-service-alappuzha/`,
  `/solar-service-kollam/` – district service pages with locality lists, FAQ, Service + FAQPage
  schema, district-specific WhatsApp message.
- Footer "Service Areas" column added to every page; coverage-card district names link to them.
- Generated from `tools/districts.json` by `python tools/build_districts.py`.

## Existing town pages (were not linked from anywhere)
- `solar-service-in-thiruvalla`, `solar-amc-thiruvalla`, `solar-panel-cleaning-thiruvalla`,
  `solar-service-in-changanacherry`, `solar-panel-cleaning-changanacherry`, `solar-panel-cleaning-kottayam`:
  fixed WhatsApp/call links, added GTM and the Service Areas footer, and linked them from the
  Pathanamthitta / Kottayam district pages.
- `solar-services-kottayam` removed (duplicate of the new Kottayam district page, and it linked to
  two pages that never existed). `vercel.json` 301-redirects it to `/solar-service-kottayam/`.
- `api/send-email.js` and `send_email.php` are not used by any page; left unchanged.

## For Installers page (new)
- `/for-installers/`: service-partner page for installers – what we handle, how it works, FAQ,
  and a partner enquiry form that opens WhatsApp. Linked from the main menu, footers and a new
  "Who We Help" section on the homepage.

## Lead register (Google Sheet)
- Both forms save each submission to a Google Sheet (via Google Apps Script) before opening WhatsApp,
  so leads are kept even if the visitor never taps Send. Tabs: Service Leads, Installer Leads, with a
  Status dropdown and Notes column; optional email alert per lead.
- Script + setup steps: `tools/lead-register/` (Code.gs, README.md). Paste the web-app URL into
  `LEAD_ENDPOINT` in `js/script.js`; until then forms work exactly as before.
- Spam trap field and a privacy note under each form button.
- Form/click tracking now pushes to the Google Tag Manager dataLayer (it called `gtag`, which the
  site doesn't load). Events: `whatsapp_form_submit`, `installer_partner_submit`.

## Alignment pass (all pages)
- `.section-title` now styled site-wide: centred, consistent size, green highlight word. Intro paragraph
  after a title is centred (guide text in `.prose` stays left-aligned).
- Card icons get a round green badge; cards are equal height with "Learn More" buttons lined up at the bottom.
- Inner-page banners unified (`.hero-small`, inline padding removed, generator updated).
- Contact page: styled contact cards (icon + text), map moved into the details column beside the form
  (separate "Find Us" section removed), CTA section background alternates.
- Footer: links and phone readable on the dark background, icons in brand gold.

## Desktop layout
- Card grids size themselves to their item count: 4 cards → 4 across on wide screens (2×2 on tablets),
  5 cards → 3 + 2 centred. No more single card alone on a row with empty space beside it.
- FAQ grids (`.faq-grid`) are 2 columns on desktop.
- Guide text (`.prose`) is centred; section spacing 80px → 64px, and two white sections in a row
  no longer stack both paddings.

## Installer partnership options
- `/for-installers/`: new "Ways to Work With Us" section – Per-Job Service, AMC Partner,
  Warranty & Breakdown Cover – plus a 4-step "Getting Started" onboarding.
- Partner form has a "Preferred arrangement" choice, included in the WhatsApp enquiry.
- "How is the work charged?" FAQ (visible + schema) explains per-visit vs multi-site pricing. No rates published.

## Content expansion
- Homepage: "Why your solar system needs regular service", common problems, how it works (~410 words).
- Service pages expanded to ~480–620 words with practical guides and a visible FAQ + FAQPage schema:
  AMC (is it right for you, AMC vs no AMC, visit checklist), cleaning (how often in Kerala, signs,
  DIY risks), inverter repair (common fault groups, what to do before calling), monitoring
  (why the app shows offline, brand → app table, expected units per kW).
- Inserted by `tools/content_expansion.py` (one-off, skips pages already done). New `.prose` styles in style.css.

## SEO quick fixes
- Removed the placeholder testimonials (made-up names with stock photos from randomuser.me);
  `/testimonials/` is now an honest "Customer Reviews" page asking for real feedback.
- Hero photo self-hosted and compressed: 3.6 MB from Unsplash → 150 KB (desktop) / 75 KB (mobile).
- LocalBusiness structured data and Open Graph/Twitter tags on every page, plus a 1200×630 share image.
  Managed by `python tools/seo_head.py` (run it after `build_districts.py`, before `build_sitemap.py`).
- Homepage FAQ is now visible on the page, matching its FAQ structured data.

## SEO files (new)
- `sitemap.xml` (21 pages) and `robots.txt`. Regenerate with `python tools/build_sitemap.py`.
- `.vercelignore` keeps `tools/` off the live site.

## After deploying
1. Test the booking form and a WhatsApp button on a phone.
2. Google Search Console → add `www.solarassist.in` → submit `sitemap.xml`
   → request indexing for the 4 district pages.
