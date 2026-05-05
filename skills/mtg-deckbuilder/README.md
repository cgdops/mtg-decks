# MTG Deckbuilder

A Claude skill that helps you build Magic: The Gathering decks from your card collection. Hand Claude a list of cards you own, and it researches the set, figures out which decks you can build, and writes each one up with strategy notes, mulligan guidance, and a sideboard plan.

You don't run anything yourself. Just ask Claude.

---

## Quickstart

1. Save your collection as a text file (see format below). A name like `MyCollection.txt` is fine.
2. Open Claude in the folder where you saved it.
3. Ask in plain English:

> "Build me 3 decks from my collection."

That's the whole interaction. Claude reads your file, looks up the cards, and writes the decks into a `decks/` folder.

---

## How to format your collection file

One card per line:

```
4 Bogwater Lumaret (SOS) 177
3 Teacher's Pest (SOS) 238
1 Witherbloom Charm (SOS) 244
2 Titan's Grave (SOS) 266
```

Each line has four parts:
- **Quantity** — how many copies you own
- **Card name** — exactly as printed (split / adventure cards use ` // `, e.g. `Cheerful Osteomancer // Raise Dead`)
- **Set code in parentheses** — the 3- or 4-letter set abbreviation
- **Collector number** — the small number on the card

This is the same format most online card-collection tools export (Moxfield, Archidekt, TCGplayer, ManaBox, etc.). If you have an export from one of those, it'll usually work as-is.

You **do not** need to list basic lands (Plains, Island, Swamp, Mountain, Forest). Claude assumes you have them.

---

## What you can ask for

Examples of requests this skill handles well:

- *"What decks can I make from my Strixhaven collection?"*
- *"Recommend 3 constructed (60-card) decks I can build."*
- *"Build me a 40-card limited deck."*
- *"Research the key cards in my Witherbloom deck and write a full strategy guide with mulligans, sideboard, and play tips."*
- *"I just got 4 more copies of [card] — update the deck."*
- *"I only have 3 [card], fix the deck and update my collection file."*
- *"What sideboard cards should I bring vs aggro?"*
- *"Turn this draft pool into the best 5 decks I could build."*

For each deck, you'll get a text file containing:

- **Decklist** — exact main-deck counts, plus a 15-card sideboard for constructed
- **Why this deck** — the engines and win conditions
- **Key synergies** — specific card-by-card interactions to watch for
- **Mulligan guide** — what opening hands to keep
- **Play sequencing** — turn-by-turn tips
- **Sideboard plan** — what to swap in against aggro / control / midrange / combo
- **Cards left out and why** — so you know what's intentional vs. what to add later
- **Upgrade path** — which cards to chase next if you want to push the deck further

---

## Common follow-up requests

The skill is designed for back-and-forth. After the first deck, you can ask things like:

| What you say | What happens |
| --- | --- |
| "I only have 3 of X" | Claude fixes the deck and the collection file, rebalances to keep the count correct |
| "Update my deck for my new cards" | Re-reads your collection, integrates new copies, calls out upgrades |
| "Make this a real strategy doc" | Expands a basic decklist into a full guide with mulligans, sequencing, and matchup plans |
| "Research [card] for synergies" | Looks the card up, finds non-obvious interactions, updates the deck notes |
| "Convert this to a 40-card draft deck" | Trims and rebalances to limited size |

---

## Tips for the best results

- **Say what format you want.** "Build a 40-card limited deck" or "build a 60-card constructed deck" gives a much better answer than just "build a deck."
- **Mention the meta if you know it.** "I'm playing mostly against red aggro" produces a sideboard tuned for that, not a generic one.
- **Iterate in layers.** Ask for the deck first; then ask for the strategy guide; then ask for matchup-specific sideboard plans. Each step builds on the last and stays focused.
- **Trust the "cards left out and why" section.** If you see a card you expected to be in the deck listed there, that's a deliberate choice — and Claude will tell you what would change to put it in.

---

## Steering how hard Claude thinks

Claude can spend more or less effort on each request depending on how you phrase it. For deckbuilding, this matters: a casual "build me a deck" gets a casual answer, while a focused "think hard about the 3-drop slot" gets meaningfully deeper analysis.

You steer it with a few phrases dropped into your message:

| Phrase in your request | Best for |
| --- | --- |
| (no special phrase) | Mechanical updates — fix a card count, run the parser, rename a file |
| "think" | Listing or ranking — "think about which archetypes I can build" |
| "think hard" | Real design decisions — "think hard about the curve and 4-of slots" |
| "ultrathink" | Strategic depth — "ultrathink the sideboard for this meta" |

You can use a different phrase on each message. They aren't magic incantations — just signals that tell Claude how much depth you actually want.

### The single biggest tip: split heavy work across turns

If you ask Claude to *parse your collection AND build three decks AND write strategy guides AND make sideboards*, all in one message, the answer to each part comes out shallower than it would in isolation.

Instead, do this:

1. **"Parse my collection."** *(no thinking phrase — it's just running a script)*
2. **"Think about what I can build at 4-of depth — rank the top 3."** *(light analysis)*
3. **"Think hard about the Witherbloom build. I care about the 3-drop slot."** *(this is the design turn — full attention)*
4. **"Ultrathink the sideboard. I expect mostly red aggro and U/B control."** *(focused strategic depth)*
5. **"I only have 3 of [card] — fix it."** *(no phrase — mechanical)*

Each turn gets its own budget. Splitting like this produces dramatically better decks than one mega-prompt, because Claude actually spends the deep thinking on the parts that benefit from it (deck design, sideboards) and doesn't burn it on the parts that don't (parsing, count fixes).

### When to NOT use the heavy phrases

- Editing a card count or fixing a typo — no phrase needed
- Asking what a card does — no phrase needed
- Re-running the parser after adding cards — no phrase needed
- Cosmetic changes to deck doc formatting — no phrase needed

Save the heavy phrases for the moments where the answer actually depends on careful reasoning.

## What sets are supported

Any Magic set ever printed. The first time you ask about a set, Claude fetches its card data from Scryfall (the standard MTG card database). It takes a few seconds. After that the data is cached on your computer for a week, so follow-up questions about the same set are near-instant.

If a set has been updated (rare — usually only for Oracle text errata), you can ask Claude to "refresh the card data" and it will re-fetch.

---

## What this skill does *not* do

- It doesn't buy cards or check prices.
- It doesn't track your collection over time — you keep the file up to date.
- It doesn't play the deck for you. You still have to shuffle.

---

## Where things end up

When you work in a project folder, the files Claude creates land in predictable places:

- `collection.json` and `collection.txt` — a parsed, categorized version of your collection (grouped by color identity, easy to browse)
- `decks/` — one file per deck, plus a README explaining the lineup

You can open these in any text editor. They're meant to be read by a human as well as by Claude.
