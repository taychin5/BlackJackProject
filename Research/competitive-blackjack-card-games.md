# Research: Competitive Blackjack-Inspired Card Games

**Date:** 2026-05-17
**Related issue:** 11T-56

---

## Summary

Blackjack-inspired digital card games are a growing but still underserved niche. Most titles are either pure Blackjack simulators (no strategy depth) or single-player roguelikes (no 1v1 PvP). The 1v1 real-time PvP space with Blackjack mechanics is essentially unoccupied — which is the key opportunity for this game.

---

## Games Analysed

### 1. Dungeons & Degenerate Gamblers (PC — Steam, 2024)
- **Core loop:** Roguelike single-player. Play Blackjack against AI enemies. Whoever scores highest without busting deals the difference as damage to opponent's HP.
- **Deck building:** Each card has special abilities attached (deal extra damage, give shield on Blackjack, etc.). 307 unique cards.
- **Special mechanics:** Cards that reward busting, cards that subtract from hand value, "advantage" mechanic borrowed from D&D.
- **Strengths:** Proves the "damage = score difference" formula is fun and intuitive. Strong card variety creates depth.
- **Weaknesses:** Single-player only. No PvP. AI opponents are predictable. Learning 307 card effects is a chore.
- **Relevance to our game:** The damage formula (`|winner - loser|`) is almost identical to ours — this validates the core mechanic. Their weakness (no PvP) is exactly our differentiator.

---

### 2. RogueJack21 (PC — Steam, 2025)
- **Core loop:** Roguelike single-player Blackjack deckbuilder. Navigate procedurally generated casinos. Each enemy stands at a different value threshold.
- **Deck building:** Buy card upgrade packs from a store. Permanent upgrades to your deck across a run.
- **Special mechanics:** Luck meter, 100+ trinkets with passive effects, boss fights at the end of each casino.
- **Damage:** Winner deals damage equal to their hand total (not the difference) — more swingy than our formula.
- **Strengths:** Great progression loop. Familiar anchor of Blackjack lowers the barrier to entry.
- **Weaknesses:** No PvP. Damage based on full hand value (not difference) creates high variance. Single run structure, no persistent meta.
- **Relevance:** Shows demand for Blackjack as a strategic game base. Their damage formula is more chaotic than ours — our difference-based formula is fairer.

---

### 3. RogueJack: Roguelike Blackjack (Mobile — iOS & Android)
- **Core loop:** Roguelike Blackjack on mobile. Simple, casual.
- **Deck building:** Minimal — more of a Blackjack simulator with light roguelike elements.
- **Strengths:** Mobile-native. Proves Blackjack works on mobile. Easy onboarding.
- **Weaknesses:** Very shallow strategy. No PvP. No deck-building depth.
- **Relevance:** Proves mobile audience exists for Blackjack games, but the market has no strategic depth here.

---

### 4. Balatro (PC / Mobile, 2024 — GOTY)
- **Core loop:** Roguelike single-player deckbuilder using Poker mechanics. Beat score targets ("blinds") using poker hands boosted by Joker cards.
- **Deck building:** Not traditional deck-building — you modify a standard deck with permanent upgrades and Joker cards (up to 5 equipped).
- **Special mechanics:** Joker system creates explosive multiplier combos. Goal is to "break the game" with synergies.
- **Strengths:** GOTY 2024. Proved that card games using familiar gambling mechanics (Poker) can become mainstream hits. Addictive loop. Works perfectly on mobile.
- **Weaknesses:** No PvP. Pure single-player roguelike. Score targets replace opponent — no human element.
- **Relevance:** Most important reference. Proves that adapting a gambling card game (Poker → Balatro, Blackjack → our game) into a strategic experience works commercially. Our differentiator is the 1v1 PvP layer Balatro lacks entirely.

---

### 5. Black Jacket (PC — Steam)
- **Core loop:** Card game roguelike deckbuilder, Blackjack-inspired.
- **Strengths:** Niche but exists, confirming ongoing developer interest in this space.
- **Weaknesses:** Limited information available. Small audience.
- **Relevance:** Confirms others are exploring this space — but none have cracked 1v1 PvP.

---

## Key Findings

| Finding | Implication for our game |
|---------|--------------------------|
| All Blackjack deckbuilders are single-player roguelikes | **1v1 PvP is the untapped angle** — no direct competitor |
| `damage = score difference` formula used by D&D Gamblers | Validates our damage formula — proven to feel fair and fun |
| Balatro (Poker-based) won GOTY 2024 | The market is ready for gambling-mechanic card games done well |
| Mobile Blackjack games exist but are shallow | Mobile audience is primed but underserved with strategic depth |
| "Closest to 21" anchor is universally understood | Low barrier to entry — no need to teach a new number system |

## Competitive Gap

**No existing game combines:**
1. Blackjack as the core mechanic
2. 1v1 real-time PvP
3. Personal deck-building (action cards)
4. A shared board state (center pool)

This is the space our game occupies. The gap is real and validated.

---

## Design Patterns Worth Borrowing
- Damage = score difference (from D&D Gamblers) ✅ already in our design
- Card modifier system attached to individual cards (from D&D Gamblers) ✅ already in our design
- Clear visual of opponent's state at all times (from Balatro, RogueJack21)
- Short match length as a product feature (from Marvel Snap — see market research)

## Design Patterns to Avoid
- 307 cards at launch → overwhelming. Start with a tight, readable set.
- Full hand value as damage → too swingy. Stick with difference formula.
- No human opponent → PvP is our core hook, never remove it.
