#!/usr/bin/env python3
"""Schreibt die letzten Beiträge aus docs/blog/posts nach _data/blog_aktuell.yml."""
from __future__ import annotations
import datetime as dt
import re
from email.utils import format_datetime
from pathlib import Path
from xml.sax.saxutils import escape
import yaml

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "docs" / "blog" / "posts"
OUT = ROOT / "_data" / "blog_aktuell.yml"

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
    s = title.strip().lower()
    s = s.replace("–", "-").replace("—", "-")
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"[^\w\-]", "", s, flags=re.UNICODE)
    return s.strip("-")

posts = []
for path in sorted(POSTS.glob("*.md")):
    meta, body = frontmatter(path)
    if meta.get("draft") is True:
        continue
    raw_date = meta.get("date")
    if isinstance(raw_date, dict):
        raw_date = raw_date.get("created") or raw_date.get("updated")
    date = as_date(raw_date)
    if not date:
        date = as_date(path.name[:10])
    if not date:
        continue
    m = re.search(r"^#\s+(.+)$", body, flags=re.M)
    title = str(m.group(1)).strip() if m else str(meta.get("title") or path.stem)
    url = f"blog/{date:%Y/%m/%d}/{slugify(title)}/"
    posts.append({"date": date, "datum": date.strftime("%d.%m.%Y"), "titel": title, "url": url})

posts.sort(key=lambda p: (p["date"], p["url"]), reverse=True)
# Eigene Blogartikel des Prototyps im Ordner? Nein: nur die tatsächlich existierenden Posts.
latest = [{k: p[k] for k in ("datum", "titel", "url")} for p in posts[:5]]
OUT.write_text(yaml.safe_dump(latest, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
print(f"{len(latest)} Beiträge nach {OUT.relative_to(ROOT)} geschrieben")

# RSS-Feed fuer Blog-Abos erzeugen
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
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<rss version="2.0">\n  <channel>\n'
    '    <title>lernOS Blog</title>\n'
    '    <link>https://lernos.org/blog/</link>\n'
    '    <description>Aktuelles aus der lernOS Community</description>\n'
    '    <language>de</language>\n'
    + "\n".join(items) + "\n  </channel>\n</rss>\n"
)
(ROOT / "docs" / "feed.xml").write_text(feed, encoding="utf-8")
print("RSS-Feed nach docs/feed.xml geschrieben")
