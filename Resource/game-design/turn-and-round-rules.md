# Turn Structure & Round Rules

---

## Match Format — Best of 3

A full match is **best of 3 games**. First player to win 2 games wins.

| Game | Starting HP |
|------|------------|
| Game 1 | 10 HP |
| Game 2 | 15 HP |
| Game 3 | 20 HP |

HP resets at the start of each new game. Unspent action cards carry over between games; used action cards do not.

---

## Turn Structure

- Each game is divided into **rounds**, and each round is divided into **turns**
- At the start of each game, the **first player is selected randomly** (coin flip or equivalent)
- **First player alternates each round** — the player who went second last round goes first next round
- A player's turn ends either by **Drawing** or by **Standing**
- Some action cards may **end the turn immediately** without the player choosing to draw or stand

### Actions on Your Turn

On your turn you may **use any number of action cards** first, then must end your turn with one of two choices:

| Action | Description |
|--------|-------------|
| **Use Action Card** | Play one or more action cards from your action hand (can be done before drawing or standing) |
| **Draw (Hit)** | Draw one playing card from the shared center pool → **immediately ends your turn**; the opponent goes next. Blocked if pool is empty. |
| **Stand (Pass)** | Declare you are done for the round → **locks you out for the rest of the round**; you cannot take any further actions, including playing Defend cards |

> This mirrors the Blackjack **Hit / Stand** decision. You draw one card per turn — drawing is not free; it hands the initiative to your opponent.

### Turn Flow Within a Round

1. Active player uses action cards (optional), then either **Draws** or **Stands**
2. **If they Draw:** turn moves to the opponent. Repeat from step 1.
3. **If they Stand:** they are locked for the round. The opponent continues taking turns (draw or stand at will, one draw per turn) until they also Stand.
4. **When both players have Stood**, the round ends → Showdown.

> Once a player has Stood, they watch passively. If the active opponent Draws, that ends the opponent's turn too — but since the first player already Stood, the opponent simply goes again next.

### Action Card Resolution

Action cards resolve in one of two ways:

#### Immediate
The effect happens **right away** when played — the opponent has no chance to respond.

> Example: Player 1 plays **Heavy Draw** → the opponent immediately draws 2 cards from the center pool. No defend window.

#### Pending (placed in front of opponent)
The card is **placed visibly in front of the opponent**. It does not resolve during the turn.

- If the opponent **has not yet Stood**, they may use a **Defend-type action card** on their turn to cancel it
- If the opponent **has already Stood**, they are fully locked — they **cannot play Defend** and the pending card will resolve at end of round

> Example: Player 1 plays **Lure** → card appears in front of Player 2. If Player 2 hasn't Stood yet, they can play Defend on their next turn. If Player 2 already Stood, the card resolves automatically at Showdown.

Each action card's type (Immediate or Pending) is defined on the card itself.

> **Pending card limit:** A maximum of **10 pending action cards** can be placed in front of a player at any time. If the limit is reached, the new pending card is **blocked** — it cannot be played until existing ones are resolved or cancelled.

### Ending a Round

The round ends when **both players have Stood**. They do not need to Stand consecutively — once a player Stands they are locked regardless of what the opponent does.

---

## Round Resolution — The Showdown

A round ends when **both players pass their turn consecutively**.

Once the round ends, the following sequence occurs in order:

### Step 1 — Pending Action Cards Resolve
All pending action cards still in front of each player **resolve now**, in the order they were placed. Players can no longer respond with Defend at this point.

### Step 2 — Reveal
Both players reveal the **total value** of all cards in their hand. Playing card modifiers (value and health) **trigger now**.

### Step 3 — Bust Check
If a player's total **exceeds their current target**, they **immediately lose the round** — unless both players bust, which is a tie with no damage. The default target is 21, but action cards can change a player's target for the round.

### Step 4 — Compare
If neither player has busted, the player whose total is **closest to their current target** wins the round.

### Step 5 — Draw Condition
If both players have the **exact same total**, the round is a **draw** — no health is lost and a new round begins immediately.

### Step 6 — Damage
The losing player takes damage. See `damage-system.md` for the damage formula.

### Step 7 — Draw Action Cards
Both players draw **2 action cards** into their personal action hand.

### Step 8 — Reset Center Pool
All playing cards from both players' hands are **discarded** and **shuffled back into the center pool**. The pool is now ready for the next round.

---

## Between Rounds Summary

| What resets | What carries over |
|-------------|------------------|
| Playing card hands (discarded → back to pool) | Unspent action cards |
| Center pool (reshuffled from discards) | HP (until it hits 0) |
| Who goes first (alternates) | Pending cards already on board (resolved before reset) |

---

## Edge Cases

| Situation | Outcome |
|-----------|---------|
| Both players bust | Tie — no damage |
| Both players have equal totals without busting | Draw — play another round |
| Only one player busts | The busting player loses the round |
| Center pool is empty | Drawing is blocked — players cannot draw that round |
| Pending card limit (10) reached | New pending card is blocked — cannot be played |
