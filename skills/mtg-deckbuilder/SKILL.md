---
name: mtg-deckbuilder
description: Build Magic: The Gathering decks (40-card Limited and 60-card Constructed) from a user's card collection. Use this skill whenever the user asks you to analyze an MTG / Magic collection, build decks, recommend decklists, suggest archetypes from their card pool, generate sideboard plans, write deck strategy guides, or update an existing deck against their collection. Trigger phrases include "build me a deck", "what decks can I make", "from my collection", "deck recommendations", "limited deck", "constructed deck", "sideboard plan", "research my cards", and any time the user provides a collection file (typically a `.txt` with the format `<qty> <Card Name> (<SET>) <num>`). Trigger even if the user only mentions a card or set by name and a collection file is in the working directory.
---

# MTG Deckbuilder

Workflow for analyzing a user's Magic: The Gathering card collection and producing detailed, playable decks. The user supplies a text-format collection; you research the set, identify archetypes, build decks at the right format size with proper curves, and write each deck up with synergy notes and play guidance.

## High-level process

1. **Parse and categorize** — `python3 scripts/parse_collection.py <path-to-collection.txt>` writes `collection.json` (structured) and `collection.txt` (human-readable, grouped by color identity). Set codes are auto-detected from the file. The script handles split / adventure / MDFC cards (it reads both faces) and reports any rows it couldn't match. Set fetches are cached at `~/.cache/mtg-deckbuilder/sets/<code>.json` for 7 days, so re-runs are ~4× faster than cold runs (1-2s vs 5-7s). Pass `--refresh` to force a re-fetch if you suspect Scryfall has updated.

2. **Identify the set's archetypes by reading the data, not by guessing.** Open `collection.txt` and look at the multicolor card pairs, the charms, and the mechanics named in oracle text. Modern sets usually telegraph 5 archetypes (one per 2-color pair). Confirm via a few named-card lookups if uncertain. Skip this step only if the user names the archetype themselves.

3. **Rank archetypes by collection depth.** A pair is "buildable" when the user has both: (a) enough creatures and removal at the right curve in 2-4 ofs, and (b) at least one rare/mythic that anchors the strategy. The number of true 4-ofs available is a strong signal for Constructed.

4. **Build decks** following format rules in [references/format_rules.md](references/format_rules.md). Limited: no copy cap, ~17 lands. Constructed: 4-of cap, 22-25 lands, 15 sideboard.

5. **Research key cards before finalizing.** For any card whose oracle text or P/T you're not certain of, fetch it. Use `python3 scripts/lookup_card.py "Name 1" "Name 2" ...` — it hits the local cache first (instant) and only falls back to the Scryfall named-fuzzy endpoint for cards in sets that haven't been parsed. Batches of 10-30 names are fine in one call. **This step is non-negotiable for Constructed decks** — 4-of decisions hinge on exact text. Use `--list-sets` to see what's already cached.

6. **Write up each deck** using [references/deck_template.md](references/deck_template.md). Always explain the WHY of synergies, not just the WHAT.

## Why steps 2 and 5 matter most

The biggest mistake is to recommend a card based on its name. Strixhaven's "Royal Treatment" is a green protection spell, not a white one. "Cost of Brilliance" looks like a downside card but is the deck's best refuel when self-targeted. "Old-Growth Educator" is a 4/4 base — the Infusion makes it a 6/6, not a 4/4. Verify before committing.

The second biggest mistake is to assume an archetype before reading the set. Some sets break the standard 2-color pair pattern (e.g., wedges, allied/enemy splits, mechanic-based archetypes that span colors). Read the cards.

## Format quick reference

| Format | Min cards | Copy limit | Lands | Sideboard |
| --- | --- | --- | --- | --- |
| Limited (Sealed/Draft) | 40 | none | ~17 | rest of pool |
| Standard / Pioneer / Modern | 60 | 4 | 22-25 | 15 |
| Commander / EDH | 100 (exact) | 1 (singleton) | 36-40 | none |

