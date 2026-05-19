# Research: Mobile 1v1 Deck-Building Card Game Market

**Date:** 2026-05-17
**Related issue:** 11T-57

---

## Summary

The mobile card game market is large, competitive, and dominated by a few giants (Clash Royale, Marvel Snap, Hearthstone). However, all dominant players are either complex CCGs or real-time action games — the strategic, turn-based 1v1 card game with a simple number anchor (like Blackjack) is underrepresented. Fast session lengths (3–5 minutes) are the single biggest success factor for mobile card games.

---

## Market Comparators

### 1. Marvel Snap (Android / iOS / PC — Second Dinner, 2022)
- **Format:** 1v1. 12-card decks. 6 turns. ~3 minutes per match.
- **Deck building:** Build before match. Cards unlocked via progression.
- **Session length:** ~3 minutes — designed explicitly for mobile commutes.
- **Monetization:** Cosmetics-first. Generous to free players but ARPDAU is the lowest among top mobile CCGs (struggled in 2025).
- **Strengths:** Best-in-class UX for mobile. Simultaneous turns = no waiting. Fast, readable, beautiful.
- **Weaknesses:** Monetization underperformed. Card acquisition can feel slow for new players.
- **Key lesson:** **Short session length + simultaneous turns = mobile gold.** But generosity alone doesn't sustain revenue.

---

### 2. Clash Royale (Android / iOS — Supercell, 2016)
- **Format:** 1v1 real-time tower defense with cards. ~3 minute matches.
- **Deck building:** 8-card decks built before match.
- **Session length:** ~3 minutes.
- **Monetization:** Chest timers, battle pass, card upgrades — aggressive but effective. Still generating strong revenue in 2026 (~10 years old).
- **Strengths:** Real-time action creates urgency and excitement. Massive player base (500M+ downloads). Competitive ladder with strong retention.
- **Weaknesses:** Real-time execution skill gap creates frustration for casual players. Pay-to-win perception.
- **Key lesson:** Real-time 1v1 with ~3-minute matches is a proven formula. Competitive ladder = long-term retention.

---

### 3. Hearthstone (Android / iOS / PC — Blizzard, 2014)
- **Format:** 1v1 turn-based. 30-card decks. ~10–20 minutes per match.
- **Deck building:** Full pre-built decks from collected cards.
- **Session length:** 10–20 minutes — too long for pure mobile, works better on PC/tablet.
- **Monetization:** Card packs, expansions, battle pass. Proven over 10+ years.
- **Strengths:** Deep strategic gameplay. Huge card pool. Strong esports scene.
- **Weaknesses:** Long session length hurts mobile retention. Pay-to-win criticism. Steep learning curve.
- **Key lesson:** Deep card games work but need short-form mode for mobile. Our best-of-3 format needs to target ≤10 minutes total.

---

### 4. Legends of Runeterra (Android / iOS / PC — Riot, 2020)
- **Format:** 1v1 turn-based. Complex attack/block system.
- **Session length:** ~15–20 minutes.
- **Monetization:** Very generous free-to-play. However, the game was sunset for PvP in 2024 due to low player count.
- **Key lesson:** Generous monetization + complex mechanics = low retention. **Complexity is a retention killer on mobile.** Our Blackjack anchor avoids this.

---

### 5. Pokémon TCG Pocket (Android / iOS — Creatures/DeNA, 2024)
- **Format:** 1v1. Simplified Pokémon TCG rules. ~5 minutes per match.
- **Deck building:** 20-card decks. Simplified rules vs. physical TCG.
- **Session length:** ~5 minutes.
- **Monetization:** Pack opening as core loop. Cosmetics. Extremely successful launch.
- **Strengths:** IP-driven. Simplified rules welcome newcomers. Pack opening is satisfying.
- **Key lesson:** Simplifying a complex card game for mobile works extremely well. Our Blackjack rules are already universally known — even better starting point.

---

### 6. Yu-Gi-Oh! Master Duel (Android / iOS / PC — Konami, 2022)
- **Format:** 1v1. Full TCG rules. Complex.
- **Session length:** 10–30 minutes.
- **Strengths:** Authentic rules attract hardcore fans. Regular tournaments.
- **Weaknesses:** Extremely complex. Poor new player experience. Long sessions.
- **Key lesson:** Hardcore card games have an audience, but mobile is not their home. **Accessibility wins on mobile.**

---

## Key Findings

| Finding | Implication for our game |
|---------|--------------------------|
| **3–5 minute session length is the mobile sweet spot** | Our best-of-3 format must target ≤10 min total. Individual games should feel fast. |
| **Complexity is a retention killer on mobile** | Blackjack's universal "closest to 21" anchor is a major asset — zero rules onboarding needed |
| **1v1 PvP drives long-term retention** | Competitive ladder / ranked play should be planned (even if not in MVP) |
| **Simultaneous turns reduce wait time (Marvel Snap)** | Worth exploring if our alternating turn model feels slow in playtesting |
| **Generous monetization alone doesn't work (LoR, Snap)** | Cosmetics-first is fine but needs spend depth somewhere |
| **The 2024–2025 market rewarded novelty (Balatro, TCG Pocket)** | Our 1v1 Blackjack PvP angle is novel enough to stand out |

---

## Market Opportunity

The mobile card game market has a clear gap:
- **Too complex:** Hearthstone, Yu-Gi-Oh, LoR
- **Too simple:** RogueJack mobile, casual Blackjack apps
- **No Blackjack-based 1v1 PvP:** zero competitors in this exact space

Our game targets the **strategic-but-accessible** middle ground with a universally known mechanic (Blackjack) and the engagement of real human opponents.

---

## Target Audience

- Age 18–35
- Casual-to-mid-core mobile gamers
- Players who know Blackjack (broad demographic)
- Fans of Marvel Snap / Clash Royale who want something fresh
- Commuters / short session players

---

## Platform Recommendation

- **Android + iOS:** Primary. Largest audience, where the market lives.
- **Web:** Good for cross-play and accessibility. Low extra cost in Unity (WebGL build).
- Prioritise Android first (lower barrier to publish than iOS).
