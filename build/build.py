#!/usr/bin/env python3
"""Assemble the Haryana Road Link site into ../ (folder-per-page URLs)."""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from template import head, header, footer, SITE
import pages

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

BUILDS = [
    (pages.about,     "about/index.html",               "/about/"),
    (pages.corporate, "corporate-contracts/index.html", "/corporate-contracts/"),
    (pages.vehicle,   "vehicle-sourcing/index.html",    "/vehicle-sourcing/"),
    (pages.packers,   "packers-and-movers/index.html",  "/packers-and-movers/"),
    (pages.contact,   "contact/index.html",             "/contact/"),
    (pages.privacy,   "privacy-policy/index.html",      "/privacy-policy/"),
    (pages.terms,     "terms/index.html",               "/terms/"),
    (pages.notfound,  "404.html",                       None),
]

for fn, outpath, navkey in BUILDS:
    title, desc, path, body, extra = fn()
    html = head(title, desc, path, extra) + header(navkey) + body + footer()
    dest = os.path.join(ROOT, outpath)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  built {outpath:38s} {len(html)//1024} KB")

# ------------------------------------------------------------- sitemap ----
today = datetime.date.today().isoformat()
urls = ["/", "/about/", "/corporate-contracts/", "/vehicle-sourcing/",
        "/packers-and-movers/", "/contact/", "/privacy-policy/", "/terms/"]
entries = "\n".join(
    f"  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{today}</lastmod>\n"
    f"    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if u=='/' else '0.8' if u.count('/')==2 and 'policy' not in u and 'terms' not in u else '0.3'}</priority>\n  </url>"
    for u in urls)
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n')
print("  built sitemap.xml")

with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("  built robots.txt")
print("done.")
