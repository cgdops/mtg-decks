# Deckbuilding Knowledge

A running notebook of lessons learned while building decks from this collection.
Append new entries with date + deck context. Keep entries short — one paragraph
of the *why*, not a play-by-play.

---

## Process lessons

### Verify collection counts against the source file before committing a list
The user's collection text file is the source of truth, not the parsed
`collection.txt`. When the user says "I only have N copies of X," edit
`context/lorwyn.txt` (or equivalent) and re-run `parse_collection.py` so
state stays synced across sessions. Don't fix the deck without fixing the source.

### Singleton "engine" cards are usually wishful thinking in 60-card Constructed
A 1-of in a 60 shows up in the opening 7 only ~12% of the time, and ~17% by
turn 4. If the deck's strategy text frames a 1-of as "THE death payoff" or
"the engine," the deck is lying about its plan. Either:
  (a) own multiple copies and run them, or
  (b) reframe the deck — the singleton is upside, the wincon is something else.
Don't write strategy docs around cards that won't show up most games.

### Pick a lane: aggro OR midrange, not both
Decks that try to do both end up with slow ramp pieces (mana rocks, expensive
equipment) AND singleton engine pieces AND a beatdown curve, and none of the
three work. When a deck feels "underwhelming," it's almost always because it's
hedging. Cut to the strongest available identity and commit. The Lorwyn BR
v1.x → v2 pivot is the canonical example here — going from "hedged Aristocrats"
to "lean aggro" added 3 Chaos Spewer + 2 Reckless Ransacking and felt like a
different (better) deck.

### Re-examine your own cuts
If you cut a card calling it "redundant" but the user owns 3-4 copies of it
and it has best-in-pool stats (e.g., 5/4 for 3 mana with upside-only downside),
trust the multiplicity over the curve-shape worry. The pool's depth tells you
what the deck wants to be.

---

## Set: Eclipse / Lorwyn Eclipsed (ECL)

### Mechanics quick reference
- **Blight N**: put N -1/-1 counters on a creature *you* control. Optional cost
  on many spells where it's strict upside in token-aristocrat shells.
- **Changeling**: this card is every creature type. Stalactite Dagger / Firdoch
  Core / Foraging Wickermaw / Prideful Feastling all count as Goblins / Elves /
  Kithkin / etc. for tribal payoffs.
- **Vivid**: spells cost {1} less per color among your permanents. Shines in
  5-color but collapses to ~0-1 discount in 2-color decks. Don't overrate.
- **Eclipsed Realms**: choose a tribe. Taps for {C} always, OR for any color
  spent only on chosen-tribe spells. Functions as a tribal Command Tower.
- **Behold X**: alt-cost where you reveal/show a creature of the named type
  from hand or board to skip the {2} surcharge.

### Archetype weights in this collection (as of 2026-05)
- **BR Boggart Blight aggro** — deepest pool. 4 Elder Auntie, 3 Chaos Spewer,
  4 Stalactite Dagger, 4 Blight Rot, 5 Blight Rot total, 4 Blighted Blackthorn.
  Strong 4-of density across creatures + removal + tokens.
- **GW Kithkin tokens** — strong shell, but key Kithkin "lord" payoffs
  (Mistmeadow Council, Thoughtweft Imbuer, Timid Shieldbearer) are 1-ofs.
- **BG Elf graveyard** — solid grindy build but most Elves are singletons.
  Cannibalizes BR removal (5 Blight Rot, 3 Embrace) shared with deck #1.
- **WU Merfolk / UR Elementals** — too many singletons to build a 60.

### Cards that are deceptively strong here
- **Chaos Spewer** {2}{B/R} 5/4 — most undercosted body in the set. The blight 2
  ETB cost is upside in any token deck. Always max copies.
- **Blighted Blackthorn** {4}{B} 3/7 — attack/ETB blight 2 + draw a card +
  lose 1. Card-advantage engine that also walls flying. Slow at 5 mana but
  worth 3-4 copies in midrange shells; SB-only in pure aggro.
- **Reckless Ransacking** {1}{R} — +3/+2 + Treasure. Combat trick AND ramp.
  Two roles in one card. Underrated.
- **Grub, Storied Matriarch** — the Goblin recursion engine. Easy to forget
  because the front face looks modest, but ETB-recur every cast/transform is
  the kind of effect aggro decks rarely get.

### Cards that look good but underdeliver
- **Firdoch Core** — {3} mana rock in an aggressive deck = wasted turn 3.
  Fine in 5-color Vivid shells, trap elsewhere.
- **Barbed Bloodletter** — flash equipment that's a 2-MV combat trick, not a
  creature. Three copies clogs a deck with mostly-conditional removal.
- **Iron-Shield Elf** — 3/1 for {1B} reads aggressive, but Elf typing means it
  doesn't trigger Goblin death payoffs (Cursecrafter, Mischief, Boneclub
  Berserker pump). Synergy loss > stat efficiency.

---

## Deck-specific notes

### Lorwyn BR Goblin Blight Aggro (decks/lorwyn_01_boggart_blight.txt)
- Current version: v2.1 (lean aggro, engine pieces in SB)
- Win plan: combat damage from Elder Auntie tokens + Stalactite Dagger pump +
  Chaos Spewer 5/4s + Boneclub finisher + Blight Rot face-equivalent.
- The Aristocrats engine (Cursecrafter / Mischief / Tarfire) is SB-only because
  the user owns only 1-2 copies of each. SB in vs slow matchups where time to
  assemble it.
- Upgrade priority #1: trade for 3 more Cursecrafter + 1 more Mischief +
  1 more Tarfire to convert the deck back to a real Aristocrats build.

---

## Open questions
- Is Lorwyn Eclipsed's actual format meta known yet, or are we tuning blind?
  (Affects sideboard weighting heavily.)
- Are there any singleton legendaries the user values for flavor reasons that
  should override pure deckbuilding logic?
