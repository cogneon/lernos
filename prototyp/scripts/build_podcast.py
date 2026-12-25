#!/usr/bin/env python3
"""Holt den Podcast-Feed und schreibt die neuesten Folgen für die Startseite."""
from __future__ import annotations
import json
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from email.utils import parsedate_to_datetime
from pathlib import Path
from zoneinfo import ZoneInfo
import yaml

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / "inhalte" / "podcast.yml"
TARGET = ROOT / "overrides" / "partials" / "podcast-daten.html"
PLATTFORM_NAMEN = {"castopod": "Castopod", "apple": "Apple Podcasts", "spotify": "Spotify", "fyyd": "fyyd"}

def podcast_dauer(wert: str) -> int:
    teile = [int(t) for t in str(wert or "0").strip().split(":") if t.strip().isdigit()]
    sekunden = 0
    for t in teile:
        sekunden = sekunden * 60 + t
    return round(sekunden / 60)

def build_podcast(feed_text: str) -> dict:
    cfg = yaml.safe_load(CFG.read_text(encoding="utf-8")) or {}
    kanal = ET.fromstring(feed_text.encode("utf-8")).find("channel")
    ns_itunes = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"
    ids = {}
    for el in kanal:
        if el.tag.endswith("}id") and el.get("platform"):
            ids[el.get("platform").lower()] = (el.get("url") or (el.text or "").strip()).split("?")[0]
    ids.setdefault("castopod", (kanal.findtext("link") or "").strip())
    folgen = []
    for item in kanal.findall("item"):
        link = (item.findtext("link") or "").strip()
        try:
            datum = parsedate_to_datetime(item.findtext("pubDate") or "").astimezone(ZoneInfo("Europe/Berlin"))
        except (TypeError, ValueError):
            continue
        folgen.append({
            "titel": (item.findtext("title") or "").strip(), "url": link,
            "datum": f"{datum:%d.%m.%Y}", "_sort": datum,
            "nummer": (item.findtext(f"{ns_itunes}episode") or "").strip(),
            "minuten": podcast_dauer(item.findtext(f"{ns_itunes}duration")),
        })
    folgen.sort(key=lambda f: f["_sort"], reverse=True)
    anzahl = max(int(cfg.get("anzahl") or 5), 0)
    plattformen = []
    for eintrag in cfg.get("plattformen") or ["castopod", "apple", "spotify"]:
        e = {"id": eintrag} if isinstance(eintrag, str) else dict(eintrag)
        key = str(e.get("id") or "").lower()
        url = e.get("url") or ids.get(key)
        if url:
            plattformen.append({"name": e.get("name") or PLATTFORM_NAMEN.get(key, key), "url": url, "logo": e.get("logo") or ""})
    return {
        "titel": cfg.get("titel") or (kanal.findtext("title") or "").strip(),
        "text": cfg.get("text") or "", "bild": cfg.get("bild") or "", "bild_alt": cfg.get("bild_alt") or "",
        "feed": cfg.get("feed") or "", "plattformen": plattformen,
        "folgen": [{k: v for k, v in f.items() if k != "_sort"} for f in folgen[:anzahl]],
    }

def main(feed_file: str | None = None) -> None:
    try:
        if feed_file:
            text = Path(feed_file).read_text(encoding="utf-8")
        else:
            import requests
            cfg = yaml.safe_load(CFG.read_text(encoding="utf-8")) or {}
            antwort = requests.get(cfg["feed"], timeout=20, headers={"User-Agent": "lernos-website-build/1.0"})
            antwort.raise_for_status()
            text = antwort.text
        podcast = build_podcast(text)
    except Exception as fehler:
        print(f"Warnung: Podcast-Feed nicht gelesen ({fehler}); letzter Stand bleibt.", file=sys.stderr)
        if not TARGET.exists():
            TARGET.write_text("{% set podcast = none %}\n", encoding="utf-8")
        return
    TARGET.write_text(
        "{#- Erzeugt von scripts/build_podcast.py - nicht von Hand ändern. -#}\n"
        "{% set podcast = " + json.dumps(podcast, ensure_ascii=False) + " %}\n", encoding="utf-8")
    print(f"Podcast: {len(podcast['folgen'])} Folgen geschrieben")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
