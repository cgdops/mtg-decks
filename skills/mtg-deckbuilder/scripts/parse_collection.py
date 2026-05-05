#!/usr/bin/env python3
"""Parse an MTG collection file and categorize cards by color identity.

Usage:
    python3 parse_collection.py <collection.txt> [<set_code> ...] [--refresh]

Collection format (one card per line, blank lines OK):
    QTY CARD_NAME (SET) NUM

Fetches card data from Scryfall (with disk cache at ~/.cache/mtg-deckbuilder/sets/),
joins it with the collection, and writes:

    collection.json - structured per-card data (mana cost, P/T, oracle text,
                      color identity, rarity, type line)
    collection.txt  - human-readable summary grouped by color identity,
                      sorted within each group by mana value then name

Cards that can't be matched to a Scryfall row (often promos / variants) are
listed under MISSING in collection.txt — look them up by name with the
companion lookup_card.py script.

Flags:
    --refresh    Force refetch of all sets, ignoring cache TTL.
"""
import json
import os
import re
import subprocess
import sys
import time
from collections import defaultdict

CACHE_DIR = os.path.expanduser("~/.cache/mtg-deckbuilder/sets")
CACHE_TTL_SECONDS = 7 * 24 * 3600  # 7 days; sets rarely change after release


def http_get_json(url):
    """GET a URL and parse as JSON. Uses curl for portable TLS."""
    result = subprocess.run(
        ["curl", "-fsSL", url],
        capture_output=True, text=True, check=True,
    )
    return json.loads(result.stdout)


def fetch_set(code, refresh=False):
    """Fetch all unique cards from a Scryfall set, using a disk cache."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache_path = os.path.join(CACHE_DIR, f"{code}.json")

    if not refresh and os.path.exists(cache_path):
        age = time.time() - os.path.getmtime(cache_path)
        if age < CACHE_TTL_SECONDS:
            with open(cache_path) as f:
                cards_list = json.load(f)
            print(f"  {code}: cached ({len(cards_list)} cards, age {age/3600:.1f}h)",
                  file=sys.stderr)
            return {(c.get("set", "").lower(), c.get("collector_number", "")): c
                    for c in cards_list}

    print(f"  {code}: fetching from Scryfall...", file=sys.stderr)
    cards_list = []
    url = f"https://api.scryfall.com/cards/search?q=e%3A{code}&unique=cards&page=1"
    while url:
        data = http_get_json(url)
        cards_list.extend(data.get("data", []))
        url = data.get("next_page")

    with open(cache_path, "w") as f:
        json.dump(cards_list, f)
    print(f"  {code}: cached {len(cards_list)} cards to {cache_path}", file=sys.stderr)
    return {(c.get("set", "").lower(), c.get("collector_number", "")): c
            for c in cards_list}


def card_summary(c):
    """Flatten a Scryfall card (handles split/adventure/MDFC layouts)."""
    multi_face = c.get("layout") in ("modal_dfc", "split", "adventure", "transform")
    if "card_faces" in c and multi_face:
        faces = c["card_faces"]
        type_line = " // ".join(f.get("type_line", "") for f in faces)
        oracle = " // ".join(f.get("oracle_text", "") for f in faces)
        mana_cost = " // ".join(f.get("mana_cost", "") for f in faces)
    else:
        type_line = c.get("type_line", "")
        oracle = c.get("oracle_text", "")
        mana_cost = c.get("mana_cost", "")
    return {
        "name": c.get("name", ""),
        "type": type_line,
        "mana": mana_cost,
        "cmc": c.get("cmc", 0),
        "ci": "".join(c.get("color_identity", [])),
        "rarity": c.get("rarity", ""),
        "power": c.get("power", ""),
        "toughness": c.get("toughness", ""),
        "oracle": oracle.replace("\n", " | "),
    }


def parse_collection(path):
    """Parse a collection text file. Returns list of {qty, name, set, num}."""
    entries = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            m = re.match(r"^(\d+)\s+(.+?)\s+\(([A-Z]+)\)\s+(\d+[a-z]?)$", line)
            if m:
                entries.append({
                    "qty": int(m.group(1)),
                    "name": m.group(2),
                    "set": m.group(3).lower(),
                    "num": m.group(4),
                })
    return entries


def main():
    args = sys.argv[1:]
    refresh = False
    if "--refresh" in args:
        refresh = True
        args.remove("--refresh")
    if not args:
        print(__doc__, file=sys.stderr)
        sys.exit(1)

    collection_path = args[0]
    forced_sets = [s.lower() for s in args[1:]]

    entries = parse_collection(collection_path)
    set_codes = forced_sets or sorted({e["set"] for e in entries})

    print(f"Resolving {len(set_codes)} set(s): {', '.join(set_codes)}", file=sys.stderr)
    all_cards = {}
    for code in set_codes:
        try:
            all_cards.update(fetch_set(code, refresh=refresh))
        except Exception as e:
            print(f"  warning: failed to fetch set {code}: {e}", file=sys.stderr)
    print(f"Loaded {len(all_cards)} cards total", file=sys.stderr)

    out = []
    for e in entries:
        c = all_cards.get((e["set"], e["num"]))
        if c is None:
            out.append({**e, "missing": True})
        else:
            out.append({**e, **card_summary(c)})

    with open("collection.json", "w") as f:
        json.dump(out, f, indent=2)

    by_ci = defaultdict(list)
    for e in out:
        if e.get("missing"):
            by_ci["MISSING"].append(e)
        else:
            by_ci[e.get("ci") or "C"].append(e)

    print("\n== Color identity counts ==", file=sys.stderr)
    for ci, items in sorted(by_ci.items()):
        total = sum(i["qty"] for i in items)
        print(f"  {ci}: {len(items)} unique, {total} total", file=sys.stderr)

    with open("collection.txt", "w") as f:
        for ci in sorted(by_ci.keys()):
            items = by_ci[ci]
            items.sort(key=lambda x: (x.get("cmc", 0), x.get("name", "")))
            total = sum(i["qty"] for i in items)
            f.write(f"\n=== {ci} ({total} cards, {len(items)} unique) ===\n")
            for e in items:
                if e.get("missing"):
                    f.write(f"  {e['qty']}x {e['name']} [MISSING - not matched in fetched sets]\n")
                    continue
                pt = f" {e['power']}/{e['toughness']}" if e.get("power") else ""
                rarity = e["rarity"][0].upper() if e.get("rarity") else "?"
                f.write(f"  {e['qty']}x [{rarity}] {e['name']} - {e['mana']}{pt} - {e['type']}\n")
                if e.get("oracle"):
                    f.write(f"      {e['oracle'][:300]}\n")
    print("Wrote collection.json and collection.txt", file=sys.stderr)


if __name__ == "__main__":
    main()
