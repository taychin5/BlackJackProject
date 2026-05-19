# Research: Trump Cards from Resident Evil 7 — "21" DLC

> **Purpose:** Reference for 11T-65 (action card list first draft)
> **Source game:** Resident Evil 7: Biohazard — Banned Footage Vol. 2 (2017)
> **Why this game:** PvP Blackjack minigame with action cards ("Trump Cards") layered on top — most direct design reference for our action card system

---

## 1. Core Game Rules (for context)

| Rule | Detail |
|------|--------|
| Deck | 11 cards (numbered 1–11), no duplicates, shared between both players |
| Hidden info | Each player has one face-down card; all others are face-up |
| Turn actions | Hit (draw a card) or Stay (end turn) |
| Win condition | Closest to 21 without busting |
| Both bust | Lower total wins |
| Trump cards | Special action cards played during a turn to apply effects |

> **Key design insight:** Only 11 cards in the shared deck — players always know (via elimination) which cards remain. This makes information and draw control extremely powerful, which is why so many Trump cards revolve around drawing specific cards.

---

## 2. Full Trump Card List

### Draw Manipulation
Cards that control what gets drawn from the deck.

| Trump Card | Effect |
|-----------|--------|
| **Perfect Draw** | Draw the best possible card from the deck for yourself |
| **Love Your Enemy** | Give the opponent the best possible card from the deck |
| **3 Card / 5 Card / 6 Card** | Pull a specific numbered card (3, 5, or 6) directly from the deck |
| **Return** | Return your last drawn card back to the deck |
| **Exchange** | Swap one of your cards with one of the opponent's |
| **Remove** | Remove a specific card from the deck entirely this round |

---

### Score / Target Manipulation
Cards that change what "winning" means this round.

| Trump Card | Effect |
|-----------|--------|
| **Go for 17** | Changes the winning target from 21 to 17 for this round |
| **Go for 24** | Raises the winning target to 24 — allows drawing past 21 without busting |
| **Go for 27 / Go for 28** | Further raises the target — extreme high-risk rounds |

---

### Hand / Card Disruption
Cards that hurt the opponent's hand or deck position.

| Trump Card | Effect |
|-----------|--------|
| **Cursed** | Discard one of your own trump cards AND force opponent to draw the highest remaining card in the deck |
| **Black Magic** | Discard half your trump cards AND raise your stake to 10 AND help opponent draw the best possible card — an all-in desperation card |

---

### Round Control
Cards that alter or cancel the entire round.

| Trump Card | Effect |
|-----------|--------|
| **Oblivion** | Cancel the current round entirely and begin a new one — neither player wins or loses, regardless of hand state. Immediately discarded (cannot be Destroyed) |
| **Escape** | If this card is still on the table at end of round, the player who played it wins by forfeit — opponent "runs away" |
| **Dead Silence** | While this card is on the table, neither player can draw cards (including via trump effects). Lasts until destroyed or round ends |

---

### Trump Card Interaction
Cards that interact with other trump cards.

| Trump Card | Effect |
|-----------|--------|
| **Destroy** | Destroys the last trump card played by the opponent that is still on the table. Does NOT affect immediately-discarded cards (like Oblivion) |
| **Destroy+** | Stronger version of Destroy |
| **Destroy++** | Strongest version — destroys opponent's persistent trump card |
| **Conjure** | Draw 2 trump cards into your hand. Counter-effect: raises your own bet by 1 |

---

### Stake / Bet Manipulation
Cards that affect how much damage losing costs.

| Trump Card | Effect |
|-----------|--------|
| **Shield** | Protects against an opponent raising your stake/bet this round |
| **Shield+** | Stronger protection against stake raises |
| *(Raise Bet — opponent cards)* | Some opponent-exclusive cards raise your stake, making a loss more punishing |

---

## 3. Trump Card Categories Summary

| Category | What it does | Cards |
|----------|-------------|-------|
| **Draw control** | Get good cards, give bad ones, return or remove cards | Perfect Draw, Love Your Enemy, 3/5/6 Card, Return, Exchange, Remove |
| **Target change** | Shift the winning number up or down | Go for 17, Go for 24, Go for 27/28 |
| **Disruption** | Force opponent into a bad position | Cursed, Black Magic, Dead Silence |
| **Round cancel** | Void or escape the current round | Oblivion, Escape |
| **Counter** | Remove opponent's active trump cards | Destroy, Destroy+, Destroy++ |
| **Deck building** | Draw more trump cards | Conjure |
| **Defense** | Protect against bet raises | Shield, Shield+ |

