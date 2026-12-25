#!/usr/bin/env python3
"""Schreibt Blog-Daten, die letzten Beiträge und den RSS-Feed."""
from __future__ import annotations
import datetime as dt
import json
import re
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape
import yaml

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "docs" / "blog" / "posts"
OUT = ROOT / "_data" / "blog_aktuell.yml"
PARTIAL = ROOT / "overrides" / "partials" / "blog-daten.html"

def frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    _, meta, body = text.split("---", 2)
    return yaml.safe_load(meta) or {}, body.lstrip("\n")

def as_date(v):
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    try:
        return dt.datetime.strptime(str(v)[:10], "%Y-%m-%d").date()
    except ValueError:
        return None

def slugify(title: str) -> str:
    s = title.strip().lower().replace("–", "-").replace("—", "-")
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^\w\-]", "", s, flags=re.UNICODE)
    return s.strip("-")

def excerpt(body: str) -> str:
    text = body.split("<!-- more -->")[0]
    text = re.sub(r"^#.*$", "", text, flags=re.M)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[*_`>#-]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= 200 else text[:199].rsplit(" ", 1)[0] + "…"

def first_image(body: str) -> str:
    m = re.search(r"!\[[^\]]*\]\(([^)\s]+)", body) or re.search(r'<img[^>]+src="([^"]+)"', body)
    if not m:
        return ""
    img = m.group(1)
    if img.startswith("./images/"):
        img = "blog/images/" + img[len("./images/"):]
    elif img.startswith("images/"):
        img = "blog/images/" + img[len("images/"):]
    elif img.startswith("/blog/images/"):
        img = img[1:]
    return img

posts = []
for path in sorted(POSTS.glob("*.md")):
    meta, body = frontmatter(path)
    if meta.get("draft") is True:
        continue
    raw_date = meta.get("date")
    if isinstance(raw_date, dict):
        raw_date = raw_date.get("created") or raw_date.get("updated")
    date = as_date(raw_date) or as_date(path.name[:10])
    if not date:
        continue
    m = re.search(r"^#\s+(.+)$", body, flags=re.M)
    title = str(m.group(1)).strip() if m else str(meta.get("title") or path.stem)
    cats = meta.get("categories") or []
    posts.append({
        "date": date, "datum": date.strftime("%d.%m.%Y"), "titel": title,
        "url": f"blog/{date:%Y/%m/%d}/{slugify(title)}/",
        "kategorie": str(cats[0]) if cats else "",
        "auszug": excerpt(body), "bild": first_image(body),
    })

posts.sort(key=lambda p: (p["date"], p["url"]), reverse=True)
latest = [{k: p[k] for k in ("datum", "titel", "url")} for p in posts[:5]]
OUT.write_text(yaml.safe_dump(latest, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")

neueste = [{k: p[k] for k in ("titel", "datum", "url", "kategorie", "auszug", "bild")} for p in posts[:9]]
archiv = []
for p in posts:
    if not archiv or archiv[-1]["jahr"] != p["date"].year:
        archiv.append({"jahr": p["date"].year, "beitraege": []})
    archiv[-1]["beitraege"].append({"titel": p["titel"], "datum": p["datum"], "url": p["url"]})
blog = {"neueste": neueste, "archiv": archiv}
PARTIAL.write_text(
    "{#- Erzeugt von scripts/build_blog.py - nicht von Hand ändern. -#}\n"
    "{% set blog = " + json.dumps(blog, ensure_ascii=False) + " %}\n", encoding="utf-8")

items = []
for p in posts[:30]:
    pub = dt.datetime.combine(p["date"], dt.time(6, 0), tzinfo=dt.timezone.utc)
    link = "https://lernos.org/" + p["url"]
    items.append(
        "    <item>\n"
        f"      <title>{escape(p['titel'])}</title>\n"
        f"      <link>{escape(link)}</link>\n"
        f"      <guid isPermaLink=\"true\">{escape(link)}</guid>\n"
        f"      <pubDate>{format_datetime(pub)}</pubDate>\n"
        "    </item>"
    )
feed = (
    '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0">\n  <channel>\n'
    '    <title>lernOS Blog</title>\n    <link>https://lernos.org/blog/</link>\n'
    '    <description>Aktuelles aus der lernOS Community</description>\n    <language>de</language>\n'
    + "\n".join(items) + "\n  </channel>\n</rss>\n"
)
(ROOT / "docs" / "feed.xml").write_text(feed, encoding="utf-8")
print(f"{len(latest)} Beiträge, {len(neueste)} Karten, {len(archiv)} Archivjahre, RSS-Feed geschrieben")
