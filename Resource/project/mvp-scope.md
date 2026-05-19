# MVP Scope — v1

**Decision date:** 2026-05-17
**Linked issue:** [11T-19](https://linear.app/11tt/issue/11T-19/feature-define-mvp-feature-scope-what-ships-v1)

---

## MVP Definition

**MVP v1** is the smallest playable version of the game that demonstrates the full BlackJack card game loop end-to-end: two players join a match, build a center pool, take turns drawing and playing action cards, resolve showdowns, take damage, and complete a best-of-3 match — shipped on **Web (WebGL) and Android**.

Cosmetics, ranked matchmaking, monetisation, and social features are all explicitly deferred post-launch.

---

## Platform Targets

| Platform | v1 Status |
|----------|-----------|
| Web (WebGL) | ✅ Ship |
| Android | ✅ Ship |
| iOS | ⏳ Post-v1 (Deployment milestone) |

---

## MoSCoW Feature Breakdown

### 🟥 Must Have — core loop, not shippable without these

| Feature | Notes |
|---------|-------|
| 1v1 online match (2 players per room) | Core experience |
| Personal playing card deck (11 cards: 2–10, J/Q/K, Ace) | Card value system |
| Shared center pool (P1 contributes 5, P2 contributes 6) | Pool selection UI needed |
| Round draw (2 cards from pool — 1 face-up, 1 hidden) | |
| Turn actions: Draw, Use Action Card, Pass | |
| Showdown sequence (pending resolve → reveal → bust check → compare → damage) | Full 8-step sequence |
| Best of 3 format (10 / 15 / 20 HP per game) | Match structure |
| Damage formula (loser takes difference of totals; bust edge cases) | |
| Action card deck (max 30, start 4, draw 2/round, permanent removal) | |
| Action cards: Force Draw (pending) and Defend (immediate) | Minimum 2 action cards |
| Pending card limit (max 10 pending cards in front of a player) | |
| Ace flexible value (1 or 11 — auto-resolves to avoid bust) | |
| Playing card modifiers triggering at Reveal phase | Value and health modifier types |
| Game-over state (HP hits 0 → game ends) | |
| Match-over state (first to win 2 games wins the match) | |
| Simple room join (code-based or quick match queue) | |
| Basic game UI (HP bars, hand, center pool, pending card zone, action hand) | |
| Web (WebGL) build | Primary launch platform |
| Android build | Secondary launch platform |

### 🟧 Should Have — strong value, include if feasible

| Feature | Notes |
|---------|-------|
| Deck builder UI (browse pool, save deck before match) | Pre-match deck selection |
| Full center pool reveal at game start (both players see all 11 pool cards) | |
| Draft mechanic (pick up modifier card from pool on your turn) | |
| Card modifier system — expanded modifier list | As defined in Game Design milestone |
| At least 5 total action cards | More variety per match |
| Round history (show previous round totals/results) | QoL |

### 🟨 Could Have — nice-to-have, defer if tight

| Feature | Notes |
|---------|-------|
| Card animations (play, reveal, damage) | Polish |
| Sound effects (card play, bust, win/loss) | Polish |
| Match replay | |
| Simple player profile / display name | |
| Reconnect handling (grace period if disconnected mid-match) | |

### ⬛ Won't Have (post-MVP) — explicitly out of scope for v1

| Feature | Reason deferred |
|---------|----------------|
| Ranked / ELO matchmaking | Needs player base first |
| Cosmetics (card skins, avatars, tables) | Post-launch monetisation |
| Daily missions / progression | Live-ops feature |
| In-app purchases / monetisation | Post-launch |
| iOS App Store submission | Targeted in Deployment milestone after validation |
| Friend lists, chat, social features | Post-launch |
| Leaderboards | Post-launch |
| Additional game modes (e.g. solo vs AI, tournament) | Post-launch |