---

## 4. Key Design Observations

**Persistent vs. instant effects**
RE7 distinguishes between trump cards that are immediately discarded (like Oblivion — can't be countered) and those that stay "on the table" (like Dead Silence — can be Destroyed). This is essentially our **Immediate vs. Pending** system already in our design.

**Counter-play ecosystem**
Destroy cards counter persistent trumps. Shield counters bet-raise trumps. This creates a layered decision: "Do I play my trump now and risk it being destroyed, or wait?"

**Information as power**
Because the deck only has 11 cards and no duplicates, knowing which cards remain is a core skill. Cards like Perfect Draw and 3 Card are extremely powerful because you can call the exact card you need when you've counted the deck.

**All-in cards exist**
Black Magic trades your trump hand for a huge swing. Oblivion saves you from a losing round but burns the win too. These high-risk, high-consequence cards create dramatic moments.

**Target shifting is a full category**
Go for 17 / 24 / 27 change the *rules of the round* rather than the cards. This lets a losing player flip the situation — if your opponent has 20 and you have busted at 22, playing Go for 24 means you now win.

---

## 5. Terminology We Can Adapt

| RE7 term | Our equivalent | Notes |
|----------|---------------|-------|
| Trump Card | **Action Card** | Already our term |
| Hit | **Draw** | Already our term |
| Stay | **Pass** | Already our term |
| Bust | **Bust** | Same |
| Persistent trump (stays on table) | **Pending** | Already our Pending mechanic |
| Instant trump (immediately discarded) | **Immediate** | Already our Immediate mechanic |
| Destroy | **Cancel / Counter** | We have Defend; could expand |
| Return | **Return** | Good direct borrow — return a card to the pool |
| Exchange | **Swap** | Interesting — swap cards between hands |
| Go for X (change target) | **Not in our game** | Our target is always 21; changing it would be a large design addition |
| Stake / Bet | **Not in our game** | We use HP directly, not a betting layer |

---

## 6. Action Card Ideas for Our Game (Inspired by RE7)

These are seeds for 11T-65, filtered to fit our PvP Blackjack design:

| Idea | Based on | Effect in our game |
|------|----------|-------------------|
| **Perfect Draw** | Perfect Draw | Draw the highest-value card remaining in the center pool |
| **Return** | Return | Put your last drawn playing card back into the center pool |
| **Swap** | Exchange | Exchange one playing card in your hand with one in the opponent's hand |
| **Silence** | Dead Silence | While this Pending card is in front of a player, they cannot draw from the center pool. Defend to cancel. |
| **Void** | Oblivion | Cancel the current round — no damage dealt, new round begins immediately. Immediate. |
| **Counter** | Destroy | Cancel a Pending action card in front of you (stronger than Defend — can also cancel from your own field). |
| **Lure** | Love Your Enemy | Force the opponent to draw the highest-value card remaining in the pool. Pending. |
| **Discard** | Remove | Remove a playing card from the center pool this round — it goes out of play until pool resets. |

---

## Sources

- [21 — Resident Evil Wiki (Fandom)](https://residentevil.fandom.com/wiki/21)
- [Trump Cards — Resident Evil Wiki (Fandom)](https://residentevil.fandom.com/wiki/Trump_cards)
- [RE7 21 DLC Survival+ Guide — Steam Community](https://steamcommunity.com/sharedfiles/filedetails/?id=3117570169)
- [21 - Counting Cards Guide — Steam Community](https://steamcommunity.com/sharedfiles/filedetails/?id=3626047892)
- [The Deadliest Game of Blackjack — Retromash](https://retromash.com/2021/02/22/the-deadliest-game-of-blackjack-ever-resident-evil-7-21-dlc/)
- [How to Win at 21 — Stevivor](https://stevivor.com/guides/resident-evil-7-guide-how-to-win-at-21-inside-banned-footage-vol-2/)
- [21 Trump Card Tactics — CheatCC](https://www.cheatcc.com/guides/resident-evil-7-biohazard-guide-walkthrough/dlc-8/21-trump-card-tactics/)
