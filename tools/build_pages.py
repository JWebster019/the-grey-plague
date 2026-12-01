#!/usr/bin/env python3
"""Build the handoff site so every page shares one look.

Run from the repo root after editing any .md, assets/site.css or a page's markers:
    pip install markdown
    python3 tools/build_classes.py   # only if class data changed
    python3 tools/build_pages.py

1. Each Markdown document in PAGES gets a sibling .html page.
2. Every page with SITE markers gets the shared pieces written in:
     <!-- SITE:HEAD --> font link + assets/site.css inlined (so pages are self-contained,
                        open offline, and never pick up a stale cached stylesheet)
     <!-- SITE:TOP -->  the top bar
     <!-- SITE:FOOT --> the footer
Edit assets/site.css, never the inlined copies.
"""
import os
import re

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES = [  # path, page title, crumb
    ("01-visualize/text-summary.md", "Text summary", "Part 1 · Visualize"),
    ("03-showcase/storyboard.md", "Showcase storyboard", "Part 3 · Showcase"),
    ("03-showcase/source/voiceover-and-music.md", "Voice-over and music", "Part 3 · Showcase"),
    ("04-prove/test-report.md", "Test report", "Part 4 · Prove"),
    ("04-prove/changelog.md", "Changelog", "Part 4 · Prove"),
    ("04-prove/changelog-update-prompt.md", "Updating the changelog", "Part 4 · Prove"),
    ("tool-log.md", "Tool log", "Across all parts"),
    ("reflection.md", "Reflection", "Across all parts"),
    ("build-notes.md", "Build notes: hosting, access and security", "Across all parts"),
]

SITE_PAGES = ["index.html", "01-visualize/overview.html", "02-document/guide.html"] + [p[:-3] + ".html" for p, _, _ in PAGES]

NAV = [
    ("index.html#trailer", "Trailer"),
    ("index.html#classes", "Classes"),
    ("index.html#lumina", "Lumina"),
    ("index.html#parts", "The four parts"),
    ("01-visualize/overview.html", "Overview"),
    ("02-document/guide.html", "Guide"),
    ("04-prove/changelog.html", "Changelog"),
    ("build-notes.html", "Build notes"),
    ("tool-log.html", "Tool log"),
]

# Pixelify Sans draws 2, 3 and 5 so they look like 8, so digits come from Jersey 15 (loaded with only the digits).
FONT = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400..700&amp;display=swap">\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jersey+15&amp;text=0123456789&amp;display=swap">')


def head():
    css = open(os.path.join(ROOT, "assets/site.css"), encoding="utf-8").read()
    return f"<!-- SITE:HEAD -->\n{FONT}\n<style>\n{css}</style>\n<!-- /SITE:HEAD -->"


def top(page):
    prefix = "../" * page.count("/")
    links = "".join(
        f'<a class="nav" href="{prefix}{href}"{" aria-current=\"page\"" if href == page else ""}>{label}</a>'
        for href, label in NAV
    )
    return ('<!-- SITE:TOP --><header class="topbar"><div class="wrap">'
            f'<a class="brand" href="{prefix}index.html"><span class="block" aria-hidden="true"></span>The Grey Plague</a>'
            f'<nav class="navlinks" aria-label="Site">{links}</nav></div></header><!-- /SITE:TOP -->')


def foot(page):
    prefix = "../" * page.count("/")
    return ('<!-- SITE:FOOT --><footer class="site"><div class="wrap">'
            '<span>The Grey Plague · class project handoff by Jack and Lauren, Fall 2026. '
            "Map: Falcon's Rock by Studio-Winthor. Not affiliated with Mojang or Microsoft.</span>"
            f'<span><a href="{prefix}index.html">Handoff home</a> · '
            '<a href="https://github.com/JWebster019/the-grey-plague">Repository</a></span>'
            '</div></footer><!-- /SITE:FOOT -->')


def render(md_path, title, crumb):
    text = open(os.path.join(ROOT, md_path), encoding="utf-8").read()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "toc"])
    body = re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    prefix = "../" * md_path.count("/")
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · The Grey Plague</title>
<!-- SITE:HEAD --><!-- /SITE:HEAD -->
</head>
<body>
<!-- SITE:TOP --><!-- /SITE:TOP -->
<header class="doc-head"><div class="wrap narrow">
  <div class="crumbs"><a href="{prefix}index.html">Handoff</a> / {crumb}</div>
  <h1>{title}</h1>
  <a class="small" href="{os.path.basename(md_path)}">View the Markdown source</a>
</div></header>
<main class="doc"><div class="wrap narrow">
{body}
</div></main>
<!-- SITE:FOOT --><!-- /SITE:FOOT -->
</body>
</html>
"""
    out = md_path[:-3] + ".html"
    open(os.path.join(ROOT, out), "w", encoding="utf-8").write(page)


def sync(page):
    path = os.path.join(ROOT, page)
    s = open(path, encoding="utf-8").read()
    for name, fn in (("HEAD", lambda: head()), ("TOP", lambda: top(page)), ("FOOT", lambda: foot(page))):
        pat = re.compile(rf"<!-- SITE:{name} -->.*?<!-- /SITE:{name} -->", re.S)
        if not pat.search(s):
            raise SystemExit(f"{page}: missing SITE:{name} markers")
        s = pat.sub(lambda m: fn(), s, count=1)
    open(path, "w", encoding="utf-8").write(s)
    print("synced", page)


if __name__ == "__main__":
    for p in PAGES:
        render(*p)
    for p in SITE_PAGES:
        sync(p)
