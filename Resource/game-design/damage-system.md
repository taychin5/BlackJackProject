# Damage System

---

## Core Rule

Damage dealt to the losing player equals the **absolute difference between the two players' card totals**.

```
damage = | winner_total - loser_total |
```

---

## Examples

| Winner Total | Loser Total | Damage Dealt |
|-------------|------------|--------------|
| 19 | 14 | 5 |
| 21 | 18 | 3 |
| 20 | 20 | 0 (draw, no damage) |

## Bust Examples

When the loser busts (total > 21), the same formula applies using the actual totals:

| Winner Total | Loser Total (bust) | Damage Dealt |
|-------------|-------------------|--------------|
| 18 | 23 | 5 |
| 15 | 26 | 11 |

## Both Players Bust

If both players bust, the round is a **tie**. No player takes damage, regardless of which player is further above 21.

| Player A Total (bust) | Player B Total (bust) | Outcome | Damage |
|----------------------|-----------------------|-------|--------|
| 22 | 25 | Tie | 0 |
| 24 | 24 | Tie | 0 |

---

## Match Structure — Best of 3

A full match is **best of 3 games**. The first player to win 2 games wins the match.

Each game has a different starting HP, escalating the stakes:

| Game | Starting HP | Feel |
|------|------------|------|
| Game 1 | 10 HP | Fast, punchy — high variance opener |
| Game 2 | 15 HP | Mid-length, more room to play |
| Game 3 | 20 HP | Decisive final, most strategic |

HP resets to the game's starting value at the start of each new game.

### Expected rounds per game (based on typical damage of 3–5)

| Game | HP | Avg rounds |
|------|----|-----------|
| 1 | 10 | 2–4 rounds |
| 2 | 15 | 3–5 rounds |
| 3 | 20 | 4–7 rounds |

### Match End Condition

A game ends when a player's health reaches **0 or below**. Health cannot go below 0. The player at 0 HP loses that game. First to win 2 games wins the match.

---

## Health Modifier Cap

Health modifiers on playing cards (e.g. "heal +2") **cannot restore HP above the game's starting HP**.

```
current HP + heal amount  ≤  starting HP for this game
```

| Game | Starting HP (cap) | Example |
|------|------------------|---------|
| Game 1 | 10 HP | At 9 HP + heal 3 → capped at 10 HP |
| Game 2 | 15 HP | At 13 HP + heal 5 → capped at 15 HP |
| Game 3 | 20 HP | At 18 HP + heal 4 → capped at 20 HP |

> HP can never exceed the starting value of the current game, regardless of how much healing is applied.
