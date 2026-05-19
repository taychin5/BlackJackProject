# Action Card Design

> **Related issues:** 11T-65
> **Status:** First draft
> **References:** RE7 "21" DLC research, D&DG card terminology research

---

## Overview

Action cards are played from a player's personal action deck during their turn. They do not contribute to your showdown total — they are tools for gaining advantages and disrupting your opponent.

Action cards have a **tier (T1 / T2 / T3)** that reflects their power level. Deck composition is constrained by tier caps, ensuring that powerful cards remain rare within any deck.

---

## Deck Composition Rules

| Rule | Value |
|------|-------|
| Maximum deck size | **25 action cards** |
| Maximum T1 cards | **10** |
| Maximum T2 cards | **5** |
| Maximum T3 cards | **3** |
| Starting hand | 4 cards |
| Cards drawn per round | 2 (at end of Showdown) |
| Used cards | Permanently removed — do not return |
| Unused cards | Carry over between games in a match |

> **Tier caps are hard limits.** A deck cannot exceed 10 T1 cards, 5 T2 cards, or 3 T3 cards regardless of total deck size. The 25-card ceiling applies on top of these per-tier limits.

---

## Player Fields

Each player has two distinct areas on the table. All card effect descriptions use this spatial language.

| Field | Description |
|-------|-------------|
| **Playing Card Field** | Where a player's drawn playing cards sit. Contains all face-up cards (visible to both players) and 1 hidden card per round. The sum of all cards here is the player's score at Showdown. |
| **Action Card Field** | The area in front of a player where Pending action cards are placed. Both players can see all cards here. Cards resolve at the Showdown unless cancelled first. Max 10 Pending cards at any time. |

---

## Resolution Types

Every action card resolves as either **Immediate** or **Pending**.

### Immediate
The effect happens the instant you play it. Your opponent has no window to respond.

### Pending
The card is placed **visibly onto the opponent's action card field**. On their turn, they can play a Defend-type card to cancel it. If they do not cancel it before the round ends, it resolves at the start of the Showdown (before Reveal).

> **Pending card limit:** A maximum of 10 pending cards can be placed in a player's action card field at any time.

---

## Tier 1 — Basic

*Low-power utility and simple effects. Max 10 per deck.*

| Card | Resolution | Target | Effect |
|------|-----------|--------|--------|
| **Force Draw** *(existing)* | Immediate | Opponent's playing field | Opponent immediately draws 1 card from the center pool. |
| **Heavy Draw** | Immediate | Opponent's playing field | Opponent immediately draws 2 cards from the center pool. |
| **Defend** *(existing)* | Immediate | Your action field | Cancel 1 pending action card on your action card field. |
| **Return** | Immediate | Your playing field → Pool | Put your last drawn playing card back into the center pool. |
| **Gamble** | Immediate | Pool → Your playing field | Draw 2 cards from the center pool. Discard 1 of your choice back to the pool. |
| **Replenish** | Immediate | Your action deck | Draw 2 action cards from your action deck into hand. |
| **Peek** | Immediate | Pool | Look at the top 3 cards in the center pool. Reorder them as you choose. |
| **See Next Card** | Immediate | Pool | Privately look at the next playing card that can be drawn from the center pool. |
| **Random Discard** | Immediate | Pool | Randomly discard 1 playing card from the center pool this round. The discarded card stays visible in the center pool as disabled/unavailable until the pool resets. |

### T1 Design Notes

- **Force Draw and Heavy Draw** form a natural pair — Force Draw is the entry point, Heavy Draw the upgrade. Both are Immediate, so their pressure comes from forcing draws now rather than giving the opponent a Defend window.
- **Defend** is the cornerstone defensive card. Being T1 keeps counterplay accessible.
- **Return** gives a way out of an overdrawn hand without wasting a card.
- **Gamble** rewards players who know what remains in the pool — draws 2 but forces a discard, so it's not strictly card advantage.
- **Replenish** draws from the action deck, not the center pool — it refuels your options without affecting the playing card economy.
- **Peek** provides information and sets up the top of the pool. Weak alone, powerful combined with a subsequent draw.
- **See Next Card** is the smallest information card: it reveals only the next drawable playing card to the user and does not change turn order.
- **Random Discard** is the low-control version of Discard. It provides cheap pool disruption but cannot target a specific card. The discarded card is revealed and remains visible as unavailable, so both players can track what left the drawable pool.

