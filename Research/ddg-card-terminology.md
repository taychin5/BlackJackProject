# Research: Card Terminology from Dungeons & Degenerate Gamblers

> **Purpose:** Reference for 11T-62 (card action terminology) and 11T-63 (card list first draft)
> **Source game:** Dungeons & Degenerate Gamblers (Purple Moss Collectors, 2024)
> **Why this game:** Closest design relative — PvP Blackjack with a card layer on top

---

## 1. Card Attributes

Every card in D&DG has three attributes:

| Attribute | Description |
|-----------|-------------|
| **Value** | The numeric score contribution of the card (always an integer) |
| **Suit** | One of: Hearts, Diamonds, Spades, Clubs, Nothings, All Suits At Once |
| **Effect** | An additional property or action the card carries |

---

## 2. Effect Trigger Keywords (When an Effect Fires)

These are the timing conditions that appear on card text:

| Trigger | When it activates |
|---------|------------------|
| **On Play** | Immediately when the card is played from hand |
| **On Stand** | When the player whose side the card is on chooses to stand |
| **On Discard** | When this card is discarded (does NOT fire on a Quick Discard) |
| **On Tie** | When both players have stood and their scores are exactly equal |
| **On Taking Damage** | When the player whose side the card is on loses HP |
| **On Bust** | When the player's score exceeds the bust limit |

> **Design note:** Effect timings can be exploited — removing a card before it reaches the discard phase prevents the On Discard trigger from firing. This enables "single-use" cards to be reused by bouncing them before discard.

---

## 3. Suit Effects (Triggered on Winning Blackjack)

Suit bonuses activate when the player wins a hand (scores highest without busting):

| Suit | Bonus effect on winning blackjack |
|------|----------------------------------|
| **Hearts** | Heal HP equal to the card's value |
| **Diamonds** | Gain Chips equal to the card's value |
| **Spades** | Gain Shields equal to the card's value |
| **Clubs** | Add card's value to damage dealt |
| **Nothings** | No suit effect |
| **All Suits At Once** | All four suit effects combined |

---

## 4. Card Types

### Standard Playing Cards
- Numbered cards **2–10** — face value
- **Face cards** (J, Q, K) — default value of 10, but can be modified up or down
- **Ace** — value 11 (can be flexible / variable)
- **One (1)** — distinct from Ace; value is 1, not 11. Increasing a 1 to higher values does NOT convert it into an Ace

> Key design insight: **Face cards and value-1 cards are separate types.** Modifying a face card's value does not change its card type — a King modified to 11 is still a King, not an Ace.

### Special Card Types
| Type | Description |
|------|-------------|
| **Tarot Cards** | Powerful special cards earned at end-of-stage Tarot Readings |
| **Major Arcana** | Named tarot cards (The Fool, The Tower, Judgement, etc.) — each has upright and reversed versions with different effects |
| **Minor Arcana** | Tarot subset; no upright/reversed distinction |
| **Signature Cards** | Unique cards tied to specific gamblers/bosses; high-power, deck-defining |
| **Foil Cards** | A variant quality — held in hand and played manually (not drawn from deck). Act as a flexible "side-deck" |

---

## 5. Card Trait Keywords

These are properties a card can have that modify how it behaves:

| Trait | Description |
|-------|-------------|
| **Handy** | Card is held in hand and played manually at will; drawing it can never cause a bust |
| **Flexible** | Card has a variable value (e.g., 0 or 1); adapts automatically after Stand to protect the hand |
| **Locked** | Card is pinned to a player's field; cannot be moved without a targeted effect |
| **Foil** | Card is a hand card (side-deck); added to deck only when manually played |

> **Flexible cards** are considered very powerful because they auto-adjust after the player stands — if the opponent interferes with your score, flexible cards re-adapt to keep you from busting.
>
> **Handy cards** are also very strong — since they're played from hand, you always know what you're adding to your score and can never accidentally bust from drawing one.

---

## 6. Core Game Action Vocabulary

### Player Actions (what a player does each turn)

