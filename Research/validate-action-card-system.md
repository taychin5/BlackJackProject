# Validation: Action Card System Design

**Date:** 2026-05-17
**Related issue:** 11T-60

---

## Verdict: ✅ VALID — System is well-designed with two minor notes

The action card system creates a meaningful second layer of decision-making on top of the core Blackjack loop. Immediate vs. pending resolution is clear. The Defend interaction is elegant. No degenerate loops found. Two minor edge cases flagged.

---

## Resolution Type Validation

### Immediate Cards
- Effect triggers instantly when played.
- Opponent cannot respond.
- Examples: healing self, modifying your own hand.

**Assessment:** ✅ Clean and readable. Immediate cards are low-drama — you know exactly what you're getting. They function as reactive or self-buff tools. No timing ambiguity.

### Pending Cards
- Placed visibly in front of the opponent.
- Opponent may play a Defend card on their next turn to cancel it.
- If not cancelled before both players pass, it resolves at Step 1 of the Showdown.

**Assessment:** ✅ This creates the most interesting decisions in the game. The "do I spend my turn defending or keep drawing cards?" tension is exactly the kind of meaningful choice that elevates the game beyond pure Blackjack. The fact that pending cards are visible (not hidden) is correct — it gives the opponent a fair chance to react.

---

## Defend Interaction Validation

**Scenario:** P1 plays Force Draw (pending) → placed in front of P2. P2's turn comes. P2 has Defend in hand.

- **Option A:** P2 plays Defend → Force Draw removed, effect cancelled. P2 spends the action card but saves the tempo.
- **Option B:** P2 ignores it, draws more playing cards instead → Force Draw resolves at showdown, P2 must draw 2 cards from the pool (potentially busting).

**Assessment:** ✅ This is a genuine dilemma. The cost of defending is spending an action card. The cost of not defending is taking a possibly harmful effect. Both options are viable depending on context — this is excellent game design.

**Edge case:** What if P2 has no Defend in hand and can't respond? The pending card just resolves. This is intentional — Force Draw is powerful precisely because the opponent might not have a counter. The 30-card action deck construction meta will naturally include Defend copies as a defensive option.

---

## 10-Card Pending Limit Validation

**Rule:** Max 10 pending action cards in front of a player at once. New pending cards are blocked if the limit is reached.

**Analysis:**
- Starting hand: 4 action cards. Draw 2 per round.
- Placing 10 pending cards would require 10 different pending cards played against one player without any being defended or resolved.
- In practice, pending cards resolve at the end of each round — so the limit resets each showdown.
- The "blocked" rule (new pending card simply fails) is clean and prevents exploit stacking.

**Assessment:** ✅ The 10-card limit is reasonable and almost impossible to hit in normal play. It exists as a safety valve. Simple and clear.

---

## Permanent Card Removal Validation

**Rule:** Used action cards are permanently removed from the game — not recycled. Unspent cards carry between games in a best-of-3.

**Analysis across a best-of-3:**
- Player starts match with up to 30 action cards (their chosen deck).
- Game 1: starts with 4, draws 2/round. If Game 1 is 3 rounds: used up to 4 + (2×3) = 10 cards. ~20 remain.
- Game 2: carries ~20 remaining. Starts with up to 4 in hand (from carryover). Same pattern.
- Game 3: deck is significantly depleted. Fewer cards, harder decisions.

**Assessment:** ✅ This creates a compelling resource pressure arc across the match. The longer the match goes, the more depleted your deck — so winning Game 1 has value beyond just the score. A player who wastes action cards in Game 1 will be at a disadvantage in Game 3. This rewards efficiency and punishes spam.

**Potential concern:** A player who goes to Game 3 with almost no action cards remaining vs. an opponent who still has 10+ is at a severe disadvantage. This is intentional (you should manage your cards) but the gap could feel punishing. Worth monitoring in playtesting.

---

## Action Hand Flow Validation

| Moment | Cards |
|--------|-------|
| Game start | Dealt 4 cards from personal deck |
| After each showdown | Draw 2 more |
| Between games | Unspent cards carry over |
| Used cards | Gone permanently |

**A 3-round game uses:** 4 (start) + 2 (after round 1) + 2 (after round 2) = 8 cards dealt. Used cards are removed.

**Assessment:** ✅ The flow is clean. Drawing 2 per round means your hand replenishes steadily, but since used cards leave the deck, the supply is finite. This feels correct.

---

## Known Action Cards Review

### Force Draw
- Target: Enemy | Pending
- Effect: Enemy draws 2 cards from center pool when it resolves.

**Assessment:** ✅ Powerful but counterable. Forcing your opponent to draw 2 when they're already at 19 could cause a bust — but they can Defend it. The strategic read of "will they have a Defend?" is a skill expression moment. Good design.

### Defend
- Target: Self | Immediate
- Effect: Removes one pending action card in front of you.

**Assessment:** ✅ Simple, necessary, clear. One-for-one counter to pending cards. No timing ambiguity. Correct that it's Immediate (instant) so you can use it on your turn without the opponent getting another turn to respond.

---

## Exploit / Dominant Strategy Check

| Potential exploit | Assessment |
|------------------|-----------|
| Spam all Defend cards → never affected by pending | Defend is finite. Once your Defends are gone, you're exposed. ✅ Self-limiting. |
| Spam Force Draw every round | Force Draw is finite. After several rounds it runs out. ✅ Self-limiting. |
| Hoard all action cards (never use) → bring full hand to Game 3 | Valid strategy — but gives up tempo in Game 1 and 2. ✅ Trade-off, not exploit. |
| Infinite pending card loop | Impossible — pending cards resolve at end of every round, never stack across rounds. ✅ |

**No degenerate loops found.**

---

## Notes / Flags

### Flag 1 — Force Draw effect TBD
Force Draw does **not** involve drawing cards from the center pool. The exact effect will be defined in the Game Design milestone. The previously flagged "empty pool" concern is now void.

### Flag 2 — Defend targeting
Currently Defend removes "one pending card" — does the defender choose which one, or is it FIFO (first placed = first removed)? This needs to be specified. Recommend: **defender chooses** which pending card to remove. More strategic, less arbitrary.

---

## Conclusion

The action card system is **well designed and valid**. The immediate/pending split creates clear decision points. The Defend interaction is elegant. Permanent removal across a match is a smart resource tension mechanic. One clarification needed before Game Design milestone: Defend targeting order. Force Draw's exact effect is to be defined in Game Design.
