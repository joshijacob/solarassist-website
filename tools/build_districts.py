"""Build the district service-area pages from tools/districts.json.

Run from the site folder:  python tools/build_districts.py
Then run tools/seo_head.py and tools/build_sitemap.py.
Creates /solar-service-<district>/index.html for each district.
"""
import json
import pathlib
from html import escape
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "tools" / "districts.json").read_text(encoding="utf-8"))
SITE = "https://www.solarassist.in"
PHONE = "918281770660"
DISTRICTS = {k: v for k, v in DATA.items() if not k.startswith("_")}


FOOTER_AREAS = """    <div class="footer-column service-areas">
      <h3>Service Areas</h3>
      <ul class="footer-links">
        <li><a href="/solar-service-pathanamthitta/">Pathanamthitta</a></li>
        <li><a href="/solar-service-kottayam/">Kottayam</a></li>
        <li><a href="/solar-service-alappuzha/">Alappuzha</a></li>
        <li><a href="/solar-service-kollam/">Kollam</a></li>
      </ul>
    </div>
"""


def wa(text):
    return f"https://wa.me/{PHONE}?text={quote(text)}"


def district_links(current):
    out = []
    for slug, d in DISTRICTS.items():
        if slug == current:
            continue
        out.append(f'<a href="/solar-service-{slug}/" class="btn btn-outline">'
                   f'<i class="fas fa-map-marker-alt"></i> {escape(d["name"])}</a>')
    return "\n      ".join(out)


def build(slug, d):
    name = d["name"]
    url = f"{SITE}/solar-service-{slug}/"
    hubs = d["hubs"]
    hub_names = list(hubs)
    hub_list_text = ", ".join(hub_names[:-1]) + " and " + hub_names[-1]
    wa_link = escape(wa(f"Hi Solar Assist, I need solar service in {name} district. My location: "))

    hub_cards = "\n".join(
        f"""      <div class="feature">
        <i class="fas fa-map-marker-alt"></i>
        <h3>{escape(hub)} area</h3>
        <p>{escape(", ".join(places))} &amp; nearby places.</p>
      </div>"""
        for hub, places in hubs.items()
    )

    town_pages = d.get("town_pages") or {}
    town_html = ""
    if town_pages:
        btns = "\n      ".join(
            f'<a href="{escape(u)}" class="btn btn-outline">{escape(t)}</a>' for t, u in town_pages.items())
        town_html = f"""
    <p class="text-center" style="margin-top:30px;"><strong>Local service pages:</strong></p>
    <div class="cta-buttons" style="justify-content:center;flex-wrap:wrap;">
      {btns}
    </div>"""

    faqs = [
        (f"Do you provide solar service in {name} district?",
         f"Yes. Solar Assist provides solar AMC, panel cleaning, inverter repair and monitoring support across {name} district, including {hub_list_text} areas."),
        ("My installer is not responding. Can you service my system?",
         "Yes. We service solar systems installed by any company, for all major inverter brands including Growatt, Solis, Deye, Sungrow, SMA, Fronius, Sofar, Enphase and Delta."),
        (f"How quickly can you attend a service request in {name}?",
         "For most cases we respond within 24–48 hours. AMC customers receive priority support."),
        (f"I am a solar installer with customers in {name}. Can you handle service for us?",
         "Yes. We work as a local service partner for installers, attending fault calls, inspections and cleaning at your customers' sites. Call or WhatsApp us to discuss."),
    ]
    faq_html = "\n".join(
        f"""      <div class="service-card">
        <div class="service-content">
          <h3>{escape(q)}</h3>
          <p>{escape(a)}</p>
        </div>
      </div>"""
        for q, a in faqs
    )

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": f"Solar maintenance and repair service in {name}",
                "serviceType": ["Solar AMC", "Solar panel cleaning", "Solar inverter repair", "Solar monitoring support"],
                "url": url,
                "provider": {
                    "@type": "LocalBusiness",
                    "name": "Solar Assist",
                    "url": SITE + "/",
                    "logo": SITE + "/images/logo/solar-assist-logo-600.png",
                    "telephone": "+91-8281770660",
                    "email": "solarassist25@gmail.com",
                    "address": {
                        "@type": "PostalAddress",
                        "addressLocality": "Changanacherry",
                        "addressRegion": "Kerala",
                        "addressCountry": "IN",
                    },
                },
                "areaServed": [{"@type": "AdministrativeArea", "name": f"{name} district, Kerala"}]
                + [{"@type": "Place", "name": f"{h}, {name}"} for h in hub_names],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in faqs
                ],
            },
        ],
    }

    title = f"Solar Service in {name} | AMC, Cleaning & Inverter Repair – Solar Assist"
    desc = (f"Solar maintenance in {name} district – AMC, panel cleaning, inverter repair & monitoring support "
            f"in {', '.join(hub_names[:4])} and nearby. Any installer, any brand. Call or WhatsApp Solar Assist.")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />

  <title>{escape(title)}</title>

  <meta name="description"
        content="{escape(desc)}" />

  <link rel="canonical" href="{url}" />

  <link rel="icon" href="/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" href="/images/logo/favicon-32.png" sizes="32x32" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <meta name="theme-color" content="#1B5E20" />

  <!-- Global CSS -->
  <link rel="stylesheet" href="/css/style.css" />

  <!-- Font Awesome -->
  <link rel="stylesheet"
        href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" />

  <!-- Google Tag Manager -->
  <script>
    (function (w, d, s, l, i) {{
      w[l] = w[l] || [];
      w[l].push({{ 'gtm.start': new Date().getTime(), event: 'gtm.js' }});
      var f = d.getElementsByTagName(s)[0],
        j = d.createElement(s), dl = l != 'dataLayer' ? '&l=' + l : '';
      j.async = true;
      j.src = 'https://www.googletagmanager.com/gtm.js?id=' + i + dl;
      f.parentNode.insertBefore(j, f);
    }})(window, document, 'script', 'dataLayer', 'GTM-MBQN5N63');
  </script>

  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
