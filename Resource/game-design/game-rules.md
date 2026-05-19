# BlackJack Card Game — Player Rules

> **Version:** 0.2
> **Issue:** 11T-24
> **Status:** Draft — open questions flagged at the bottom

---

## 1. What Is This Game?

BlackJack Card Game is a 1v1 turn-based card game inspired by Blackjack. Two players face each other across a shared card pool, drawing playing cards and unleashing action cards to outmaneuver their opponent. The goal is simple: reduce your opponent's HP to zero.

Unlike traditional Blackjack, both players are active — you're not playing against a dealer, you're playing against a real opponent who is making decisions every turn.

---

## 2. Match Format

A full match is **best of 3 games**. The first player to win **2 games** wins the match.

| Game | Starting HP | Feel |
|------|------------|------|
| Game 1 | 10 HP | Fast and punchy |
| Game 2 | 15 HP | Mid-length |
| Game 3 | 20 HP | Decisive final |

HP resets to the starting value at the beginning of each new game. A game ends the moment a player's HP drops to **0 or below**.

---

## 3. Before the Match — Setup

### Action Card Deck
Each player builds a personal **action card deck** before the match begins:

- Maximum **30 action cards** in your deck
- You start each match with **4 action cards** in hand
- Action cards you use are **permanently removed** — they do not come back
- Unused action cards **carry over** between games in a match

Building your action deck defines your playstyle and is a core strategic decision.

### Shared Center Pool
At the start of each **game** (not each round), both players contribute playing cards to a **shared center pool** that both will draw from:

| Player | Cards contributed |
|--------|------------------|
| Player 1 (goes first) | 6 cards of their choice |
| Player 2 (goes second) | 8 cards of their choice |
| **Total pool** | **14 cards** |

The center pool is **not automatically revealed**. However, players can inspect the pool at any time by tapping/clicking on it to see which cards remain. Choosing which cards to put in the pool is a key strategic decision — strong cards you contribute can be drawn by your opponent too.

---

## 4. Cards

### Playing Cards

Playing cards form your hand and contribute to your total at showdown. There are **14 distinct card types**:

| Card | Value |
|------|-------|
| 1 | 1 (fixed) |
| 2 – 10 | Face value |
| J, Q, K | 10 |
| Ace | 11 (fixed) |

> **Important:** The `1` card and the `Ace` are completely different cards. The 1 always counts as 1; the Ace always counts as 11. There is no flexible dual-value mechanic like in casino Blackjack.
>
> Cards have **no suits** — only the card type, value, and any attached modifier matter.

#### Playing Card Modifiers

A playing card may have a **modifier attached** to it. Modifiers trigger during the **Reveal phase** of the showdown — not during the turn.

| Modifier Type | Effect |
|---------------|--------|
| **Value modifier** | Adds or subtracts from the card's own numeric value |
| **Health modifier** | Adds or removes HP from the player who holds the card |

Example: A 7 with a `+2 value` modifier counts as 9 at showdown. A 5 with `heal +2` restores 2 HP at the Reveal phase.

> **Full modifier details are shown on each playing card.** Refer to the individual card for its exact modifier effect.

> **Heal cap:** Health modifiers cannot restore HP above the starting HP for the current game (10 / 15 / 20). Excess healing is wasted.

#### Drawing Playing Cards

- At the **start of each round**, each player draws **2 playing cards** from the center pool
- The **first card drawn is face-up** — your opponent can see it
- The **second card is hidden** in your hand
- There is **no hand size limit**
- On your turn, you may draw **additional cards** from the center pool (see Turn Actions)
- If the center pool is **empty**, drawing is blocked for that round

### Action Cards

Action cards are separate from playing cards — they do **not** contribute to your showdown total. They are powerful tools for gaining advantages and disrupting your opponent.

Action cards can target yourself, your opponent, or both players.

#### Resolution Types

Every action card resolves in one of two ways:

**Immediate** — The effect happens the instant you play it. Your opponent has no chance to respond.

**Pending** — The card is placed **visibly in front of your opponent**. On their turn, they can play a **Defend-type card** to cancel it. If they don't cancel it before the round ends, it resolves at the start of the Showdown.

