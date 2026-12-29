#!/usr/bin/env python3
"""OpuAs quickstart: fetch the live feed and print a one-line summary.

Usage:
    OPUAS_API_KEY=your_key python3 examples/quickstart.py

Get a free API key (1,000 requests/day forever, no card; optional 7-day evaluation trial at 5,000/day) at https://opuas.kaimoweb.cloud/go/github
"""
import json
import os
import sys
import urllib.request

API_KEY = os.environ.get("OPUAS_API_KEY", "")
if not API_KEY:
    sys.exit("Set OPUAS_API_KEY first (free API key, 1,000 requests/day, no card: https://opuas.kaimoweb.cloud/go/github)")

req = urllib.request.Request(
    "https://opuas.kaimoweb.cloud/api/v1/matches/live-feed",
    headers={"X-API-Key": API_KEY, "User-Agent": "opuas-quickstart"},
)
with urllib.request.urlopen(req) as resp:
    data = json.load(resp)

matches = data.get("matches") or []
print(f"{len(matches)} matches in the feed")
for m in matches[:5]:
    teams = m.get("teams") or {}
    home = (teams.get("home") or {}).get("name", "?")
    away = (teams.get("away") or {}).get("name", "?")
    print(f"  {home} vs {away} | {m.get('start_time')} | {m.get('league')}")
