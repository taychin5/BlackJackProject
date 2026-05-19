# Card Types

There are two distinct card types in the game: **Playing Cards** and **Action Cards**.

---

## 1. Playing Cards

Playing cards are the foundation of each player's hand and contribute numeric values toward the showdown total.

### Card Values

| Card | Value |
|------|-------|
| 1 | 1 (fixed) |
| 2 – 10 | Face value (2, 3, 4 … 10) |
| J, Q, K | 10 |
| Ace | 11 (fixed) |

> **1 and Ace are distinct cards.** The 1 card always counts as 1; the Ace always counts as 11. There is no flexible dual-value mechanic.

### Deck Composition

Each player owns a personal deck of **14 cards** — one of each card type:

| # | Card | Value |
|---|------|-------|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 3 | 3 |
| 4 | 4 | 4 |
| 5 | 5 | 5 |
| 6 | 6 | 6 |
| 7 | 7 | 7 |
| 8 | 8 | 8 |
| 9 | 9 | 9 |
| 10 | 10 | 10 |
| 11 | J | 10 |
| 12 | Q | 10 |
| 13 | K | 10 |
| 14 | Ace | 11 |

> **No suits** — cards do not have symbols (♠ ♥ ♦ ♣). Only the card type, value, and any attached modifier matter.

### Shared Center Pool

At the start of each game, both players **choose** which cards to contribute to a **shared center pool** that both draw from:

| Player | Cards contributed to pool |
|--------|--------------------------|
| Player 1 (goes first) | 6 cards (player's choice) |
| Player 2 (goes second) | 8 cards (player's choice) |
| **Total pool** | **14 cards** |

- Before the first round begins, **all cards in the center pool are revealed** to both players
- Choosing which cards to put in the pool is a key strategic decision — players balance contributing strong cards vs. keeping them in hand

### Drawing Rules

- At the **start of each round**, each player draws **2 cards** from the shared center pool
- The **first card drawn is revealed face-up** to the opponent
- The **second card is kept hidden** in the player's hand
- There is **no hand size limit**
- If the center pool is **empty**, drawing is blocked — players cannot draw that round

### End of Round — Playing Card Discard

At the end of each round (after showdown):
- All playing cards in each player's hand are **discarded**
- Discarded playing cards are **shuffled back into the center pool**
- The center pool resets and is ready for the next round's draws

### Playing Card Modifiers

Playing cards can have a **modifier attached** that alters either the **card's own value** or the **player's health**. Modifiers trigger during the **Reveal phase** of the showdown. A plain card with no modifier is just its numeric value.

| Modifier Type | When it triggers | What it does | Example |
|---------------|-----------------|-------------|---------|
| **Value modifier** | Reveal phase | Adds or decreases the card's own numeric value | A 7 with +2 → counts as 9 at showdown |
| **Health modifier** | Reveal phase | Adds or removes HP from the player who holds it | A 5 with "heal +2" → player gains 2 HP at reveal |

> The full modifier list will be defined during the Game Design milestone.

### Draft Mechanic
- When a playing card in the center pool has a modifier attached, a player may choose to **draft** (pick up) that card into their hand on their turn
- The face-up first card each round creates a public drafting opportunity — both players can see it and decide to take it

---

## 2. Action Cards

Action cards are a separate card type that **interact with players** — they do not contribute to the showdown total. Each player builds and brings their own action card deck to the game, creating a personal playstyle.

Action cards can target:
- **Yourself** — give yourself an advantage
- **The enemy** — disrupt or damage the opponent
- **Both players** — affect the whole board state

### Action Card Deck

Each player builds their own personal action card deck **before the match**:

| Rule | Detail |
|------|--------|
| Max deck size | 30 action cards |
| Starting hand | 4 action cards (dealt at game start) |
| Draw per round | 2 action cards drawn after each showdown |
| Used cards | **Permanently removed from the game** — not recycled |
| Between games | Unspent action cards **carry over** to the next game in the match |
| Between games | Used (removed) cards do **not** come back — your deck depletes across the match |

> Building your action deck before the match is a core part of player identity — the deck defines your playstyle and combo potential.

### Action Card Resolution Types

Every action card has one of two resolution types:

| Type | How it works |
|------|-------------|
| **Immediate** | Effect triggers instantly when played — opponent cannot respond |
| **Pending** | Card is placed visibly in front of the opponent — they can respond with a Defend-type card on their next turn, or take the effect. Max **10 pending cards** in front of a player at once. If the limit is reached, the new pending card is **blocked** |

### When Pending Cards Resolve

Pending cards do **not** resolve during the turn. They resolve at the **end of the round**, during Step 1 of the Showdown sequence — before the Reveal phase. See `turn-and-round-rules.md` for the full sequence.

### Known Action Cards

| Action Card | Target | Resolution | Effect |
|-------------|--------|------------|--------|
| Force Draw | Enemy | Immediate | Opponent immediately draws 1 card from the center pool. |
| Heavy Draw | Enemy | Immediate | Opponent immediately draws 2 cards from the center pool. |
| Go to 20 | Self | Immediate | Change your target and bust limit from 21 to 20 for this round. |
| Go to 22 | Self | Immediate | Change your target and bust limit from 21 to 22 for this round. |
| Go to 24 | Self | Immediate | Change your target and bust limit from 21 to 24 for this round. |
| Defend | Self | Immediate | Removes one pending action card placed in front of you |

> More action cards will be defined during the Game Design milestone.

### Round Flow with Action Cards

1. Round plays out — players draw playing cards, take turns, use action cards, pass
2. Showdown resolves (pending cards → reveal → bust → compare → damage)
3. **Both players draw 2 action cards** → added to personal action hand
4. Playing cards discarded → shuffled back into center pool
5. Next round begins