</head>

<body>

<!-- GTM (noscript) -->
<noscript>
  <iframe src="https://www.googletagmanager.com/ns.html?id=GTM-MBQN5N63"
          height="0" width="0" style="display:none;visibility:hidden"></iframe>
</noscript>

<!-- Generated by tools/build_districts.py from tools/districts.json - edit those, not this file. -->

<!-- ================= HEADER (COMMON) ================= -->
<header>
  <div class="container header-container">

    <a href="/" class="logo">
      <img src="/images/logo/solar-assist-logo.webp" srcset="/images/logo/solar-assist-logo.webp 1x, /images/logo/solar-assist-logo@2x.webp 2x" alt="Solar Assist – Solar Service &amp; AMC" width="168" height="44" />
    </a>

    <nav class="nav-menu">
      <a href="/" class="nav-link">Home</a>
      <a href="/services/" class="nav-link active">Services</a>
      <a href="/for-installers/" class="nav-link">For Installers</a>
      <a href="/about/" class="nav-link">About</a>
      <a href="/why-choose-us/" class="nav-link">Why Choose Us</a>
      <a href="/testimonials/" class="nav-link">Testimonials</a>
      <a href="/contact/" class="nav-link">Contact</a>
    </nav>

    <div class="cta-buttons">
      <a href="tel:+{PHONE}" class="btn btn-primary">
        <i class="fas fa-phone"></i> Call Now
      </a>
      <a href="{wa_link}" target="_blank" class="btn btn-secondary">
        <i class="fab fa-whatsapp"></i> WhatsApp
      </a>
    </div>

    <button class="mobile-menu-btn" id="mobileMenuBtn">
      <i class="fas fa-bars"></i>
    </button>
  </div>
</header>

<!-- Mobile Navigation -->
<div class="mobile-nav" id="mobileNav">
  <a href="/" class="nav-link">Home</a>
  <a href="/services/" class="nav-link active">Services</a>
  <a href="/for-installers/" class="nav-link">For Installers</a>
  <a href="/about/" class="nav-link">About</a>
  <a href="/why-choose-us/" class="nav-link">Why Choose Us</a>
  <a href="/testimonials/" class="nav-link">Testimonials</a>
  <a href="/contact/" class="nav-link">Contact</a>
</div>

<!-- ================= HERO ================= -->
<section class="hero" style="padding:100px 20px 60px;">
  <div class="container">
    <h1>Solar Service in {escape(name)} District</h1>
    <p>{escape(d["intro"])}</p>

    <div class="cta-buttons">
      <a href="tel:+{PHONE}" class="btn btn-primary">
        <i class="fas fa-phone"></i> Call for Service
      </a>
      <a href="{wa_link}" target="_blank" class="btn btn-secondary">
        <i class="fab fa-whatsapp"></i> WhatsApp Us
      </a>
    </div>
  </div>
</section>

