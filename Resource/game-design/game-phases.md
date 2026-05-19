# Game Phases

A complete breakdown of every phase in a match, from lobby to match end.

---

## Phase 1 — Pre-Match Setup

1. **Deck Building** — Each player builds their personal action card deck (max 30 cards) before entering matchmaking.
2. **Matchmaking** — Player is matched with one opponent (1v1).
3. **First Player Selection** — A coin flip randomly decides who goes first. This player is **P1** for the entire match's pool contribution, but first-turn order alternates each round.

---

## Phase 2 — Game Setup (runs at the start of each game)

4. **Pool Contribution** — Both players choose which playing cards to put into the shared center pool:
   - P1 contributes **6 cards** (from their 14-card personal playing deck)
   - P2 contributes **8 cards**
   - Total pool: **14 cards**, revealed face-up to both players before the first round begins
5. **Draw Starting Action Cards** — Each player draws **4 action cards** from their personal action deck into their hand.

> HP per game escalates: Game 1 = 10 HP, Game 2 = 15 HP, Game 3 = 20 HP

---

## Phase 3 — Round Start

6. **Draw Playing Cards** — Each player draws **2 playing cards** from the center pool:
   - 1st card: **face-up** (visible to opponent)
   - 2nd card: **face-down** (hidden in hand)

---

## Phase 4 — Turn Phase (repeats until both players pass)

7. **Active Player's Turn** — The active player may perform any of the following actions, any number of times, in any order:
   - **Draw** — draw a playing card from the center pool (blocked if pool is empty)
   - **Use Action Card** — play one or more action cards from hand
   - **Pass** — end their turn, passing to the opponent

8. **Opponent's Turn** — The opponent now becomes the active player and takes their turn using the same 3 actions.

9. **Round Ends** — When both players pass consecutively, the round moves to the Showdown.

---

## Phase 5 — Showdown

Triggered when both players pass. Resolved in this order:

1. **Pending action cards resolve** — all pending cards in front of each player trigger in the order they were placed. Players can no longer respond.
2. **Reveal** — both players reveal their full hand total. Playing card modifiers (value and health) trigger now.
3. **Bust check** — if only one player's total exceeds their current target, that player loses the round. If both players bust, the round is a tie with no damage.
4. **Compare** — if neither player busted, the player closest to their current target wins the round.
5. **Draw condition** — if both totals are equal without busting, or if both players bust, the round is a draw/tie. No damage is dealt; a new round begins immediately.
6. **Damage** — the losing player takes damage: `damage = |winner total − loser total|`

---

## Phase 6 — Round Reset

After the showdown:

7. **Draw 2 action cards** — both players draw 2 action cards from their personal decks into hand.
8. **Reset center pool** — all playing cards from both players' hands are discarded and shuffled back into the center pool.
9. **Swap first turn** — the player who went second last round now goes first next round.

→ Return to **Phase 3** for the next round.

---

## Phase 7 — Game End

- If a player's HP drops to **0 or below**, they lose the current game.
- The winner earns **1 win token**.
- A new game begins → return to **Phase 2** (new pool contribution, HP resets to that game's starting value).

---

## Phase 8 — Match End

- **First player to collect 2 win tokens wins the match.**
- The match can last 2 or 3 games (best of 3, first to 2 wins).

---

## Quick Reference Flow

```
Build Deck → Matchmaking → Coin Flip
→ [Game Start] Pool Contribution → Draw 4 Action Cards
→ [Round Start] Draw 2 Playing Cards (1 up / 1 down)
→ [Turns] Draw / Action Card / Pass  ↔  Opponent Turn
→ [Showdown] Pending → Reveal → Bust → Compare → Damage
→ [Reset] Draw 2 Action Cards → Cards back to Pool → Swap Turn
→ Repeat rounds until HP ≤ 0
→ Win token earned → New game or Match over
→ First to 2 win tokens wins
```