Basics (Plains/Island/Swamp/Mountain/Forest/Wastes) are always exempt from the copy cap. The user is assumed to supply basics — list counts, but don't list them as needing acquisition. Include every dual / utility land they own at full count.

See [references/format_rules.md](references/format_rules.md) for land-count heuristics by strategy and sideboarding philosophy.

## Scryfall quick reference

- Set info: `https://api.scryfall.com/sets/<code>`
- All cards in a set: `https://api.scryfall.com/cards/search?q=e:<code>&unique=cards` (paginate via `next_page`)
- Single card: `https://api.scryfall.com/cards/named?fuzzy=<name>` (URL-encode spaces as `+`, drop commas)
- Adventure / split / MDFC cards live in `card_faces`; iterate both faces for full text
- A card's `color_identity` is what matters for deckbuilding — its `colors` field excludes the cost of activated abilities, but `color_identity` includes them

When a card's mana cost includes hybrid (`{2/G}`) or generic-with-Converge (`{5}` referencing colors of mana spent), think carefully about whether the cost can pay multiple colors. Hybrid `2/G` cards can ONLY pay green or generic, not other colors — Converge value collapses to 0-1 in 2-color decks for these.

## Iteration patterns

These come up constantly. Handle them as muscle memory:

- **"I only have N copies of X"** — verify in the collection file, update the deck if needed, and rebalance to keep the deck at its size. When trimming a card, prefer adding back a similar-role card the user has more copies of, rather than restructuring the curve. If the collection file is wrong, fix it too.

- **"Research X for synergies"** — go beyond your prior assumptions. Look up exact P/T and oracle text. Specifically check for: hidden card-advantage modes ("target player" can be self), interactions with the deck's recurring triggers, "prepared" creatures that bundle a free spell cast, Infusion / Converge / Increment / Opus and similar mechanics that benefit from the deck's natural play patterns.

- **"Update for my new collection"** — re-run the parse script, then diff the new card counts against the deck. Cards that gained copies are upgrade candidates; cards that lost copies need backfill.

- **"Make this a real strategy doc"** — expand to the full template: synergies (with stack-ordering notes), mulligan, sideboard plan per archetype, sequencing tips, "notable cards left out and why", and an upgrade path. Mark the version (v2, v3, v3.1) on each revision.

## Sub-agents (delegate research, not design)

Use the `Agent` tool with `subagent_type: "Explore"` for read-only research that would otherwise bloat main context. Two named recipes:

**Card research batch** — trigger when you need oracle text / P/T for **10+ cards** in one pass. Prompt the agent to run `python3 ~/.claude/skills/mtg-deckbuilder/scripts/lookup_card.py "Name" "Name" ...` and return a tight per-card summary (`name | cost | type | P/T | one-line role + non-obvious synergy hooks`). Ask for ~80 lines max and a "surprises" callout at the top. Saves bringing 10+ fat oracle dumps into your context.

**Archetype scout** — trigger after a fresh `parse_collection.py` run when no archetype is named yet. Prompt the agent to read `collection.txt` and return the top 3-5 buildable Constructed archetypes ranked by depth of 4-ofs, with anchor card, one-line strategy, and weakness for each. Cap at 200 words. Saves you scrolling the categorized collection.

**Don't delegate**: the deckbuilding step itself (cascading decisions need single-thread context), sideboard plan design (same), or 1-3 card lookups (call `lookup_card.py` directly — agent overhead isn't worth it).

## Communication notes

The user is doing this for fun. Match the energy: punchy summaries, clickable file paths in markdown links, brief end-of-turn updates ("v3.1 — Teacher's Pest 4 → 3, Pest Mascot 2 → 3"). Don't narrate process. Don't wrap simple updates in big headers. Long-form goes in the deck file; short answers in the chat.