| Term | Definition |
|------|-----------|
| **Hit** | Draw another card from the deck to add to your hand |
| **Stand** | Stop drawing cards; lock in your current score. **Irreversible** — you cannot undo a Stand |
| **Bust** | Score exceeds the bust limit (default 21); in D&DG this sets your score to 0 (not automatic loss, but very bad) |
| **Blackjack** | Reaching exactly the maximum score without busting; triggers suit bonuses |
| **Exploit** | Spend Advantage to trigger an effect on any card currently on the table (your cards or opponent's) |

### Card Effect Actions (vocabulary used in card effect descriptions)

| Term | Definition |
|------|-----------|
| **Damage** | Deal HP loss to a target (self or opponent) |
| **Heal** | Restore HP to a target |
| **Shield** | Block incoming damage |
| **Draw** | Take the top card(s) from a deck |
| **Discard** | Move a card out of play; triggers On Discard effects |
| **Quick Discard** | Remove a card from play without triggering its On Discard effect |
| **Burn** | Permanently destroy and remove a card from the game |
| **Steal** | Take an opponent's card and add it permanently to your own deck for the match |
| **Clone / Copy** | Create a duplicate of a card and add it to a deck |
| **Transform** | Change a card's type, suit, or value permanently |
| **Lock** | Pin a card to a field so it cannot be moved without a targeted effect |
| **Bounce** | Return a card to the bottom (or top) of a deck without discarding it |
| **Add** | Put a new card into a deck |
| **Remove** | Permanently take a card out of a deck |
| **Reduce / Increase** | Change a card's value by a set amount |

---

## 7. Resource Types

| Resource | Description |
|----------|-------------|
| **HP / Health** | Player's life total; reach 0 and you lose |
| **Chips** | Currency spent at shops and events |
| **Advantage** | Resource spent to trigger Exploit effects on cards in play |
| **Score / Total** | The sum of all card values in the current hand |
| **Bust Limit** | The score threshold above which a player busts (default 21; can be modified by cards) |
| **Stand Value** | The score at which an AI opponent stops drawing (e.g. "Stands on 17") |

---

## 8. Deck Composition Terms

| Term | Definition |
|------|-----------|
| **Deck** | A player's personal card pool |
| **Hand** | Cards currently drawn and in play for the current round |
| **Deck size** | Total number of cards in a player's deck |
| **Thin deck** | A small deck that cycles quickly, enabling consistent combos |
| **Junk card** | A low-value or neutral card that clogs a deck without contributing meaningfully |
| **Signature card** | A powerful unique card that a deck's strategy is built around |

---

## 9. Notable Mechanics Unique to D&DG (vs. our game)

These exist in D&DG but are **not** in our game — listed so we deliberately avoid importing them:

| D&DG mechanic | Applies to our game? |
|---------------|---------------------|
| Suits with on-win bonuses (Hearts/Spades/Clubs/Diamonds) | ❌ Our cards have no suits |
| Chips as currency | ❌ No shop / economy layer in our game |
| Single-player vs. AI | ❌ Our game is PvP only |
| Tarot card categories (Major/Minor Arcana) | ❌ Our action cards don't use tarot |
| Ace as flexible (1 or 11) | ❌ Ace is fixed at 11 in our game |
| Roguelike dungeon progression | ❌ Not applicable to our format |
| Advantage resource | ❌ Not in our game |
| Foil / Handy card traits | ⚠️ Interesting — worth considering for future design |
| Flexible cards (variable value) | ⚠️ Interesting — worth considering for modifier design |

---

## 10. Terminology to Adopt for Our Game

Based on the research, these D&DG terms translate cleanly to our design:

| D&DG term | Our equivalent | Notes |
|-----------|---------------|-------|
| On Play | **On Play** | Matches our Immediate resolution type |
| On Stand / On Discard | **At Reveal** | Our equivalent trigger is the Reveal phase |
| Bust | **Bust** | Same meaning — total > 21 |
| Heal | **Heal** | Same concept, with our cap rule |
| Damage | **Damage** | Same formula concept |
| Draw | **Draw** | Same — take a card from the pool |
| Burn / Remove | **Remove** | Permanent card removal |
| Bounce | **Bounce** | Return card to pool without discard |
| Transform | **Modify** | We use modifiers rather than transforms |
| Stand | **Pass** | We use "Pass" for ending a turn; no stand mechanic in same form |
| Hand | **Hand** | Same |

---

## Sources

- [Cards — Dungeons and Degenerate Gamblers Wiki (Miraheze)](https://degenerategamblers.miraheze.org/wiki/Cards)
- [Card attributes — Fandom Wiki](https://dungeons-and-degenerate-gamblers.fandom.com/wiki/Card_attributes)
- [Effects — Dungeons and Degenerate Gamblers Wiki (Miraheze)](https://degenerategamblers.miraheze.org/wiki/Effects)
- [Dungeons & Degenerate Gamblers: 12 Beginner Tips — TheGamer](https://www.thegamer.com/dungeons-degenerate-gamblers-12-beginner-tips/)
- [Cheat Sheet for Gamblers — NineWiki](https://ninewiki.com/guide/dungeons-and-degenerate-gamblers-cheat-sheet-for-gamblers/)
- [All Cards List — gameplay.tips](https://gameplay.tips/guides/dungeons-degenerate-gamblers-all-cards-list.html)
- [Dungeons & Degenerate Gamblers — Wikipedia](https://en.wikipedia.org/wiki/Dungeons_%26_Degenerate_Gamblers)
