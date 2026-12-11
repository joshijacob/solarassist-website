"""Add/refresh SEO tags in every page's <head>.

Inserts (or replaces) a block between <!-- SEO-HEAD --> and <!-- /SEO-HEAD -->:
  - Open Graph + Twitter tags (WhatsApp/Facebook link previews), built from
    each page's own <title>, meta description and canonical URL
  - LocalBusiness structured data for Google (same on every page)

Run from the site folder after building pages:
    python tools/build_districts.py
    python tools/seo_head.py
    python tools/build_sitemap.py
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.solarassist.in"
SKIP = {"tools", ".claude", ".git", "handover", "node_modules"}
SHARE_IMAGE = SITE + "/images/logo/share-1200x630.jpg"

BUSINESS = {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "@id": SITE + "/#business",
    "name": "Solar Assist",
    "description": "Service-only solar maintenance company: solar AMC, panel cleaning, "
                   "inverter repair and monitoring support for homeowners, businesses and installers.",
    "url": SITE + "/",
    "logo": SITE + "/images/logo/solar-assist-logo-600.png",
    "image": SHARE_IMAGE,
    "telephone": "+91-8281770660",
    "email": "solarassist25@gmail.com",
    "address": {
        "@type": "PostalAddress",
        "addressLocality": "Changanacherry",
        "addressRegion": "Kerala",
        "addressCountry": "IN",
    },
    "areaServed": [
        {"@type": "AdministrativeArea", "name": f"{d} district, Kerala"}
        for d in ("Pathanamthitta", "Kottayam", "Alappuzha", "Kollam")
    ],
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
        "opens": "09:00",
        "closes": "18:00",
    }],
    "knowsAbout": ["Solar AMC", "Solar panel cleaning", "Solar inverter repair",
                   "Solar monitoring support", "Growatt", "Solis", "Deye", "Sungrow"],
}

BLOCK_RE = re.compile(r"\n?[ \t]*<!-- SEO-HEAD -->.*?<!-- /SEO-HEAD -->\n?", re.S)


def attr(s):
    return html.escape(html.unescape(s), quote=True)


def block_for(page_html):
    title = re.search(r"<title>(.*?)</title>", page_html, re.S).group(1).strip()
    desc_m = re.search(r'<meta name="description"\s+content="(.*?)"', page_html, re.S)
    desc = " ".join(desc_m.group(1).split()) if desc_m else ""
    url = re.search(r'<link rel="canonical" href="([^"]+)"', page_html).group(1)
    ld = json.dumps(BUSINESS, ensure_ascii=False, indent=2)
    return f"""
  <!-- SEO-HEAD -->
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Solar Assist" />
  <meta property="og:locale" content="en_IN" />
  <meta property="og:title" content="{attr(title)}" />
  <meta property="og:description" content="{attr(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{SHARE_IMAGE}" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <script type="application/ld+json">
{ld}
  </script>
  <!-- /SEO-HEAD -->
"""


def main():
    n = 0
    for f in sorted(ROOT.rglob("index.html")):
        if f.relative_to(ROOT).parts[0] in SKIP:
            continue
        s = f.read_bytes().decode("utf-8")
        s = BLOCK_RE.sub("\n", s)
        s = s.replace("</head>", block_for(s).rstrip("\n") + "\n</head>", 1)
        f.write_bytes(s.encode("utf-8"))
        n += 1
    print(f"SEO head block written to {n} pages")


if __name__ == "__main__":
    main()
