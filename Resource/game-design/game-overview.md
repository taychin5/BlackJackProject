# Game Overview

## What is this game?

**BlackJack Card Game** is a 1v1 online deck-building card game inspired by Blackjack.

Two players face each other in a real-time turn-based match, drafting cards, building their hand, and using powerful skill cards to outmaneuver their opponent. The goal is to deplete the opponent's health to zero before yours runs out.

Unlike traditional Blackjack, players are active architects of their own deck — attaching buffs to playing cards and deploying skill cards to swing momentum. Every match is a fresh strategic puzzle.

## Core Loop

1. Two players join a room — match is **best of 3 games**
2. Each game starts with equal HP (Game 1: 10HP, Game 2: 15HP, Game 3: 20HP)
3. A first player is selected randomly (coin flip) at the start of each game
4. Players take turns playing cards, using skills, or passing
5. When both players pass, a showdown determines who wins the round
6. The round loser takes damage equal to the difference of totals; play continues until one player's HP hits 0
7. First to win 2 games wins the match

## Key Design Pillars

- **Deck-building** — players actively draft and shape their hand during the match
- **Familiar yet strategic** — Blackjack's "closest to 21" rule provides a universal anchor
- **Skill expression** — skill cards create meaningful decisions and counterplay
- **Fast matches** — 1v1 format keeps games tight and competitive
