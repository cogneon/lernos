#!/usr/bin/env python3
"""Konvertiert die alten reveal.js-Folien (Pandoc-HTML) nach Slidev-Markdown."""
from __future__ import annotations
import re
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / "docs"
OUT = ROOT / "slides"
LOCAL_IMAGES = {
    "https://upload.wikimedia.org/wikipedia/commons/thumb/4/42/HNL_Wiki_Wiki_Bus.jpg/320px-HNL_Wiki_Wiki_Bus.jpg": "./images/hnl-wiki-wiki-bus.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/thumb/0/04/Cycling_Amsterdam_03.jpg/320px-Cycling_Amsterdam_03.jpg": "./images/cycling-amsterdam.jpg",
}

def inline(node) -> str:
    if isinstance(node, NavigableString):
        return re.sub(r"\s+", " ", str(node))
    if not isinstance(node, Tag):
        return ""
    tag = node.name
    inner = "".join(inline(c) for c in node.children).strip()
    if tag in ("strong", "b"):
        return f"**{inner}**"
    if tag in ("em", "i"):
        return f"*{inner}*"
    if tag == "small":
        return f"<small>{inner}</small>"
    if tag == "a":
        href = node.get("href", "")
        if node.find("img"):
            img = node.find("img")
            src = img.get("src") or img.get("data-src") or ""
            return f'<a href="{href}" target="_blank"><img src="{src}" width="{img.get("width", "60%")}" alt="{img.get("alt", "")}"></a>'
        return f"[{inner}]({href})"
    if tag == "code":
        return f"`{inner}`"
    if tag == "br":
        return "\n"
    if tag == "img":
        src = node.get("src") or node.get("data-src") or ""
        src = LOCAL_IMAGES.get(src, src)
        width = node.get("width")
        if width:
            return f'<img src="{src}" width="{width}" alt="{node.get("alt", "")}">'
        return f'<img src="{src}" alt="{node.get("alt", "")}">'
    if tag in ("span", "p"):
        return inner
    return inner

def block(sec) -> str:
    lines = []
    for child in sec.children:
        if not isinstance(child, Tag):
            continue
        if child.name in ("h1", "h2", "h3"):
            lines.append(f"# {inline(child).strip().replace(chr(10), '<br>')}")
        elif child.name == "p":
            small = child.find("small")
            if small:
                lines.append("> " + inline(small).strip())
            else:
                txt = inline(child).strip()
                if txt:
                    lines.append(txt)
        elif child.name in ("ul", "ol"):
            for i, li in enumerate(child.find_all("li", recursive=False), 1):
                prefix = f"{i}." if child.name == "ol" else "-"
                lines.append(f"{prefix} {inline(li).strip()}")
        elif child.name == "table":
            rows = []
            for tr in child.find_all("tr"):
                cells = [inline(c).strip() for c in tr.find_all(["td", "th"])]
                rows.append("<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>")
            lines.append("<table>" + "".join(rows) + "</table>")
        elif child.name in ("img", "a", "figure"):
            lines.append(inline(child).strip())
        elif child.name == "div":
            txt = inline(child).strip()
            if txt:
                lines.append(txt)
    return "\n\n".join(x for x in lines if x).strip()

def leaves(sec):
    subs = sec.find_all("section", recursive=False)
    if subs:
        for sub in subs:
            yield from leaves(sub)
    else:
        yield sec

def convert(lang: str, title: str):
    soup = BeautifulSoup((SRC / f"{lang}-slides" / "index.html").read_text(encoding="utf-8"), "html.parser")
    root = soup.select_one(".slides")
    slides = []
    for top in root.find_all("section", recursive=False):
        for sec in leaves(top):
            content = block(sec)
            if content:
                slides.append(content)
    if slides:
        first = re.sub(r"<[^>]+>", "", slides[0]).strip()
        if not first or slides[0].lstrip().startswith(("!", "<img")):
            slides[0] = '![lernOS](./images/lernOS-logo-white.svg)'
        if slides and "KEEP CALM" in slides[-1].upper():
            text = re.sub(r"^#\s*", "", slides[-1]).replace("\n", " ")
            text = re.sub(r"\s+", " ", text).strip()
            text = text.replace("&", "&amp;").replace(" &amp; ", " &amp;<br>")
            slides[-1] = '<div class="lo-keep-calm"><h1>' + text + '</h1></div>'
        slides = [x.replace("https://colearn.social/@lernos", "https://mastodon.social/@lernos").replace("@lern_os", "@lernos") for x in slides]
    front = f'''---
theme: default
title: "{title}"
info: |
  lernOS Präsentation ({lang.upper()})
highlighter: shiki
transition: slide-left
mdc: true
colorSchema: dark
---

'''
    (OUT / lang).mkdir(parents=True, exist_ok=True)
    (OUT / lang / "slides.md").write_text(front + "\n\n---\n\n".join(slides) + "\n", encoding="utf-8")
    print(lang, len(slides), "Folien")

if __name__ == "__main__":
    convert("de", "lernOS in a Nutshell (DE)")
    convert("en", "lernOS in a Nutshell (EN)")
