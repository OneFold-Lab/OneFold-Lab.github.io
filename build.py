#!/usr/bin/env python3
"""Puts the frame around the pages in pages/ and writes them where GitHub Pages expects them. Needs nothing but Python.
The first lines of a page are key: value, then a line ---. {root} in it leads to the top folder."""
import pathlib

HERE = pathlib.Path(__file__).parent
SITE = "https://onefold-lab.github.io/"
FRAME = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}assets/og.png">
<meta name="theme-color" content="#080706">
<link rel="canonical" href="{url}">
<link rel="icon" href="{root}assets/mark.svg" type="image/svg+xml">
<link rel="preload" href="{root}assets/fonts/RedHatDisplay.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css">
</head>
<body class="{body}">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
<a class="name" href="{home}"><img src="{root}assets/mark.svg" alt="" width="392" height="432">OneFold <span>Labs</span></a>
<nav aria-label="Projects">{nav}</nav>
</header>
<main id="main">
{content}</main>
<footer>
<p>OneFold Labs. Curiosity without boundaries.</p>
<a href="https://github.com/OneFold-Lab">GitHub</a>
<a href="{root}assets/fonts/OFL.txt">Font licence</a>
</footer>
</body>
</html>
"""
PAGES = {"": "Home", "studiocraft": "StudioCraft", "subpixelia": "Subpixelia"}


def build():
    written = {}
    for path in PAGES:
        head, content = (HERE / "pages" / f"{path or 'index'}.html").read_text().split("\n---\n", 1)
        values = dict(line.split(": ", 1) for line in head.splitlines())
        root = "../" if path else ""
        nav = "".join(f'<a href="{root}{p}/index.html"{" aria-current=page" if p == path else ""}>{name}</a>' for p, name in PAGES.items() if p)
        nav += '<a href="https://github.com/OneFold-Lab">GitHub</a>'
        page = FRAME.format(root=root, home=f"{root}index.html", nav=nav, url=SITE + (path + "/" if path else ""), site=SITE, body=values.get("body", ""),
                            title=values["title"], description=values["description"], content=content.replace("{root}", root))
        target = HERE / path / "index.html"
        target.parent.mkdir(exist_ok=True)
        target.write_text(page)
        written[target] = page
    return written


if __name__ == "__main__":
    for page in build():
        print(page.relative_to(HERE))