---

## Tier 2 — Mid

*Impactful effects with real board influence. Max 5 per deck.*

| Card | Resolution | Target | Effect |
|------|-----------|--------|--------|
| **Lure** | Pending | Opponent's playing field | Force opponent to draw the highest-value card remaining in the center pool. |
| **Discard** | Pending | Pool | Remove 1 specific card from the center pool this round — it goes out of play until the pool resets. |
| **Scout** | Immediate | Pool + Opponent's playing field | Look at all remaining cards in the center pool and your opponent's hidden card this turn. |
| **Expose** | Immediate | Opponent's playing field | Flip opponent's hidden card face-up for the rest of this round. Both players can see it. |
| **Perfect Draw** | Immediate | Pool → Your playing field | Draw the card from the center pool that brings your total closest to your current target without going over. If no safe card exists, draw the lowest-value card. This draw ends your turn. |
| **Absorb** | Immediate | Your action field + Pool | Cancel 1 pending card on your action field and draw 1 card from the center pool as a bonus. |
| **Transmute** | Immediate | Your playing field | Change the suit of 1 playing card in your playing field to any suit of your choice. |
| **Go to 20** | Immediate | Self | Change your target and bust limit from 21 to 20 for this round. |
| **Go to 22** | Immediate | Self | Change your target and bust limit from 21 to 22 for this round. |
| **Go to 24** | Immediate | Self | Change your target and bust limit from 21 to 24 for this round. |
| **Overload** | Pending | Opponent's playing field | Add a temporary +2 pressure card to the opponent's playing field for this round only. This can push their total over 21, e.g. 20 → 22. |

### T2 Design Notes

