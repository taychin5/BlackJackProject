# Playing Card Design

> **Related issues:** 11T-63, 11T-64
> **Status:** First draft

---

## Overview

Each of the 14 playing cards can be assigned one of four suits — or left plain. The suit determines what kind of effect the card carries. The tier determines how strong that effect is, based on the card's numeric value.

Suits are **not fixed** to a card type. Players choose which suit version of each card to contribute to the center pool. A 7 can be a 7 of Hearts or a 7 of Clubs — the choice is yours.

---

## Tier System

| Tier | Cards | Notes |
|------|-------|-------|
| **Tier 1** | 1, 2, 3, 4, 5 | Low numbered cards |
| **Tier 2** | 6, 7, 8, 9, 10 | High numbered cards |
| **Tier 3** | J, Q, K, Ace | Face cards + Ace only |

A card's tier is fixed and never changes. Tier 3 is reserved for face cards and the Ace — the numbered 10 sits in Tier 2.

---

## Suits

### ♥ Hearts — HP

Hearts cards heal the player who holds them at the Reveal phase.

| Tier | Trigger | Effect |
|------|---------|--------|
| Tier 1 | At Reveal | Heal **1 HP** |
| Tier 2 | At Reveal | Heal **2 HP** |
| Tier 3 | At Reveal | Heal **4 HP** (capped at starting HP for this game) |

---

### ♦ Diamonds — Drawing

Diamonds cards interact with the center pool and card draws.

| Tier | Trigger | Effect |
|------|---------|--------|
| Tier 1 | **On Play** | Immediately draw **1 card** from the center pool |
| Tier 2 | At Reveal | Draw **1 extra card** at the start of next round |
| Tier 3 | At Reveal | Draw **2 extra cards** at the start of next round |

> **Note:** Tier 1 Diamonds fires **On Play** — when you play the card during your turn, you immediately draw an extra card from the pool. This is the only playing card effect that triggers during the turn rather than at Reveal. Tiers 2 and 3 give forward draw advantage at the start of the next round, on top of the normal 2-card draw.

---

### ♠ Spades — Shield

Spades cards grant Shield, which reduces incoming damage.

| Tier | Trigger | Effect |
|------|---------|--------|
| Tier 1 | At Reveal | Gain **2 Shield** |
| Tier 2 | At Reveal | Gain **3 Shield** |
| Tier 3 | At Reveal | Gain **5 Shield** |

#### Shield Rules

- Shield **reduces incoming damage** this round. If you take 5 damage and have 3 Shield, you take 2.
- **Unused Shield carries over** between rounds — it accumulates until used.
- Shield **expires at the end of the current game** — it does not carry into Game 2 or Game 3.
- Multiple Spades cards stack — their Shield values add together.

---

### ♣ Clubs — Damage Bonus

Clubs cards add bonus damage when you win a round.

| Tier | Trigger | Effect |
|------|---------|--------|
| Tier 1 | At Reveal | If you win this round, deal **+1 bonus damage** |
| Tier 2 | At Reveal | If you win this round, deal **+2 bonus damage** |
| Tier 3 | At Reveal | If you win this round, deal **+3 bonus damage** |

> **No penalty on loss.** If you lose the round, the Clubs card has no effect — the bonus simply doesn't apply.

---

### Plain (No Suit)

Any card can be left plain — no effect at all, just its numeric value. Plain cards are a valid strategic choice when you want value without exposing an effect to your opponent.

---

## All 14 Cards

| Card | Fixed Value | Tier |
|------|------------|------|
| 1 | 1 | Tier 1 |
| 2 | 2 | Tier 1 |
| 3 | 3 | Tier 1 |
| 4 | 4 | Tier 1 |
| 5 | 5 | Tier 1 |
| 6 | 6 | Tier 2 |
| 7 | 7 | Tier 2 |
| 8 | 8 | Tier 2 |
| 9 | 9 | Tier 2 |
| 10 | 10 | Tier 2 |
| J | 10 | Tier 3 |
| Q | 10 | Tier 3 |
| K | 10 | Tier 3 |
| Ace | 11 | Tier 3 |

> 1 and Ace are distinct cards. The 1 is always value 1; the Ace is always value 11. There is no flexible dual-value mechanic.
>
> J, Q, K all share value 10 but are separate card types. Their suit and effect are chosen independently.

---

## Design Notes

**Why Diamonds T1 fires On Play:**
Low-value cards (1–4) are often played as filler to safely pad a hand without busting. A T1 Diamond that draws immediately on play gives small cards a reason to exist beyond their value — you're trading a 1–4 into a fresh draw, which can set up a better round. It also creates a unique trigger that differentiates Diamonds from the other suits.

**Why Clubs has no loss penalty:**
Clubs rewards decisive wins. Making it punish you on a loss would discourage players from going aggressive, which works against the suit's identity. The trade-off is already built in — you're holding a high-value card hoping to win, and if you lose you got nothing from the suit.

**Why Shield expires per game:**
Shield carrying across games would make early-game tanking strategies too dominant in longer matches. Resetting Shield per game keeps each game feeling fresh and prevents snowball stacking across the full best-of-3.

---

## Open Questions

- [ ] Does Diamonds T1 "On Play" still draw if the center pool is empty? (Likely: no — blocked like all pool draws)
- [ ] Can Shield reduce damage below 0 (i.e. reflect damage)? (Suggested: no — damage floor is 0)
- [ ] Do multiple Diamonds cards in one hand stack their extra draws? (Suggested: yes — additive)
- [ ] Is there a maximum Shield cap per game, or can it accumulate indefinitely?
