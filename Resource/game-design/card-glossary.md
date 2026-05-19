# Card Action Terminology Glossary

> **Related issue:** 11T-62
> **Status:** First draft
> **Scope:** All mechanic keywords used on playing cards and action cards — single source of truth for designers, engineers, and writers.

---

## 1. Core Game Terms

| Term | Definition |
|------|-----------|
| **Match** | A full best-of-3 series between two players. First to win 2 games wins the match. |
| **Game** | One complete session within a match. Ends when a player's HP reaches 0. Games have escalating starting HP: 10 / 15 / 20. |
| **Round** | One turn cycle within a game. Begins when the first player takes their turn; ends when both players Pass consecutively, triggering a Showdown. |
| **Showdown** | The resolution phase at the end of a round. Pending cards resolve → both players Reveal their hand totals → Bust check → Compare → Damage. |
| **Reveal** | The moment during the Showdown when both players simultaneously expose all playing cards in their hand and resolve any Reveal-triggered effects. |
| **Center Pool** | The shared pool of 14 playing cards both players draw from each game. P1 contributes 6, P2 contributes 8. Resets each round from discards. |
| **HP (Health Points)** | A player's life total for the current game. Reaching 0 or below ends the game for that player. Cannot be restored above the game's starting HP. |
| **Damage** | HP loss dealt to the losing player at the end of a round. Equal to the absolute difference between the two players' card totals. |
| **Bust** | When a player's card total exceeds their current target. The default target is 21. A single busting player loses the round. If both players bust, the round is a tie and no damage is dealt. |
| **Draw (round outcome)** | When both players have identical non-bust card totals at Showdown, or when both players bust. No damage is dealt; a new round begins. |
| **Pass** | A player's action to end their turn without drawing. When both players Pass consecutively, the round ends. |
| **Shield** | A resource that reduces incoming damage. Accumulates across rounds, expires at the end of the current game. |

---

## 2. Player Fields

Each player has two distinct areas on the table — called **fields**. These are the spatial reference points used in all card effect descriptions.

| Field | Description |
|-------|-------------|
| **Playing Card Field** | The area where a player's drawn playing cards are displayed. Contains all face-up cards (visible to both players) and exactly 1 hidden card per round. The sum of all cards in the playing card field is the player's score at Showdown. |
| **Action Card Field** | The area in front of a player where Pending action cards are placed. Both players can see all cards in this field. Cards here resolve at the start of the Showdown unless cancelled by a Defend-type card before then. Maximum 10 Pending cards at any time. |

> **Shorthand used in card effect text:**
> - "Your field" / "Opponent's field" → playing card field (unless otherwise specified)
> - "Your action field" / "Opponent's action field" → action card field (pending zone)
> - "The pool" → the shared center pool

---

## 3. Playing Card Terms

### Trigger Types

| Trigger | When it fires | Used on |
|---------|--------------|---------|
| **On Play** | The moment the card is played from the center pool into the playing card field during a turn. | Diamonds T1 only — the only playing card effect that fires mid-turn. |
| **At Reveal** | During the Showdown Reveal step, after all playing cards are exposed. | Hearts, Diamonds T2/T3, Spades, Clubs |

### Suit Effects

| Suit | Effect category | Trigger |
|------|----------------|---------|
| **Hearts (♥)** | Heal — restore HP to yourself | At Reveal |
| **Diamonds (♦)** | Draw — draw extra cards from the center pool | T1: On Play / T2–T3: At Reveal (next round) |
| **Spades (♠)** | Shield — gain Shield to reduce incoming damage | At Reveal |
| **Clubs (♣)** | Damage bonus — deal extra damage if you win the round | At Reveal |
| **Plain (no suit)** | No effect — just its numeric value | — |

### Tier

| Tier | Cards | Effect strength |
|------|-------|----------------|
| **T1** | 1, 2, 3, 4, 5 | Weak effect |
| **T2** | 6, 7, 8, 9, 10 | Medium effect |
| **T3** | J, Q, K, Ace | Strong effect |

### Other Playing Card Terms

| Term | Definition |
|------|-----------|
| **Face-up card** | A playing card in the playing card field that is visible to both players. All cards except the hidden card are face-up. |
| **Hidden card** | The one playing card per round that is kept face-down in a player's field. Revealed to both players at the Showdown Reveal step. |
| **Plain card** | A playing card with no suit assigned. Has no effect at Reveal — contributes only its numeric value. |

