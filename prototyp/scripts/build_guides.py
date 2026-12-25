#!/usr/bin/env python3
"""Holt GitHub-Metadaten (letzte Änderung, Sprachen, Sterne) für die Leitfäden."""
from __future__ import annotations
import datetime as dt
import os
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlparse
import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
GUIDES = ROOT / "_data" / "leitfaeden.yml"
OUT = ROOT / "_data" / "leitfaeden_meta.yml"

def token() -> str:
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    if shutil.which("gh"):
        try:
            return subprocess.check_output(["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL).strip()
        except Exception:
            pass
    return ""

TOKEN = token()
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "lernos-website-build"}
if TOKEN:
    HEADERS["Authorization"] = f"Bearer {TOKEN}"

def api(url: str):
    r = requests.get(url, headers=HEADERS, timeout=15)
    r.raise_for_status()
    return r.json()

def repo_from_link(link: str) -> str:
    u = urlparse(link)
    if u.hostname == "cogneon.github.io":
        parts = [p for p in u.path.split("/") if p]
        if parts:
            return f"cogneon/{parts[0]}"
    return ""

def fmt_date(value: str) -> str:
    try:
        d = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
        return d.strftime("%d.%m.%Y")
    except Exception:
        return ""

guides = yaml.safe_load(GUIDES.read_text(encoding="utf-8")) or []
meta = {}
for g in guides:
    slug = g["slug"]
    repo = repo_from_link(g.get("link", ""))
    fallback = {
        "last_change": "",
        "languages": [x.strip().lower() for x in str(g.get("sprachen", "")).split(",") if x.strip()],
        "stars": 0,
    }
    if not repo:
        meta[slug] = fallback
        continue
    try:
        info = api(f"https://api.github.com/repos/{repo}")
        commits = api(f"https://api.github.com/repos/{repo}/commits?per_page=1")
        contents = api(f"https://api.github.com/repos/{repo}/contents")
        last = commits[0]["commit"]["committer"]["date"] if commits else ""
        langs = [x["name"] for x in contents if x.get("type") == "dir" and x.get("name") in ("de", "en")]
        meta[slug] = {
            "last_change": fmt_date(last) or fallback["last_change"],
            "languages": sorted(langs) or fallback["languages"],
            "stars": int(info.get("stargazers_count", 0)),
        }
        print(f"{slug}: {meta[slug]}")
    except Exception as exc:
        print(f"Warnung: Metadaten für {slug} ({repo}) nicht geladen: {exc}")
        meta[slug] = fallback

OUT.write_text(yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=1000), encoding="utf-8")
print(f"Metadaten für {len(meta)} Leitfäden nach {OUT.relative_to(ROOT)} geschrieben")
