#!/usr/bin/env python3
"""Look up MTG cards by name using cached Scryfall data.

Usage:
    python3 lookup_card.py "Card Name" ["Other Card" ...]
    python3 lookup_card.py --list-sets        # show what's cached
    python3 lookup_card.py --names <file>     # one card name per line

Reads from ~/.cache/mtg-deckbuilder/sets/. Falls back to Scryfall fuzzy
named-lookup for cards not in any cached set. Names are case-insensitive
and match either the full card name or one face of a split / adventure card.

Output format (one card per block, separated by blank lines):
    NAME | MANA | TYPE | P/T
        oracle text (newlines replaced by " | ")
"""
import glob
import json
import os
import subprocess
import sys
import time

CACHE_DIR = os.path.expanduser("~/.cache/mtg-deckbuilder/sets")


def load_all_cached():
    """Load all cached sets into a name → card map (lowercase keys)."""
    by_name = {}
    for path in glob.glob(os.path.join(CACHE_DIR, "*.json")):
        try:
            with open(path) as f:
                cards = json.load(f)
        except Exception:
            continue
        for c in cards:
            name = c.get("name", "").lower()
            if name and name not in by_name:
                by_name[name] = c
            for face in c.get("card_faces", []) or []:
                fname = face.get("name", "").lower()
                if fname and fname not in by_name:
                    by_name[fname] = c
    return by_name


def fetch_named_fallback(name):
    """API fallback for names not in cache."""
    name_enc = name.replace(" ", "+").replace(",", "")
    url = f"https://api.scryfall.com/cards/named?fuzzy={name_enc}"
    try:
        result = subprocess.run(
            ["curl", "-fsSL", url],
            capture_output=True, text=True, check=True,
        )
        return json.loads(result.stdout)
    except Exception:
        return None


def format_card(c):
    """Multi-line summary, one block per face for multi-face cards."""
    multi_face = c.get("layout") in ("split", "adventure", "transform", "modal_dfc")
    lines = []
    if "card_faces" in c and multi_face:
        for f in c["card_faces"]:
            pt = f" {f.get('power', '')}/{f.get('toughness', '')}" if f.get("power") else ""
            lines.append(f"  {f.get('name','')} | {f.get('mana_cost','')} | {f.get('type_line','')}{pt}")
            if f.get("oracle_text"):
                lines.append(f"    {f['oracle_text'].replace(chr(10), ' | ')}")
    else:
        pt = f" {c.get('power', '')}/{c.get('toughness', '')}" if c.get("power") else ""
        lines.append(f"  {c.get('name','')} | {c.get('mana_cost','')} | {c.get('type_line','')}{pt}")
        if c.get("oracle_text"):
            lines.append(f"    {c['oracle_text'].replace(chr(10), ' | ')}")
    return "\n".join(lines)


def list_sets():
    paths = sorted(glob.glob(os.path.join(CACHE_DIR, "*.json")))
    if not paths:
        print("(no sets cached yet — run parse_collection.py first)", file=sys.stderr)
        return
    for path in paths:
        code = os.path.basename(path).replace(".json", "")
        with open(path) as f:
            cards = json.load(f)
        age_h = (time.time() - os.path.getmtime(path)) / 3600
        print(f"  {code}: {len(cards)} cards, age {age_h:.1f}h")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__, file=sys.stderr)
        sys.exit(1)
    if args[0] == "--list-sets":
        list_sets()
        return

    if args[0] == "--names":
        with open(args[1]) as f:
            names = [line.strip() for line in f if line.strip()]
    else:
        names = args

    cache = load_all_cached()
    cache_size = len(cache)
    if cache_size:
        print(f"(cache: {cache_size} unique names indexed)", file=sys.stderr)

    for name in names:
        card = cache.get(name.lower())
        source = "cache"
        if card is None:
            card = fetch_named_fallback(name)
            source = "scryfall-api"
        if card is None:
            print(f"=== {name} === [NOT FOUND]\n")
            continue
        print(f"=== {name} === [{source}]")
        print(format_card(card))
        print()


if __name__ == "__main__":
    main()