---

## 4. Action Card Terms

### Resolution Types

| Term | Definition |
|------|-----------|
| **Immediate** | The action card's effect resolves the instant it is played. The opponent has no window to respond. The card is consumed (removed from the game) after resolving. |
| **Pending** | The action card is placed face-up onto the opponent's action card field. It remains there until: (a) the opponent cancels it with a Defend-type card, or (b) the round ends and it resolves at the start of the Showdown. |

### Action Card Tiers

| Tier | Power level | Max per deck |
|------|------------|-------------|
| **T1** | Basic — low-power utility | 10 |
| **T2** | Mid — meaningful board impact | 5 |
| **T3** | Powerful — game-changing effects | 3 |

> **Deck cap:** Maximum 25 action cards total per deck. Tier caps apply within that ceiling.

### Target Shorthands

Action card effects always specify which field or resource they affect. Standardised shorthand:

| Target label | Meaning |
|-------------|---------|
| **Your playing field** | Your own playing card field — adds, modifies, or removes cards from your hand |
| **Opponent's playing field** | The opponent's playing card field — disrupts their hand or draws |
| **Your action field** | Your own action card field — cancels or interacts with pending cards against you |
| **Opponent's action field** | Places a Pending card onto the opponent's action card field |
| **Center pool** | The shared pool of playing cards — removes, reorders, or peeks at cards there |
| **Your action deck** | Draws from or recovers cards from your personal action deck |
| **Both playing fields** | Affects both players' playing card fields simultaneously |

---

## 5. Effect Verbs

These are the action words used in card effect descriptions. Each has one meaning only.

| Verb | Definition |
|------|-----------|
| **Draw** | Take 1 or more cards from the center pool and add them to your playing card field. |
| **Return** | Move a playing card from your playing card field back into the center pool. |
| **Discard** | Remove a playing card from the center pool for the rest of this round. It re-enters the pool when the pool resets at end of round. |
| **Random Discard** | Remove a randomly selected playing card from the center pool for the rest of this round. It re-enters the pool when the pool resets at end of round. |
| **Steal** | Take a playing card from the opponent's playing card field and move it to yours. |
| **Swap** | Exchange a playing card between your playing card field and the opponent's playing card field. |
| **Clone** | Create a temporary duplicate of a playing card in your field for this round only. The copy is removed at end of round. |
| **Expose** | Flip the opponent's hidden card face-up so both players can see it for the rest of the round. |
| **Scout** | Look at specified cards (center pool contents, hidden card, etc.) without moving them. |
| **Peek** | Look at the top N cards of the center pool and optionally reorder them, without drawing. |
| **Transmute** | Change the suit of a playing card in your playing card field to any suit of your choice. |
| **Silence** | Apply a Pending effect that prevents the target player from drawing from the center pool. |
| **Overload** | Add a temporary numeric pressure card to a player's playing card field for the current round only. The added value counts toward Showdown and can cause a bust. |
| **Nullify** | Cancel all Pending action cards on your action card field simultaneously. |
| **Void** | Cancel the current round entirely — no damage, no winner, all Pending cards on both action fields are discarded. Begins a new round immediately. |
| **Recall** | Return a previously spent (used) action card from outside the game back to your hand. |
| **Heal** | Restore HP to a player. Cannot exceed the game's starting HP. |
| **Cancel** | Remove one Pending action card from an action card field before it resolves. Used by Defend-type cards. |

---

## 6. Terms Deliberately Out of Scope (MVP)

The following concepts exist in similar games but are **not** in this game's design. Listed here to prevent accidental import.

| Excluded term | Why excluded |
|--------------|-------------|
| Mana / Energy | Action cards have no cost to play — no resource economy in-match |
| Card rarity (Common / Rare / Legendary) | Not defined for MVP; tier system serves as a functional equivalent |
| Flexible card value (e.g. Ace = 1 or 11) | All card values are fixed; Ace is always 11, 1-card is always 1 |
| Stand / Hit (casino terms) | We use **Pass** and **Draw** to avoid confusion with casino Blackjack |
| Modifier slots (+1 value, heal +2) | Out of scope for MVP — replaced by the suit-based effect system |
| Deck shuffle / draw order | The center pool has no defined order — cards drawn are taken from it freely |
