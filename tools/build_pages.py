#!/usr/bin/env python3
"""Turn the handoff's Markdown documents into styled HTML pages.

Run from the repo root after editing any .md listed in PAGES:
    pip install markdown
    python3 tools/build_pages.py

Each .md gets a sibling .html that uses assets/site.css and the shared top bar,
so the GitHub Pages site and a local copy look the same. Links between .md
files are rewritten to the .html versions. The .md stays the source of truth.
"""
import os
import re
import sys

import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# path, page title, crumb (part label)
PAGES = [
    ("01-visualize/text-summary.md", "Text summary", "Part 1 · Visualize"),
    ("03-showcase/storyboard.md", "Showcase storyboard", "Part 3 · Showcase"),
    ("04-prove/test-report.md", "Test report", "Part 4 · Prove"),
    ("04-prove/changelog.md", "Changelog", "Part 4 · Prove"),
    ("04-prove/changelog-update-prompt.md", "Updating the changelog", "Part 4 · Prove"),
    ("tool-log.md", "Tool log", "Across all parts"),
    ("reflection.md", "Reflection", "Across all parts"),
    ("build-notes.md", "Build notes: hosting, access and security", "Across all parts"),
]

NAV = [
    ("index.html#classes", "Classes"),
    ("index.html#parts", "The four parts"),
    ("01-visualize/overview.html", "Overview"),
    ("02-document/guide.html", "Guide"),
    ("04-prove/changelog.html", "Changelog"),
    ("build-notes.html", "Build notes"),
    ("tool-log.html", "Tool log"),
]


def topbar(prefix, current):
    links = "".join(
        f'<a class="nav" href="{prefix}{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for href, label in NAV
    )
    return (
        '<header class="topbar"><div class="wrap">'
        f'<a class="brand" href="{prefix}index.html"><span class="block" aria-hidden="true"></span>The Grey Plague</a>'
        f'{links}</div></header>'
    )


def footer(prefix):
    return (
        '<footer class="site"><div class="wrap">'
        '<span>The Grey Plague · class project handoff by Jack and Lauren, Fall 2026.</span>'
        f'<span><a href="{prefix}index.html">Back to the handoff home</a></span>'
        '</div></footer>'
    )


def render(md_path, title, crumb):
    src = os.path.join(ROOT, md_path)
    with open(src, encoding="utf-8") as f:
        text = f.read()
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    # .md links -> .html (keep external links and anchors)
    body = re.sub(r'href="(?!https?:)([^"#]+)\.md(#[^"]*)?"', lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', body)
    # scrollable tables on phones
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    depth = md_path.count("/")
    prefix = "../" * depth
    current = md_path[:-3] + ".html"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · The Grey Plague</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400..700&display=swap">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
{topbar(prefix, current)}
<div class="doc-head"><div class="wrap narrow">
  <div class="crumbs"><a href="{prefix}index.html">Handoff</a> / {crumb}</div>
  <h1>{title}</h1>
  <a class="small" href="{os.path.basename(md_path)}">View the Markdown source</a>
</div></div>
<main class="doc"><div class="wrap narrow">
{body}
</div></main>
{footer(prefix)}
</body>
</html>
"""
    out = os.path.join(ROOT, current)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", current)


if __name__ == "__main__":
    for page in PAGES:
        render(*page)
    sys.exit(0)
