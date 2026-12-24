from __future__ import annotations
import subprocess
import sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent

def run(script: str):
    result = subprocess.run([sys.executable, f"scripts/{script}"], cwd=ROOT, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr

def test_termine_und_ics():
    run("build_events.py")
    ics = (ROOT / "docs" / "events" / "lernos.ics").read_text(encoding="utf-8")
    assert "BEGIN:VCALENDAR" in ics
    assert "UID:loscon27@lernos.org" in ics
    assert (ROOT / "docs" / "events" / "loscon27.md").is_file()
    for slug in ("lernos-meetup", "lernos-convention", "community"):
        assert (ROOT / "docs" / "events" / "kategorie" / f"{slug}.md").is_file()

def test_blog_daten_und_feed():
    run("build_blog.py")
    posts = yaml.safe_load((ROOT / "_data" / "blog_aktuell.yml").read_text(encoding="utf-8"))
    assert 3 <= len(posts) <= 5
    assert all(p["url"].startswith("blog/") for p in posts)
    feed = (ROOT / "docs" / "feed.xml").read_text(encoding="utf-8")
    assert "<rss" in feed and "<item>" in feed

def test_leitfaeden_und_navigation():
    data = yaml.safe_load((ROOT / "_data" / "leitfaeden.yml").read_text(encoding="utf-8"))
    assert len(data) >= 6
    cfg = (ROOT / "zensical.toml").read_text(encoding="utf-8")
    assert 'lernOS Convention' in cfg