> **Pending card limit:** A maximum of **10 pending cards** can be placed in front of a player at any time. If the limit is reached, you cannot play another pending card until existing ones resolve or are cancelled.

#### Action Cards

Each action card shows its own **target, resolution type, and effect** directly on the card. The rules document does not list individual card effects — refer to the card itself for what it does.

> The full action card list is being defined as the next game design task.

---

## 5. Turn Structure

### Who Goes First

- At the start of each **game**, the first player is selected **randomly** (coin flip or equivalent)
- After every **round**, the player who went second takes the first turn next round
- Turns then **alternate** between players within a round

### Actions on Your Turn

On your turn, you may perform **any number of the following actions in any order** before passing:

| Action | Description |
|--------|-------------|
| **Draw** | Draw a playing card from the shared center pool |
| **Use Action Card** | Play one or more action cards from your hand |
| **Pass** | End your turn — passes control to your opponent |

There is no limit to how many actions you take before passing. You can draw multiple times, play multiple action cards, or do any combination — it's all up to you.

> Some action cards may **end your turn immediately** without you choosing to pass.

### Ending Your Turn

When you pass, control moves to your opponent. If your opponent then passes **without taking any action**, the round ends and moves to the Showdown. If they take any action before passing, control alternates back and play continues.

---

## 6. The Showdown

A round ends when **both players pass consecutively**. The Showdown then resolves in the following order:

### Step 1 — Pending Cards Resolve
All pending action cards in front of each player resolve in the order they were placed. Players can **no longer respond** with Defend at this point.

### Step 2 — Reveal
Both players reveal the total value of all playing cards in their hand. Playing card modifiers (value and health) **trigger now**.

### Step 3 — Bust Check
If a player's total **exceeds their current target**, they immediately lose the round — unless both players bust, which is a tie with no damage. The default target is 21, but action cards can change a player's target for the round.

### Step 4 — Compare
If neither player has busted, the player whose total is **closest to their current target** wins the round.

### Step 5 — Draw Condition
If both players have the **exact same total**, the round is a **draw** — no HP is lost and a new round begins immediately.

### Step 6 — Damage
The losing player takes damage equal to the **absolute difference** between the two totals:

```
Damage = | Winner's Total − Loser's Total |
```

| Winner | Loser | Damage |
|--------|-------|--------|
| 19 | 14 | 5 |
| 21 | 18 | 3 |
| 18 | 23 (bust) | 5 |

If **both players bust**, the round is a **tie**. No player takes damage, regardless of which player is further above 21.

| Player A (bust) | Player B (bust) | Outcome | Damage |
|-----------------|-----------------|-------|--------|
| 22 | 25 | Tie | 0 |
| 24 | 24 | Tie | 0 |

### Step 7 — Draw Action Cards
Both players draw **2 action cards** from their personal action deck into hand.

### Step 8 — Reset Center Pool
All playing cards from both players' hands are discarded and shuffled back into the center pool. The pool is ready for the next round.

---

## 7. Between Rounds

| Resets | Carries Over |
|--------|-------------|
| Playing card hands (discarded → back to pool) | HP (until it hits 0) |
| Center pool (reshuffled from discards) | Unspent action cards |
| Who goes first (alternates) | — |

---

## 8. Winning a Game and the Match

- A **game** ends when one player's HP reaches 0 or below — that player loses the game
- HP cannot go below 0
- The first player to win **2 games** wins the **match**

---

## 9. Edge Cases

| Situation | Outcome |
|-----------|---------|
| Both players bust | Tie — no damage |
| Both players have equal totals (no bust) | Draw — play another round |
| Only one player busts | The busting player loses the round |
| Center pool is empty | Drawing is blocked — no one can draw playing cards that round |
| Pending card limit (10) reached | The new pending card is blocked and cannot be played until existing ones resolve |
| Heal modifier exceeds starting HP cap | Healing is capped at the game's starting HP — excess is wasted |

---

## 10. Open Questions 🚩

The following items are unresolved and need to be tracked:

- [ ] **Full action card list** — defining all action cards is the next game design task (follows this document)
- [ ] **Paper playtest** — playtest does not need to be recorded, but should be written up and documented as a playtest report
