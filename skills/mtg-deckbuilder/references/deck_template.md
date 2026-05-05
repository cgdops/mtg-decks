# Deck Document Template

Use this structure for any deck writeup beyond a quick recommendation. Adjust depth based on the user's request — a quick "what should I build" reply only needs sections 1-3; "make this a real strategy doc" gets all of them.

## Structure

```
DECK NAME — Archetype (Color)  [version]
==========================================
1-2 sentence identity statement: what the deck does and how the
engines interlock. The reader should know in 10 seconds whether
it's aggro, midrange, control, combo.

====================
MAINBOARD (60 or 40)
====================
Lands (N)
4 Card Name (SET)         -- one-line annotation: cost, P/T, role
...

Creatures (N)
4 Card Name (SET)         -- 2B 3/2, what it does, why it's here
...

Spells (N)
4 Card Name (SET)         -- cost, effect, role
...

(For Limited 40-card: skip the section dividers, single block list.)

====================
SIDEBOARD (15)        [Constructed only]
====================

====================
STRATEGY OVERVIEW
====================
Win conditions in order of likelihood (A through E or so).
Mana budget / curve notes / non-obvious things about the list.
If the deck has functional mana sources beyond lands (e.g., a
creature that taps for mana), call out the effective land count.

====================
KEY SYNERGIES & GAME-WINNING LINES
====================
Numbered list, 5-10 entries. For each:
  - name the interaction in CAPS as a header
  - explain mechanically what triggers what
  - explain WHY it wins games (board state, tempo, card advantage)

Include at least one "stack ordering" tip if any ETB triggers and
check-conditions interact (e.g., Infusion-style "if you gained life
this turn" on a creature whose own ETB grants life — order of
trigger resolution matters).

====================
MULLIGAN GUIDE        [Constructed; optional for Limited]
====================
Snap-keep / Keep on the play / Mulligan
Be specific. "2-3 lands and a 2-drop" not "good curve".

====================
SIDEBOARD GUIDE       [Constructed only]
====================
For each major archetype the deck might face:
  vs ARCHETYPE NAME:
    IN:  +N Card (reason)
    OUT: -N Card (reason)
The IN and OUT counts must balance. Cover at least Aggro / Control
/ Midrange / Combo.

====================
SEQUENCING TIPS (PRO PLAYS)
====================
6-10 short tips. Order of ETB triggers, when to hold combat tricks,
when NOT to play a legendary, when to pump-block, etc. Things a
new pilot would miss.

====================
WHAT CHANGED FROM v(N-1)
====================
Only on revisions. Plus / minus list with brief reasoning.

====================
NOTABLE CARDS LEFT OUT (and why)
====================
Cards from the user's pool that almost made it. Saves them from
asking "why didn't you include X?" later, and explains the
substitutions if the meta shifts.

====================
UPGRADE PATH
====================
Prioritized list, max 6-8 entries. Lead with the highest-impact
swap first: "if you trade for N more copies of X, slot it main
and cut Y."
```

## Style notes

**Card lines** — one-line annotations with mana cost or P/T:
```
4 Last Gasp (SOS)            -- 1B -3/-3, premier early removal
4 Bogwater Lumaret (SOS)     -- 2/2 BG; gain 1 on every creature ETB
```

**Mana costs** — bracketed form `{1}{B}{G}` in headers and references; flat form `1BG` is fine inline. Be consistent within a doc.

**Synergy explanations** — 2-3 lines each, scannable. Always explain the WHY:
- Weak: "Pest Mascot grows when you gain life."
- Right: "Pest Mascot grows by +1/+1 every time you cast a creature, because Lumaret's lifegain trigger fires on every ETB. Stacks with multiple Lumarets — 2 Lumarets out = +2/+2 per creature."

**Sideboard plan format** — keep IN/OUT balanced and specific:
```
vs CONTROL (U/B counters, removal-heavy):
  IN:  +2 Leech Collector (free Bloodletting per turn drains 2 face)
       +1 Send in the Pest (discard + body, 2-for-1)
  OUT: -2 Last Gasp (no targets often)
       -1 Hungry Graffalon (counter-bait)
```

**Versioning** — bump v3 → v3.1 for in-place corrections (count fixes, single card swap), v3 → v4 for strategic pivots. Always note what changed.

## What NOT to write

- Long flavor text or set lore. Save it for the user; the deck doc is reference.
- "ALWAYS do X" / "NEVER do Y" walls of caps. Explain trade-offs instead.
- Markdown tables for decklists — they're harder to copy-paste into deckbuilder apps. Plain text columns are friendlier.
- Sideboard plans without IN/OUT balance — confusing.
- A 200-line doc when the user asked for a recommendation. Match scope to ask.
