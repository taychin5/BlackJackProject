# UI Screenshot References — Style A+B
**Project:** BlackJack Card Game  
**Date:** 2026-05-19  
**Style target:** Neon Retro / Dark Casino (A) + Dark Fantasy / Noir (B)

---

## How to Use This Document

This document collects what each reference game does visually and *why it works* — specifically filtered for what's relevant to building the Blackjack game UI. Each section ends with a "Steal this" summary of the most applicable techniques.

---

## 1. Balatro — Primary Reference (Style A)

**Why it's the strongest reference:** Balatro is a poker-inspired, numbers-driven card game with a dark casino aesthetic. It solved many of the same problems this game faces — how to make numerical totals feel exciting, how to keep a card table readable, how to make card reveals feel rewarding.

### Screenshot Gallery
Browse these for visual reference:
- [Game UI Database — Balatro](https://www.gameuidatabase.com/gameData.php?id=1935) — annotated UI screenshots by screen type
- [MobyGames — Balatro Screenshots](https://www.mobygames.com/game/217980/balatro/screenshots/) — in-game gallery
- [ASO Screenshot Gallery](https://www.appshot.gallery/app/balatro) — mobile store screenshots (portrait layout)
- [80.lv — Balatro Card Shaders Recreated in Unity](https://80.lv/articles/balatro-s-card-movements-shaders-recreated-in-unity) — Unity implementation breakdown

### Visual System Breakdown

**Background:**
- Standard dark green (#1a4a2a range) — classic casino felt color, acts as a "dark cool-toned backdrop" that makes saturated foreground elements pop
- Dynamically changes when context shifts (Boss Blind = different color, Booster Pack = different texture) — the background itself communicates game state

**Layout zones (clear separation):**
```
[TOP]    — Status zone: blinds, score target, run info
[LEFT]   — Information zone: jokers, consumables
[BOTTOM] — Interaction zone: hand cards, play/discard buttons
```

**CRT / Retro Effects:**
- Edge distortion simulating CRT monitor curvature
- Scanlines and moiré patterns (horizontal strobe effect)
- Pixelated edges on UI text, card outlines, illustrations
- All post-processing — achieved with shaders, not individual art assets

**Card design:**
- Playing cards: clean, readable — standard face values, high contrast
- Joker cards: 150+ unique illustrations; each card's art directly represents its mechanic (e.g., fragile cards use "Glass" texture that catches light; gold-generating cards use "Gold" texture)
- Material system: Gold, Glass, Foil, Holographic, Negative, Steel, Stone — each conveys rarity and function without text
- Hover reveals tooltip; cards never have too much text on the face

**Color palette (extracted from mod/wiki sources):**
| Role | Color | Hex |
|------|-------|-----|
| Chips (blue) | Electric blue | `#009cfd` |
| Multiplier (red) | Hot red | `#fd5f55` |
| Money / gold | Orange-amber | `#fda200` |
| Background | Dark gray-green | `#1a4a2a` approx |
| UI neutral | Dark gray | `#4f6367` |
| Text / cards | White | `#ffffff` |

**Scoring feedback:**
- Screen shake on big scoring
- Numbers tick up with escalating sound (number animation = dopamine loop)
- Each card and joker "steps forward" in sequence during scoring — creates rhythm
- High-density positive audiovisual feedback (fire effects, chip sounds, exponentially jumping numbers)
- Card draw/discard streaks (little motion trails) — makes the hand feel alive

**Interaction polish:**
- Cards can be played before the draw animation finishes
- Hitboxes are massive — you never mis-tap
- Animation runs independently of input — you don't wait for animations

### Steal This for the Blackjack Game
| Balatro Technique | Apply to Blackjack Game |
|---|---|
| Dark green felt background | Main table/board background |
| Layout zones (top/left/bottom) | Status top, cards center, actions bottom |
| Dynamic background on round end | Flash/shift color at showdown reveal |
| Number tick-up animation during scoring | Damage number + HP change animation |
| Card material = card type | Action cards get a distinct "material" look vs playing cards |
| Card step-forward during scoring | Each card highlights during reveal sequence |
| CRT post-processing (optional) | Add subtle scanline/vignette in Unity post-processing |

---

## 2. Inscryption — Secondary Reference (Style B)

**Why it's relevant:** Inscryption is the strongest example of dark aesthetic + card game. It solved the hard problem of making cards legible on a very dark, atmospheric background. Its cabin board design is a reference for the "lived-in, tactile table" feeling we want for Style B.

### Screenshot Gallery
- [RiotPixels — 63 Inscryption Screenshots](https://en.riotpixels.com/games/inscryption/screenshots/) — best collection of in-game board shots
- [SteamDB Screenshots](https://steamdb.info/app/1092790/screenshots/) — official high-res
- [Steam Community Screenshots](https://steamcommunity.com/app/1092790/screenshots/)
- [Daniel Mullins on the shader](https://x.com/DMullinsGames/status/1451601471003234314) — developer tweet with image of the signature effect

### Visual System Breakdown

**Core aesthetic:**
- "Haunted cartridge" — echoes 1990s Myst, Dragon Lore, The 7th Guest
- The goal was *unfaithful* retro-3D: deliberately lo-fi, not polished
- Everything is set inside a cabin — wooden table, candlelight, physical objects

**The signature shader:**
- Snaps dark colors to a defined palette but *leaves bright colors alone*
- Result: sharp shadows that blend seamlessly together, while lit cards remain fully legible
- This is the key to making a dark game readable — dark areas merge into flat shadow planes, bright areas stay crisp and detailed
- Achieved through post-processing, not per-asset art

**Board layout:**
- Physical table surface as the play area (not a flat UI plane)
- Cards sit on the table like real objects, with candlelight casting shadows
- Player hand at bottom, opponent lane at top, sacrificial zone in the middle
- Life counter uses a physical object (candles/teeth/bones) — not a bar

**Card design:**
- Heavy iconography / "Sigils" instead of text (text was hard to read on dark backgrounds)
- Card backs: dark etched pattern
- Face cards: hand-drawn, slightly sketchy illustration style
- Each card has an attack and health value displayed as icons/numbers in corners

**Color approach:**
- Earthy, muted base: dark browns, blacks, warm candlelight yellows
- Bright colors reserved for critical information only (attack value in red, health in teal/white)
- No neon — all warmth comes from candlelight simulation

### Steal This for the Blackjack Game
| Inscryption Technique | Apply to Blackjack Game |
|---|---|
| Shader: snap darks to palette, leave brights alone | Helps unify the dark table while keeping card faces crisp |
| Iconography over text on cards | Action cards: use icons for card type (Pending = hourglass icon, Immediate = lightning icon) |
| Physical-object life counter | Consider: HP displayed as gems/crystals, not just a number bar |
| Candlelight shadow blending | Subtle warm vignette around table edges (dark fantasy mood) |
| Card back: etched dark pattern | Card back design direction — dark with fine line work |

---

## 3. Darkest Dungeon — Atmosphere Reference (Style B)

**Why it's relevant:** The strongest example of a gothic, oppressive visual language applied to a game UI. It defines what high-contrast dark-themed game design looks like at its peak. Not a card game — but the color palette, typography, and damage communication are all directly applicable.

### Screenshot Gallery
- [GameSpot — Gothic Sensibilities of Darkest Dungeon](https://www.gamespot.com/articles/the-gothic-sensibilities-of-darkest-dungeon/1100-6424880/)
- [The Art of Darkest Dungeon](https://www.pointnthink.fr/en/the-art-of-darkest-dungeon/)
- Search: "Darkest Dungeon combat screenshot" on Google Images for labeled UI shots
- [Pinterest — Darkest Dungeon art style collection](https://www.pinterest.com/seanchelm/darkest-dungeon-art-style/)

### Visual System Breakdown

**Art influences:**
- Gustave Doré engravings — fine-line etching, heavy black
- Mike Mignola (Hellboy) — massive black shadow areas, graphic silhouettes
- Medieval woodcuts, Albrecht Dürer — scratchy organic lines
- German Expressionism — angular lines, distorted perspectives, claustrophobic space

**Background and surfaces:**
- "Old manuscript illuminated by candlelight" — worn, dirty, aged surfaces
- Trembling light next to deep shadow (high contrast is the defining characteristic)
- All environments feel ravaged and ruined — no clean surfaces

**Color palette:**
- Base: near-black (`#0d0d0d` to `#1a1008`) — very dark, warm
- Shadow: deep brown-black (`#120c06`)
- Highlight: warm candlelight gold/amber (`#c8942a`, `#e8b84b`)
- Danger/blood: muted brick red (`#8b2020`)
- Text: parchment off-white (`#d4c9a8`)
- Accent: deep desaturated purple for magical elements

**Typography:**
- Font: IM Fell English (or similar old-style serif) — deliberate roughness, print press feel
- All caps for headers, mixed case for body
- Letter spacing tight, heavy weight — designed to read like carved stone or stamped leather

**UI treatment:**
- Health bars look aged — not smooth modern bars, more like gauges with tick marks
- Damage numbers appear large and dramatic in the color of the damage type
- Status effects displayed as small iconographic badges

### Steal This for the Blackjack Game
| Darkest Dungeon Technique | Apply to Blackjack Game |
|---|---|
| Candlelight amber as the primary warm accent | Use for HP values, key numbers |
| Massive damage numbers, dramatic color | Damage dealt to opponent = large animated number |
| Parchment off-white for playing card face | Card face background slightly aged, not pure white |
| Icon-badges for status effects | Pending cards = small icon badges near pending zone |
| Worn/scratched border treatment | Card borders, UI panel borders — add subtle texture |

---

## 4. Slay the Spire — UX Reference (Card Feel)

**Why it's relevant:** The best example of how card interactions should *feel*. Slay the Spire is the benchmark for card game UX — how cards move, how actions register, how feedback communicates. Less about visual style, more about interaction feel.

### Screenshot Gallery
- [Interface In Game — Slay the Spire](https://interfaceingame.com/games/slay-the-spire/) — categorized UI screenshots
- [Interface In Game — Slay the Spire 2](https://interfaceingame.com/games/slay-the-spire-2/) — updated version
- [Behance — Slay the Spire Multiplayer UI/UX](https://www.behance.net/gallery/120127633/Slay-the-Spire-Multiplayer-UIUX-Design) — fan redesign with annotated zones
- [Cloudfall Studios — UI Flash Thoughts](https://www.cloudfallstudios.com/blog/2018/2/20/flash-thoughts-slay-the-spires-ui) — specific UX breakdown

### Visual System Breakdown

**Background:**
- Stone dungeon / environment — not flat, adds depth to the combat scene
- Cards in hand hover at the bottom, fan-spread layout

**Card feel (all UX, applicable regardless of style):**
- Streaks/trails on draw and discard — motion feedback makes the hand feel alive
- Cast zone lined up for easy flicking — spatial affordance matches gesture
- Animations are non-blocking — you can act before previous animation finishes
- Cards can be played before finishing drawing — game never makes you wait
- Hitboxes are massively larger than visual card size — no mis-taps
- Weapon/attack icons change at damage thresholds — severity reads visually, not just numerically
- Spell effects are *exaggerated* — "satisfying, not realistic" is the design goal

**Card layout:**
- Hand at bottom, fan spread; active card raises when selected
- Intent icons above enemies show what they'll do next turn
- HP bars for each entity are simple but always visible

### Steal This for the Blackjack Game
| Slay the Spire Technique | Apply to Blackjack Game |
|---|---|
| Card trails on draw/discard | Add motion streak when drawing from center pool |
| Non-blocking animation | Don't gate HIT/STAND buttons behind animations |
| Exaggerated card play effects | Action card "slam" on the table with impact particle |
| Intent icons above opponent | Show opponent status (Drawing / Standing / Pending) as icon badge |
| HP bar always visible | Keep HP bars persistent — never hide them during any game state |

---

## Cross-Reference: What A+B Borrows From Each

| Element | From Balatro (A) | From Inscryption/DD (B) |
|---|---|---|
| Table background | Dark green felt | Aged/warm vignette at edges |
| Card face | Clean, high-contrast face values | Slightly aged parchment tint |
| Card back | — | Etched dark pattern with fine lines |
| Action cards | Distinct material/texture from playing cards | Small icon for type (Pending/Immediate) |
| HP display | Numerical, always visible | Consider gems/ticks instead of smooth bar |
| Damage numbers | Tick-up animation | Large, dramatic, color-coded |
| Showdown reveal | Dynamic background shift | Flash/atmospheric effect |
| Post-processing | CRT scanlines (subtle) | Warm vignette, shadow snap shader |
| Typography | Retro pixel-influenced numerals | Old-style serif for labels |
| Buttons (HIT/STAND) | Neon-bordered, high contrast | — |

---

## Next Steps

1. **Look at the screenshots** at the links above — especially Game UI Database (Balatro) and RiotPixels (Inscryption)
2. **Identify card back design** — the back of every playing card is a branding moment; should reflect Style B (etched dark pattern)
3. **Decide on HP treatment** — smooth bar vs. discrete icons (gems/ticks/hearts)
4. **Typography decision** — pick 1 font for numbers (retro/mono) and 1 for labels (aged serif or clean sans)
5. **Post-processing scope** — CRT scanlines + bloom can be added in Unity with Universal Render Pipeline, no shader expertise needed

---

## Sources
- [Balatro — Game UI Database](https://www.gameuidatabase.com/gameData.php?id=1935)
- [Balatro — MobyGames Screenshots](https://www.mobygames.com/game/217980/balatro/screenshots/)
- [Balatro — Design Analysis (Medium)](https://medium.com/@yyh19971004/balatro-design-analysis-visual-packaging-and-interactive-feedback-cc6fa6a65370)
- [Balatro — Art Direction Breakdown](https://halabaojia.com/collection/20260212-balatro-visual-design-analysis/)
- [Balatro — Card Shaders in Unity (80.lv)](https://80.lv/articles/balatro-s-card-movements-shaders-recreated-in-unity)
- [Balatro — Joker Color Palette](https://www.color-hex.com/color-palette/1062361)
- [Inscryption — RiotPixels Screenshots](https://en.riotpixels.com/games/inscryption/screenshots/)
- [Inscryption — SteamDB Screenshots](https://steamdb.info/app/1092790/screenshots/)
- [Inscryption — Daniel Mullins Shader Tweet](https://x.com/DMullinsGames/status/1451601471003234314)
- [Inscryption — Interview: Retro-3D Aesthetic](https://gamerant.com/inscryption-interview-developer-daniel-mullins-3d-retro-horror-games/)
- [Darkest Dungeon — Art Analysis](https://www.pointnthink.fr/en/the-art-of-darkest-dungeon/)
- [Darkest Dungeon — Gothic Sensibilities (GameSpot)](https://www.gamespot.com/articles/the-gothic-sensibilities-of-darkest-dungeon/1100-6424880/)
- [Slay the Spire — Interface In Game](https://interfaceingame.com/games/slay-the-spire/)
- [Slay the Spire — UI Flash Thoughts (Cloudfall)](https://www.cloudfallstudios.com/blog/2018/2/20/flash-thoughts-slay-the-spires-ui)
- [Slay the Spire — Multiplayer UX Redesign (Behance)](https://www.behance.net/gallery/120127633/Slay-the-Spire-Multiplayer-UIUX-Design)
