#!/usr/bin/env python3
"""K League 1 & 2 event data with the OpuAs API.

What is actually covered (2026-12-15): the closing segment of both
divisions -- K League 1: 28 matches (2026-11-01 to 2026-12-06),
K League 2: 31 matches (2026-11-01 to 2026-12-05) -- with full
standings, shot-level xG, event timelines and pass networks.
Predicted lineups / injuries for K League are not populated yet.

Run without a key to inspect one complete match payload (the public
sample rotates across recent finished matches):

    python3 examples/kleague_xg_pass_network.py

Set OPUAS_API_KEY (free API key, 1,000 req/day forever, no card; optional 7-day evaluation trial at 5,000/day:
https://opuas.kaimoweb.cloud/go/github) to also list K League
matches, the KL1 standings, and one match's xG shots + pass network.
"""
import json
import os
import urllib.request

BASE = "https://opuas.kaimoweb.cloud"


def get(path, key=None):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "opuas-example"})
    if key:
        req.add_header("X-API-Key", key)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def count_shots(payload):
    """Best-effort shot count across the shapes the API returns."""
    if isinstance(payload, dict):
        for field in ("shots", "shotmap", "xg_shots"):
            if isinstance(payload.get(field), list):
                return len(payload[field])
        for value in payload.values():
            found = count_shots(value)
            if found:
                return found
    return 0


def main():
    sample = get("/api/sample")
    print("Keyless sample payload keys:", sorted(sample)[:12] if isinstance(sample, dict) else type(sample))
    print("Shots with xG in sample:", count_shots(sample))

    key = os.environ.get("OPUAS_API_KEY")
    if not key:
        print("\nSet OPUAS_API_KEY to list K League 1/2 matches and standings.")
        print("Free API key (1,000 req/day, no card): https://opuas.kaimoweb.cloud/go/github")
        return

    for league in ("KL1", "KL2"):
        matches = get(f"/api/matches?league={league}&limit=5", key)
        rows = matches if isinstance(matches, list) else matches.get("matches", [])
        print(f"\n{league}: {len(rows)} matches returned (limit=5)")
        for row in rows[:5]:
            print(" ", json.dumps(row, ensure_ascii=False)[:160])

    standings = get("/api/v1/fd/leagues/KL1/standings", key)
    print("\nKL1 standings payload keys:",
          sorted(standings)[:12] if isinstance(standings, dict) else type(standings))


if __name__ == "__main__":
    main()
