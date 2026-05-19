# Validation: Core Game Loop & Best-of-3 Match Structure

**Date:** 2026-05-17
**Related issue:** 11T-58

---

## Verdict: ✅ VALID — Loop is sound with minor notes

The core game loop is internally consistent and logically ordered. The best-of-3 format with escalating HP creates a clear pacing arc. No fundamental design issues found.

---

## Sample Match Walkthrough

**Setup:**
- Game 1 starts. 10 HP each.
- P1 chosen randomly (coin flip). Goes first this round.
- Each player has a 14-card personal deck (1–10, J, Q, K, Ace).
- P1 contributes 6 cards to center pool, P2 contributes 8. Pool is revealed — 14 cards face-up.

**Round 1:**
1. P1 draws 2 cards from pool — first card revealed (e.g. 7), second hidden.
2. P2 draws 2 cards from pool — first card revealed (e.g. 4), second hidden.
3. P1's turn: draws a 9 from pool (now showing 7+9=16). Plays a Force Draw action card → placed in front of P2.
4. P1 passes.
5. P2's turn: has Force Draw pending. Plays Defend → Force Draw cancelled. Draws a 5 (4+5=9 visible). Passes.
6. P1 doesn't act → round ends. **Showdown begins.**

**Showdown sequence:**
1. Pending cards resolve — none remaining (Force Draw was cancelled).
2. Reveal — both show full hand. P1: 7 + hidden + 9. P2: 4 + hidden + 5.
3. Value modifiers trigger (if any on cards).
4. Health modifiers trigger (if any on cards).
5. Bust check — if either > 21, they lose.
6. Compare — closest to 21 wins.
7. Damage = |P1 total − P2 total| dealt to loser.
8. Both draw 2 action cards.
9. Playing cards discarded → shuffled back into center pool.
10. P2 goes first next round (alternates).

**Observation:** Flow is clean. The action card → defend interaction gives the round genuine tension. The reveal moment is dramatic and satisfying.

---

## Showdown Sequence Validation

| Step | Rule | Status |
|------|------|--------|
| 1. Pending cards resolve | In order they were placed. No defending at this point. | ✅ Clear |
| 2. Reveal | Both totals shown. | ✅ Clear |
| 3. Value modifiers trigger | At reveal, not during play — creates surprise/tension. | ✅ Intentional and good |
| 4. Health modifiers trigger | At reveal, subject to heal cap. | ✅ Clear |
| 5. Bust check | >21 = lose immediately, regardless of opponent. | ✅ Clear |
| 6. Compare | Closest to 21 wins. | ✅ Clear |
| 7. Draw condition | Equal totals = new round, no damage. | ✅ Clear |
| 8. Damage | See validation doc 11T-59. | ✅ Defined |
| 9. Draw 2 action cards | Both players, after showdown. | ✅ Clear |
| 10. Reset pool | All playing cards → discarded → back to pool. | ✅ Clear |

---

## Best-of-3 Pacing Arc Validation

| Game | HP | Expected rounds | Feel |
|------|-----|----------------|------|
| Game 1 | 10 HP | 2–4 rounds | Fast and punchy. High variance. Sets the tempo. |
| Game 2 | 15 HP | 3–5 rounds | Mid-length. More time for action card strategy to develop. |
| Game 3 | 20 HP | 4–7 rounds | Decisive final. Most room for skill expression. Stakes feel high. |

**Assessment:** The escalating HP is well designed. Game 1 being the shortest is smart — it gets both players into the match quickly and creates the "best 2 of 3" pressure early. Game 3 at 20 HP gives the most satisfying finish because neither player can just get lucky in 2 rounds.

---

## Turn Action Validation

| Action | Available per turn | Notes |
|--------|-------------------|-------|
| Draw | Unlimited (if pool not empty) | ✅ Creates real risk management ("do I draw again?") |
| Use Action Card | Unlimited | ✅ Allows combo turns. Resource limited by hand size. |
| Pass | Ends turn | ✅ Clean. Passing twice = round ends. |

**Assessment:** Three simple actions are sufficient. The lack of a hand size limit on playing cards is correct — it means the only limit is risk tolerance (busting). That's the core tension of Blackjack preserved.

---

## Edge Case Validation

| Situation | Rule | Assessment |
|-----------|------|-----------|
| Both players bust | Player further from 21 takes damage (difference of totals) | ✅ Fair. Punishes the worse bust. |
| Both players equal totals | Draw — play another round, no damage | ✅ Clear. Could create long chains in theory (see notes below). |
| Only one player busts | Busting player loses, same damage formula | ✅ Clear. |
| Center pool empty | Drawing blocked that round | ✅ Fine for MVP. Adds late-round tension. |
| Pending card limit (10) reached | New pending card blocked | ✅ Reasonable cap. Hard to hit in practice. |
| First player alternates each round | P1 last round → P2 goes first next round | ✅ Fair. Removes persistent first-player advantage. |

---

## Issues / Notes

### Note 1 — Draw chain risk
If both players consistently match totals exactly, a game could theoretically never end. This is unlikely in practice (14 card types makes exact matches less common than standard Blackjack) but worth monitoring in playtesting. A tiebreaker rule (e.g. after 3 consecutive draws, sudden death round) could be added later.

### Note 2 — Empty pool with action card effects
If a Force Draw action card resolves and the center pool is empty, the draw effect fails silently. This edge case needs an explicit rule: "If the pool is empty when Force Draw resolves, the effect does nothing." Simple fix, but document it before Game Design milestone.

### Note 3 — Value modifier timing feels correct
Modifiers triggering at Reveal (not during play) is the right call. It means you commit to a hand before knowing the modified outcome — preserving the Blackjack tension. It also means opponents can't respond to your modifier by drawing more cards, which keeps rounds decisive.

---

## Conclusion

The core game loop is **valid and ready to move forward**. The three notes above are minor and can be resolved in the Game Design milestone. No structural redesign needed.
