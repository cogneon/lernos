#!/usr/bin/env python3
"""Erzeugt Termin-Daten, Kategorieseiten und ICS-Feed aus docs/event/*.md.

Vorbild: cogneon-de/scripts/build_data.py. Nach Aenderungen an Terminen ausfuehren:
    python3 scripts/build_events.py
"""
from __future__ import annotations
import datetime as dt
import json
import re
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
EVENTS = DOCS / "event"
OUT_EVENTS = DOCS / "events"
OUT_CAT = OUT_EVENTS / "kategorie"
SITE_URL = "https://lernos.org/"
MONATE = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
MONATE_LANG = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]

def frontmatter(path: Path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    _, meta, body = text.split("---", 2)
    return yaml.safe_load(meta) or {}, body.lstrip("\n")

def as_datetime(value):
    if isinstance(value, dt.datetime):
        return value.replace(tzinfo=None)
    if isinstance(value, dt.date):
        return dt.datetime.combine(value, dt.time())
    for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(str(value), fmt)
        except ValueError:
            pass
    return None

def tag(d: dt.datetime) -> str:
    return f"{d.day}. {MONATE_LANG[d.month - 1]} {d.year}"

def datum_spanne(a, b):
    return tag(a) if a.date() == b.date() else f"{tag(a)} - {tag(b)}"

def zeitraum(a, b, ganztags=False):
    if ganztags:
        return datum_spanne(a, b)
    if a.date() == b.date():
        return f"{tag(a)}, {a:%H:%M} - {b:%H:%M} Uhr"
    return f"{tag(a)}, {a:%H:%M} Uhr - {tag(b)}, {b:%H:%M} Uhr"

def slugify(name: str) -> str:
    s = name.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def excerpt(body: str, length=180) -> str:
    text = re.sub(r"^#.*$", "", body, flags=re.M)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`>#-]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= length else text[: length - 1].rsplit(" ", 1)[0] + "…"
def load_slugs():
    path = ROOT / "inhalte" / "termin-kategorien.yml"
    if path.exists():
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        return {str(k): str(v) for k, v in data.items()}
    return {}

def all_events():
    fixed = load_slugs()
    known = {}
    items = []
    def event_paths():
        return sorted(list(EVENTS.glob("*.md")) + [p for p in (DOCS / "events").glob("*.md") if p.name != "index.md"])
    for path in event_paths():
        meta, body = frontmatter(path)
        for name, slug in zip(meta.get("kategorien") or [], meta.get("kategorie_slugs") or []):
            known.setdefault(str(name), str(slug))
    for path in event_paths():
        meta, body = frontmatter(path)
        start = as_datetime(meta.get("beginn"))
        if not start or not meta.get("title"):
            continue
        end = as_datetime(meta.get("ende")) or start
        cats = []
        for i, name in enumerate(meta.get("kategorien") or []):
            slugs = meta.get("kategorie_slugs") or []
            slug = str(slugs[i]) if i < len(slugs) and slugs[i] else fixed.get(str(name)) or known.get(str(name)) or slugify(str(name))
            cats.append((str(name), slug))
        ort = meta.get("ort") or {}
        bild = str(meta.get("bild") or "")
        rel = path.relative_to(DOCS)
        url = f"{rel.parent.as_posix()}/{path.stem}/"
        items.append({
            "titel": str(meta["title"]), "slug": path.stem, "url": url,
            "beginn": start, "ende": end, "ganztags": bool(meta.get("ganztags")),
            "datum": datum_spanne(start, end), "zeitraum": zeitraum(start, end, bool(meta.get("ganztags"))),
            "ort": "Online" if meta.get("online") and not ort else str(ort.get("name") or ""),
            "adresse": str(ort.get("adresse") or ""),
            "kategorien": cats, "anmeldung": str(meta.get("anmeldung") or ""),
            "online": bool(meta.get("online")),
            "hybrid": bool(meta.get("online")) and bool(ort.get("name")),
            "bild": bild if (DOCS / bild).is_file() else "", "bild_alt": str(meta.get("bild_alt") or ""),
            "auszug": excerpt(body), "save_the_date": bool(meta.get("save_the_date")),
        })
    items.sort(key=lambda e: e["beginn"])
    return items

def ics_text(value: str) -> str:
    return value.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")

def ics_fold(line: str) -> str:
    out, current = [], ""
    for ch in line:
        if len((current + ch).encode("utf-8")) > 74:
            out.append(current)
            current = " "
        current += ch
    return "\r\n".join(out + [current])

def build_ics(events, site_url, stamp):
    from zoneinfo import ZoneInfo
    berlin, utc = ZoneInfo("Europe/Berlin"), ZoneInfo("UTC")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//lernOS//lernos.org//DE",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:lernOS Termine",
             "X-WR-TIMEZONE:Europe/Berlin", "REFRESH-INTERVAL;VALUE=DURATION:P1D", "X-PUBLISHED-TTL:P1D"]
    for e in events:
        lines += ["BEGIN:VEVENT", f"UID:{e['slug']}@lernos.org", f"DTSTAMP:{stamp:%Y%m%dT%H%M%SZ}"]
        if e["ganztags"]:
            lines += [f"DTSTART;VALUE=DATE:{e['beginn']:%Y%m%d}",
                      f"DTEND;VALUE=DATE:{e['ende'].date() + dt.timedelta(days=1):%Y%m%d}"]
        else:
            for key, moment in (("DTSTART", e["beginn"]), ("DTEND", e["ende"])):
                lines.append(f"{key}:{moment.replace(tzinfo=berlin).astimezone(utc):%Y%m%dT%H%M%SZ}")
        if e["save_the_date"]:
            lines.append("STATUS:TENTATIVE")
        lines.append("SUMMARY:" + ics_text(("Save the Date: " if e["save_the_date"] else "") + e["titel"]))
        place = ", ".join(x for x in (e["ort"], e["adresse"]) if x)
        if place:
            lines.append("LOCATION:" + ics_text(place))
        if e["kategorien"]:
            lines.append("CATEGORIES:" + ics_text(",".join(n for n, _ in e["kategorien"])))
        lines += [f"URL:{site_url}{e['url']}", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(ics_fold(l) for l in lines) + "\r\n"
def event_jsonld(e, site_url):
    from zoneinfo import ZoneInfo
    berlin = ZoneInfo("Europe/Berlin")
    moment = lambda d: d.date().isoformat() if e["ganztags"] else d.replace(tzinfo=berlin).isoformat()
    data = {"@context": "https://schema.org", "@type": "Event", "name": e["titel"],
            "startDate": moment(e["beginn"]), "endDate": moment(e["ende"]),
            "url": site_url + e["url"], "eventStatus": "https://schema.org/EventScheduled",
            "organizer": {"@type": "Organization", "name": "lernOS Community", "url": "https://lernos.org/"}}
    place = {"@type": "Place", "name": e["ort"], **({"address": e["adresse"]} if e["adresse"] else {})}
    virtual = {"@type": "VirtualLocation", "url": site_url + e["url"]}
    if e["online"] and e["ort"] and e["ort"] != "Online":
        data["eventAttendanceMode"] = "https://schema.org/MixedEventAttendanceMode"; data["location"] = [place, virtual]
    elif e["online"] or e["ort"] == "Online":
        data["eventAttendanceMode"] = "https://schema.org/OnlineEventAttendanceMode"; data["location"] = virtual
    elif e["ort"]:
        data["eventAttendanceMode"] = "https://schema.org/OfflineEventAttendanceMode"; data["location"] = place
    if e["anmeldung"]:
        data["offers"] = {"@type": "Offer", "url": e["anmeldung"]}
    return data

def kachel_tag(e):
    a, b = e["beginn"].date(), e["ende"].date()
    if b > a and (a.year, a.month) == (b.year, b.month):
        return f"{a:%d}-{b:%d}"
    return f"{a:%d}"

def build(today=None):
    today = today or dt.date.today()
    events = all_events()
    kurz = lambda e: {"titel": e["titel"], "zeitraum": e["zeitraum"], "datum": e["datum"], "ort": e["ort"],
                      "url": e["url"], **({"save_the_date": True} if e["save_the_date"] else {}),
                      **({"hybrid": True} if e["hybrid"] else {})}
    lang = lambda e: {**kurz(e), "bild": e["bild"], "bild_alt": e["bild_alt"], "auszug": e["auszug"],
                      "tag": kachel_tag(e), "monat": f"{MONATE[e['beginn'].month - 1]} {e['beginn']:%Y}"}
    kommend = [e for e in events if e["ende"].date() >= today]
    vergangen = [e for e in reversed(events) if e["ende"].date() < today]
    archiv = []
    for e in vergangen:
        if not archiv or archiv[-1]["jahr"] != e["beginn"].year:
            archiv.append({"jahr": e["beginn"].year, "termine": []})
        archiv[-1]["termine"].append(kurz(e))
    kategorien = {}
    for e in events:
        for name, slug in e["kategorien"]:
            kategorien.setdefault(slug, {"titel": name, "termine": []})["termine"].append(e)
    OUT_CAT.mkdir(parents=True, exist_ok=True)
    for old in OUT_CAT.glob("*.md"):
        old.unlink()
    for slug, cat in kategorien.items():
        meta = {"title": cat["titel"], "description": f"Termine: {cat['titel']}", "template": "termine.html",
                "kommend": [{**lang(e), "url": "../../../" + e["url"]} for e in cat["termine"] if e["ende"].date() >= today],
                "vergangen": [{**kurz(e), "url": "../../../" + e["url"]} for e in reversed(cat["termine"]) if e["ende"].date() < today]}
        (OUT_CAT / f"{slug}.md").write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=1000) + "---\n", encoding="utf-8")
    stamp = dt.datetime.combine(today, dt.time())
    (OUT_EVENTS / "lernos.ics").write_text(build_ics(events, SITE_URL, stamp), encoding="utf-8", newline="")
    daten = {"kommend": [lang(e) for e in kommend], "archiv": archiv,
             "zeiten": {e["url"]: e["zeitraum"] for e in events},
             "kategorien_je_termin": {e["url"]: [list(k) for k in e["kategorien"]] for e in events},
             "kommend_je_kategorie": {s: [lang(e) for e in c["termine"] if e["ende"].date() >= today] for s, c in kategorien.items()},
             "anmeldung": {e["url"]: e["anmeldung"] for e in events if e["anmeldung"] and e["ende"].date() >= today},
             "schema": {e["url"]: event_jsonld(e, SITE_URL) for e in events},
             "kategorien": [{"titel": c["titel"], "url": f"events/kategorie/{s}/", "anzahl": len(c["termine"])}
                            for s, c in sorted(kategorien.items(), key=lambda kv: kv[1]["titel"].lower())]}
    (ROOT / "overrides" / "partials" / "termine-daten.html").write_text(
        "{#- Erzeugt von scripts/build_events.py - nicht von Hand ändern. -#}\n{% set termine = " + json.dumps(daten, ensure_ascii=False) + " %}\n", encoding="utf-8")
    print(f"{len(events)} Termine, {len(kommend)} kommend, {len(kategorien)} Kategorien, ICS geschrieben")

if __name__ == "__main__":
    build()
