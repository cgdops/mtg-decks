# MTG Format Rules Reference

## Deck construction limits

| Format | Min main | Max main | 4-of cap | Sideboard |
| --- | --- | --- | --- | --- |
| Limited (Sealed/Draft) | 40 | unlimited | no | rest of pool |
| Standard | 60 | unlimited | yes | 15 |
| Pioneer | 60 | unlimited | yes | 15 |
| Modern | 60 | unlimited | yes | 15 |
| Legacy | 60 | unlimited | yes | 15 |
| Vintage | 60 | unlimited | yes (with restricted list of 1-ofs) | 15 |
| Commander / EDH | 100 | 100 (exact) | 1 (singleton) | 0 |
| Brawl | 60 | 60 (exact) | 1 (singleton) | 0 |
| Pauper | 60 | unlimited | yes (commons only) | 15 |

Basics (Plains / Island / Swamp / Mountain / Forest / Wastes) are always exempt from the copy cap. Commander has its own basic-snow-land rules but otherwise follows the same exemption.

## Land counts (rules of thumb)

| Strategy | Lands | Notes |
| --- | --- | --- |
| Limited 40 — aggro | 16 | only with cheap curve and few 4+ drops |
| Limited 40 — default | 17 | the safe choice for most builds |
| Limited 40 — ramp / 6+ drops | 18 | when you genuinely need to hit 6 mana |
| Constructed aggro | 20-22 | sometimes 19 with cheap MDFCs / cantrips |
| Constructed midrange | 23-25 | 24 is the default |
| Constructed control | 25-27 | go higher with utility lands |
| Constructed ramp | 26-30 | counts ramp spells as effective lands |
| Commander | 36-40 | 37 is a common starting point |

A creature that taps for mana counts as ~0.7 of a land — present in the mana pool only after ETB and only on subsequent turns. Account for it when you trim.

## Mana base notes

For 2-color decks, aim for **12-14 sources of each color** (a "source" is any land that can produce that color, or any reliable ramp). Painlands, fastlands, Pathways, dual-typed lands, etc. count as full sources of both colors.

Surveil / scry / MDFC lands are functional lands — count them as such. Strixhaven-style "channel" or "bounce" lands count as lands plus their utility.

Always include any dual / utility land the user owns at full count. Supplement to the land target with basics. Don't list basics as "needs to acquire" — assume they have them.

## When to mulligan (heuristic)

Lifeline test: can you cast something on each of turns 2 and 3?

- 0 lands: mulligan
- 1 land + a cantrip + a 1-drop: keep on the play
- 1 land + nothing to do: mulligan
- 2 lands + 2-drop: keep
- 2 lands + only 4-drops: mulligan unless on the draw with a draw spell
- 5+ lands + no payoffs: mulligan
- 6 lands: always mulligan
- Two copies of the same legendary: bottom one to bottom of library

## Sideboarding philosophy

- Bring in 4-7 cards per game-2 swap. More than that signals a bad maindeck.
- Always preserve the curve. Don't replace all your 2-drops with 4-drops.
- Hate cards (specific anti-archetype answers) are usually 2-3 ofs, not 4-ofs.
- Keep 1-2 flex slots for the meta you can't predict.
- IN and OUT counts must balance — write the plan that way to catch mistakes.

## Format-specific quirks

**Commander** — color identity rules are strict. Every mana symbol on every card (including activated abilities, reminder text, and the back face of MDFCs) must be within the commander's color identity. Hybrid `{2/G}` is monocolor green; `{W/U}` is white-and-blue.

**Pauper** — "common" is defined per-printing. A card printed at uncommon in one set and common in another is legal. Scryfall's `f:pauper` filter is reliable.

**Limited** — there's no copy cap, BUT the practical limit is "as many as you opened in your sealed pool" or "as many as you drafted". For a Sealed event, 5+ copies of a common is plausible from one opened bundle.

## Copy cap reminder

The 4-of cap applies to **decks** in Constructed. It does NOT apply to:
- Limited (no cap)
- Basic lands in any format (unlimited copies)
- Cards with explicit "A deck can have any number of cards named X" (like Relentless Rats, Persistent Petitioners, etc.)
