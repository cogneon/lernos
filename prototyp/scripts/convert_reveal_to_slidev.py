#!/usr/bin/env python3
"""Einmalige Konvertierung der alten reveal.js-Folien nach Slidev-Markdown."""
from __future__ import annotations
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT.parent / "presentation"
OUT = ROOT / "slides"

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
    if tag == "a":
        href = node.get("href", "")
        if node.find("img"):
            img = node.find("img")
            return f'<a href="{href}"><img src="{img.get("src", "")}" width="{img.get("width", "60%")}" alt="{img.get("alt", "")}"></a>'
        return f"[{inner}]({href})"
    if tag == "code":
        return f"`{inner}`"
    if tag == "br":
        return "\n"
    if tag == "img":
        width = node.get("width")
        if width:
            return f'<img src="{node.get("src", "")}" width="{width}" alt="{node.get("alt", "")}">'
        return f'![{node.get("alt", "")}]({node.get("src", "")})'
    return inner

def block(sec) -> str:
    lines = []
    for child in sec.children:
        if not isinstance(child, Tag):
            continue
        if child.name in ("h1", "h2", "h3"):
            lines.append(f"# {inline(child).strip()}")
        elif child.name == "p":
            txt = inline(child).strip()
            if txt:
                lines.append(txt)
        elif child.name in ("ul", "ol"):
            for i, li in enumerate(child.find_all("li", recursive=False), 1):
                prefix = f"{i}." if child.name == "ol" else "-"
                lines.append(f"{prefix} {inline(li).strip()}")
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
    soup = BeautifulSoup((SRC / lang / "index.html").read_text(encoding="utf-8"), "html.parser")
    root = soup.select_one(".slides")
    slides = []
    for top in root.find_all("section", recursive=False):
        for sec in leaves(top):
            content = block(sec)
            if content:
                slides.append(content)
    # Erste Folie durch ein sauberes Cover ersetzen
    if slides and not slides[0].lstrip().startswith("#"):
        slides[0] = "# lernOS\n\n*Keep Calm & Learn On*"
    front = f'''---
theme: default
title: "{title}"
info: |
  lernOS Präsentation ({lang.upper()})
class: text-center
highlighter: shiki
transition: slide-left
mdc: true
colorSchema: light
---

'''
    (OUT / lang).mkdir(parents=True, exist_ok=True)
    (OUT / lang / "slides.md").write_text(front + "\n\n---\n\n".join(slides) + "\n", encoding="utf-8")
    print(lang, len(slides), "Folien")

if __name__ == "__main__":
    convert("de", "lernOS in a Nutshell (DE)")
    convert("en", "lernOS in a Nutshell (EN)")