<!-- ================= SERVICES ================= -->
<section class="section-padding">
  <div class="container">
    <h2 class="section-title">Solar Services in <span>{escape(name)}</span></h2>
    <p class="text-center" style="max-width:900px;margin:0 auto 40px;">
      Installer not responding? We service any system, any brand. {escape(d["local_note"])}
    </p>

    <div class="features">
      <div class="feature">
        <i class="fas fa-file-contract"></i>
        <h3><a href="/services/solar-amc/">Solar AMC</a></h3>
        <p>Scheduled inspections, preventive maintenance and priority breakdown support.</p>
      </div>
      <div class="feature">
        <i class="fas fa-spray-can-sparkles"></i>
        <h3><a href="/services/solar-panel-cleaning/">Panel Cleaning</a></h3>
        <p>Safe soft-brush washing to restore lost generation.</p>
      </div>
      <div class="feature">
        <i class="fas fa-bolt"></i>
        <h3><a href="/services/solar-inverter-repair/">Inverter Repair</a></h3>
        <p>Error codes, shutdowns and no-generation faults diagnosed and fixed.</p>
      </div>
      <div class="feature">
        <i class="fas fa-mobile-screen-button"></i>
        <h3><a href="/services/solar-monitoring-support/">Monitoring Support</a></h3>
        <p>App offline, missing data or alerts — we get your monitoring working again.</p>
      </div>
    </div>
  </div>
</section>

<!-- ================= AREAS ================= -->
<section class="section-padding bg-light">
  <div class="container">
    <h2 class="section-title">Areas We Cover in <span>{escape(name)}</span></h2>
    <p class="text-center" style="max-width:900px;margin:0 auto 40px;">
      Don’t see your place? We likely still cover it — call or WhatsApp us with your location.
    </p>

    <div class="features">
{hub_cards}
    </div>
{town_html}
  </div>
</section>

<!-- ================= FAQ ================= -->
<section class="section-padding">
  <div class="container">
    <h2 class="section-title">Frequently Asked <span>Questions</span></h2>
    <div class="services-grid faq-grid">
{faq_html}
    </div>
  </div>
</section>

<!-- ================= CTA ================= -->
<section class="section-padding bg-light">
  <div class="container text-center">
    <h2>Need Solar Service in {escape(name)}?</h2>
    <p>Call, WhatsApp, or <a href="/contact/">book a service online</a>.</p>

    <div class="cta-buttons">
      <a href="tel:+{PHONE}" class="btn btn-primary">
        <i class="fas fa-phone"></i> Call 8281770660
      </a>
      <a href="{wa_link}" target="_blank" class="btn btn-secondary">
        <i class="fab fa-whatsapp"></i> WhatsApp
      </a>
    </div>

    <p style="margin-top:30px;">We also serve:</p>
    <div class="cta-buttons">
      {district_links(slug)}
    </div>
  </div>
</section>

<!-- ================= FOOTER (COMMON) ================= -->
<footer>
  <div class="container footer-content">

    <div class="footer-column">
      <h3>Solar Assist</h3>
      <p>
        Trusted solar maintenance and AMC service provider
        in Pathanamthitta, Kottayam, Alappuzha and Kollam districts.
      </p>
    </div>

    <div class="footer-column">
      <h3>Quick Links</h3>
      <ul class="footer-links">
        <li><a href="/">Home</a></li>
        <li><a href="/services/">Services</a></li>
        <li><a href="/for-installers/">For Installers</a></li>
        <li><a href="/contact/">Contact</a></li>
      </ul>
    </div>

{FOOTER_AREAS}

    <div class="footer-column">
      <h3>Contact</h3>
      <p><i class="fas fa-phone"></i> <a href="tel:+{PHONE}">8281770660</a></p>
      <p><i class="fas fa-envelope"></i> solarassist25@gmail.com</p>
      <p><i class="fas fa-location-dot"></i> Changanacherry, Kottayam</p>
    </div>

  </div>

  <div class="copyright">
    © 2026 Solar Assist. All rights reserved.
  </div>
</footer>

<!-- Sticky mobile call bar -->
<div class="sticky-cta">
  <a href="tel:+918281770660" class="sticky-call"><i class="fas fa-phone"></i> Call Now</a>
  <a href="{wa_link}" target="_blank" class="sticky-whatsapp"><i class="fab fa-whatsapp"></i> WhatsApp</a>
</div>

<script src="/js/script.js"></script>
</body>
</html>
"""


if __name__ == "__main__":
    for slug, d in DISTRICTS.items():
        out = ROOT / f"solar-service-{slug}" / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(build(slug, d), encoding="utf-8", newline="\n")
        print("built", out.relative_to(ROOT).as_posix())
