"""Build sitemap.xml and robots.txt from the pages in the site folder.

Run from the site folder after adding or changing pages:
    python tools/build_sitemap.py
Every <folder>/index.html becomes a URL. lastmod uses the file's modified date.
"""
import datetime
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.solarassist.in"
SKIP = {"tools", ".claude", ".git", "node_modules"}

# Higher priority = more important to you (hint only; Google may ignore it).
def priority(path):
    if path == "/":
        return "1.0"
    if path.startswith("/solar-service-") or path == "/services/" or path == "/contact/":
        return "0.9"
    if path.startswith(("/services/", "/solar-service-in-", "/solar-amc-", "/solar-panel-cleaning-")):
        return "0.8"
    return "0.6"


def pages():
    for f in sorted(ROOT.rglob("index.html")):
        rel = f.relative_to(ROOT)
        if rel.parts[0] in SKIP:
            continue
        html = f.read_text(encoding="utf-8", errors="ignore")
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', html, re.I):
            continue
        path = "/" + "/".join(rel.parts[:-1]) + ("/" if len(rel.parts) > 1 else "")
        lastmod = datetime.date.fromtimestamp(f.stat().st_mtime).isoformat()
        yield path, lastmod


def main():
    entries = list(pages())
    entries.sort(key=lambda e: (-float(priority(e[0])), e[0]))
    urls = "\n".join(
        f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{m}</lastmod>\n"
        f"    <priority>{priority(p)}</priority>\n  </url>"
        for p, m in entries
    )
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{urls}\n</urlset>\n",
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n",
        encoding="utf-8",
    )
    print(f"sitemap.xml: {len(entries)} pages")
    for p, _ in entries:
        print("  ", p)


if __name__ == "__main__":
    main()