- **Lure** forces the opponent into the highest-value remaining pool card. Unlike Perfect Draw, it does not try to keep the target safe under 21, so it is dangerous when they're close to busting.
- **Discard** surgically removes a card from the pool this round. Unlike Lure, it doesn't help your hand directly — it's pure denial. Resets at end of round with the pool.
- **Scout** is information, not card advantage — seeing the full pool and opponent's hidden card is extremely powerful for a player who is counting cards. Immediate so it can't be Defended.
- **Expose** is weaker than Scout (only reveals the hidden card) but its effect lasts the whole round. Useful for tracking what the opponent is holding.
- **Perfect Draw** is a precision draw, not simply the highest draw. It chooses the card that gets you closest to your current target without busting; if every available card would bust you, it falls back to the lowest-value card. Because it draws a playing card, it ends the player's turn like Hit.
- **Absorb** (T2 vs Defend's T1) because it gives a free card draw on cancel — strictly better than Defend, not just equivalent.
- **Transmute** changes suit mid-round, activating or switching the effect that triggers at Reveal. Strong with Hearts (heal) or Clubs (damage bonus) on a card you're confident will survive to Showdown.
- **Go to 20 / 22 / 24** temporarily change the user's round target and bust limit. They reset to 21 at the start of the next round.
- **Overload** creates bust pressure without requiring a real draw from the center pool. Because it is Pending, the target has a Defend window before the +2 pressure is applied.

---

## Tier 3 — Powerful

*High-impact, game-changing plays. Max 3 per deck.*

| Card | Resolution | Target | Effect |
|------|-----------|--------|--------|
| **Steal** | Immediate | Opponent's playing field → Your playing field | Take 1 random playing card from opponent's playing field and add it to yours. |
| **Silence** | Pending | Opponent's action field | While active on opponent's action field, they cannot draw from the center pool (including via action card effects). Defend to cancel. |
| **Swap** | Immediate | Both playing fields | Exchange 1 playing card in your playing field with 1 random playing card in opponent's playing field. |
| **Clone** | Immediate | Your playing field | Duplicate 1 playing card in your playing field. Add a copy to your field for this round only. The copy is removed at end of round. |
| **Recall** | Immediate | Your action deck | Return 1 used action card (already spent this match) back to your hand. |
| **Nullify** | Immediate | Your action field | Cancel all pending action cards on your action field at once. |
| **Void** | Immediate | Both fields + Pool | Cancel the current round entirely — no damage, no winner, all pending cards on both action fields are discarded. New round begins immediately. Cannot be Defended or cancelled. |

### T3 Design Notes

- **Steal and Swap** both touch the opponent's hand directly — the most invasive effect category. Steal is Immediate and a net gain (you gain, they lose); Swap is neutral in card count but can manipulate hand totals dramatically.
- **Silence** is the strongest lockdown card. Blocking all draws (including action card effects) freezes the opponent's strategy. Being Pending gives them a Defend window — T3 cards should always have counterplay where possible.
- **Clone** creates a temporary duplicate for one round. Powerful in combination with high-value or suited cards — cloning an Ace of Clubs on a winning round doubles the damage bonus. The copy does not persist to the next round.
- **Recall** recovers spent action cards, effectively extending your action deck. Best used to recycle a T3 card. Does not return cards that were cancelled (Defend removes them from the game permanently).
- **Nullify** wipes all pending cards at once — a blowout in a stacked board state. More powerful than Defend but costs a T3 slot and can't be used incrementally.
- **Void** is the escape valve for losing rounds and the all-in denial card for winning ones. Cannot be Defended or cancelled by any card — by design. It burns the round entirely, so using it when ahead is almost always wrong.

---

## Action Card Category Summary

| Category | Cards | Notes |
|----------|-------|-------|
| **Draw disruption** | Force Draw (T1), Heavy Draw (T1), Lure (T2) | Force opponent into bad draws |
| **Pool manipulation** | Return (T1), Gamble (T1), Peek (T1), See Next Card (T1), Random Discard (T1), Discard (T2), Perfect Draw (T2) | Control what's in the pool and what you draw |
| **Target change** | Go to 20 (T2), Go to 22 (T2), Go to 24 (T2) | Change your own target and bust limit for the current round |
| **Information** | Scout (T2), Expose (T2) | See hidden information |
| **Hand disruption** | Steal (T3), Swap (T3) | Directly affect opponent's playing card hand |
| **Bust pressure** | Overload (T2) | Push opponent's total above 21 without drawing from the pool |
| **Defense** | Defend (T1), Absorb (T2), Nullify (T3) | Cancel pending action cards |
| **Lockdown** | Silence (T3) | Restrict opponent's actions |
| **Utility / Deck** | Replenish (T1), Recall (T3) | Refuel action card resources |
| **Modification** | Transmute (T2), Clone (T3) | Change playing card properties |
| **Round control** | Void (T3) | Cancel the round itself |

---

## Open Questions

- [ ] **Recall scope** — Can Recall recover any spent action card, or only T1 cards? Restricting to T1 prevents T3 self-recursion.
- [ ] **Clone and suit effects** — If a cloned card has a Hearts/Clubs effect, does the copy's suit effect also trigger at Reveal? (Suggested: yes — the copy is a full duplicate for the round.)
- [ ] **Steal randomness** — Is the random target the right call, or should Steal let you choose which card you take? (Suggested: keep random — choosing makes it too deterministic.)
- [ ] **Void and pending cards** — When Void cancels the round, do all pending action cards in front of both players get discarded, or do they carry to the next round? (Suggested: discarded — the round is fully voided.)
- [ ] **Multiple copies of the same card** — Can a player run e.g. 3× Force Draw in their deck? (Needs decision before deck building is finalized.)
