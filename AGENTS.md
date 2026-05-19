# AGENTS.md — BlackJack Project Root

This file gives Codex full context for the BlackJack card game project.
Always read the relevant Resource files before working on any task.

---

## Folder Structure

```
BlackJackProject/
├── BlackJackMVP/              # Unity project (main codebase)
│   └── AGENTS.md              # Unity-specific guidance
├── Research/                  # Research sources and references
├── Resource/                  # Game context files — read these for project knowledge
│   ├── project/               # Project meta & admin
│   │   ├── project-conditions.md
│   │   ├── project-milestones.md
│   │   └── platforms-and-tech-stack.md
│   └── game-design/           # Game rules & mechanics
│       ├── game-overview.md
│       ├── card-types.md
│       ├── turn-and-round-rules.md
│       └── damage-system.md
├── skill.md                   # Workflow skill — patterns for PM and game design work
└── AGENTS.md                  # This file
```

---

## Context Files (Resource/)

### Project
| File | What it covers |
|------|---------------|
| `Resource/project/project-conditions.md` | Solo hobby project — no team cycles, no sprints, personal pace |
| `Resource/project/project-milestones.md` | All 9 milestones and their purposes |
| `Resource/project/platforms-and-tech-stack.md` | Android / iOS / Web targets, Unity setup, Linear |

### Game Design
| File | What it covers |
|------|---------------|
| `Resource/game-design/game-overview.md` | Game pitch, core loop, design pillars |
| `Resource/game-design/card-types.md` | Playing cards, action cards, deck composition, effects |
| `Resource/game-design/turn-and-round-rules.md` | Turn flow, actions, showdown sequence, pending card rules |
| `Resource/game-design/damage-system.md` | Damage formula, best-of-3 HP scaling, bust edge cases, heal cap |

---

## Quick Game Summary

- **Genre:** 1v1 deck-building card game inspired by Blackjack
- **Format:** Best of 3 games (10 / 15 / 20 HP per game)
- **Players:** 2 players per room, versus each other
- **Win condition:** Reduce opponent's HP to 0 within a game; first to win 2 games wins the match
- **Turn actions:** Use action cards (optional), then **Draw/Hit** (ends your turn → opponent goes) OR **Stand/Pass** (locks you out for the round — no further actions, no Defend)
- **Round ends:** Both players Stand → pending cards resolve → reveal (modifiers trigger) → bust check → compare → damage → draw 2 action cards → discard playing cards back to pool
- **Bust:** Total > current target (default 21; action cards can change it) → lose the round; if both players bust, tie/no damage
- **Draw:** Equal totals or both players bust → play another round
- **First player:** Random at game start, alternates each round
- **Card types:** Playing cards (value + optional modifier, triggers at Reveal) and Action cards (immediate or pending)
- **Playing card deck:** 14 cards per player — 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, Ace; 1 = value 1 (fixed), Ace = value 11 (fixed), J/Q/K = value 10; no flexible dual-value mechanic
- **Action deck:** Each player builds own deck (max 30); starts with 4, draws 2 per round; used cards removed permanently; unspent cards carry between games
- **Center pool:** P1 contributes 6 cards (chosen), P2 contributes 8 cards (chosen); revealed before first round; resets each round from discards
- **Heal cap:** Health modifiers cannot restore HP above the game's starting HP (10 / 15 / 20)
- **Pending cards:** Max 10 in front of a player; blocked if full; resolve at end of round before Reveal
- **Platforms:** Android, iOS, Web (Unity)

---

## Linear Project

- **Team:** 11TT
- **Project:** Black Jack - First game
- **Issue format:** `[TaskType] - Name of issue`
- **Task types:** Feature, Bug, Chore, Research
- **Solo project** — no cycles, no sprints, milestones only

For Unity-specific guidance (packages, build steps, folder conventions), see `BlackJackMVP/AGENTS.md`.
For workflow patterns (Linear + game design), see `skill.md`.

## Imported Claude Cowork project instructions

this is unity game project,

the structure folder should be
- BlackjackMVP (for MVP1 unity project)
- Research (for all research source)
- Resource (resource for context)

Another context come from "https://linear.app/11tt/project/black-jack-first-game-9a0d4a1d2cb9/overview" Linear
