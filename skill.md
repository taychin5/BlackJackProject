---
name: blackjack-project-workflow
description: >
  Use this skill for any work in the BlackJack card game project. Covers two
  types of work: (1) Project Management — working with Linear issues, creating
  documents, resolving cards, saving context; (2) Game Design — defining game
  rules, updating Resource files, presenting options, documenting edge cases.
  Trigger whenever the user mentions a Linear issue ID (e.g. 11T-18), asks to
  update a rule, save context, resolve a card, or define any game mechanic.
---

# BlackJack Project Workflow Skill

Always read `CLAUDE.md` at the project root before starting any task — it
indexes all Resource files and contains the quick game summary.

---

## Part 1 — Project Management

### When to use
- Working with Linear issues (create, update, resolve, cancel)
- Creating or updating Linear documents
- Saving decisions/context to the Resource folder
- Updating the CLAUDE.md index

---

### Working with Linear Issues

**Before doing anything, fetch the issue first:**
```
get_issue(id: "11T-XX")
```
Read the current title, description, status, and milestone before making changes.

**Naming convention — always follow this:**
```
[TaskType] - Name of issue
```
Task types: `Feature`, `Bug`, `Chore`, `Research`

**When resolving or cancelling an issue:**
- Always update the description with the *reason* for cancellation
- For this project (solo, hobby): if the issue assumes team workflow (cycles,
  triage, sprints), cancel it and document what still applies
- Example pattern used for 11T-16:
  ```
  ## Resolution
  Cancelled — not applicable for a solo hobby project.
  [reason]

  ## What still applies
  [any conventions that do still apply]
  ```

**When completing an issue:**
- Check all TODO tasks in the description and mark them `[x]`
- Link any created deliverables (documents, files) back to the issue
- Set status to `In Progress` when starting, `Done` when all criteria are met

**When creating a Linear document:**
- Attach it to the project (not just the issue)
- Link back from the issue description so it's discoverable

---

### Saving Context to Resource/

Every time a decision is made — about the game, the project, or conventions —
save it to the right file in `Resource/`.

**Folder structure:**
```
Resource/
├── project/          ← meta, admin, project setup
│   ├── project-conditions.md
│   ├── project-milestones.md
│   └── platforms-and-tech-stack.md
└── game-design/      ← all game rules and mechanics
    ├── game-overview.md
    ├── card-types.md
    ├── turn-and-round-rules.md
    └── damage-system.md
```

**After saving a new file, always update `CLAUDE.md`:**
- Add the file to the folder structure diagram
- Add a row in the correct context table (Project or Game Design)
- Update the Quick Game Summary if the core rules changed

---

### Solo Project Conventions

This project has no team, no cycles, no sprints. When suggesting workflows:
- Do NOT suggest cycle planning, sprint boards, or triage processes
- DO use milestones to group work by phase
- DO use issue labels (Feature, Bug, Chore, Research)
- Linear is a personal task tracker only

---

## Part 2 — Game Design

### When to use
- Defining or updating any game mechanic or rule
- Answering "how does X work?" questions about the game
- Saving new rules to the Resource folder
- Identifying gaps or missing context in the game design

---

### Defining a Rule

**Step 1 — Clarify before saving.**
If the user's description is ambiguous, ask one targeted question before
writing anything. Present 2–3 concrete options with brief pros/cons when the
user is unsure. Example pattern:
```
Option A — [name]: [description]
Good: [benefit]  Risk: [downside]

Option B — [name]: [description]
Good: [benefit]  Risk: [downside]

My suggestion for MVP: [recommendation + reason]
```

**Step 2 — Identify all affected files.**
Before editing, check which Resource files need updating. A single rule
change often touches more than one file. Common cross-file pairs:
- Turn flow change → `turn-and-round-rules.md` + `game-overview.md`
- Damage change → `damage-system.md` + `game-overview.md` (Quick Game Summary)
- Card rule change → `card-types.md` + `turn-and-round-rules.md` (if it affects turn flow)

**Step 3 — Read the file before editing.**
Always read the current content first so edits are precise and don't
overwrite existing correct content.

**Step 4 — Update all affected files in the same response.**
Don't save to one file and leave others stale.

**Step 5 — Update CLAUDE.md Quick Game Summary.**
If the core loop or key rules changed, update the summary at the bottom of
`CLAUDE.md` so it stays accurate as a quick reference.

---

### Documenting Edge Cases

Whenever a rule has exceptions or boundary conditions, add an edge cases
table to the relevant file. Format:

| Situation | Outcome |
|-----------|---------|
| [edge case] | [what happens] |

Always ask "what happens when both players X?" for any rule that applies to
both players — this usually surfaces a needed edge case.

---

### Identifying Missing Context

After each rule is locked in, check what's still undefined that would block
implementation. Use this checklist as a guide:

**Deck & Cards**
- [ ] Deck composition (number of each card, suits?)
- [ ] Card values defined
- [ ] Starting hand size
- [ ] Drawing rules per round

**Turn & Round**
- [ ] What actions are available on a turn
- [ ] How the round ends
- [ ] Full showdown sequence (step by step)
- [ ] What happens between rounds (reset, carry-over?)

**Action Cards**
- [ ] How players acquire them
- [ ] Resolution types (immediate vs pending)
- [ ] Pending card limit and blocking rules
- [ ] When pending cards resolve in the showdown sequence

**Health & Damage**
- [ ] Starting HP
- [ ] Damage formula
- [ ] Match format (best of X, HP scaling per game)
- [ ] Match end condition

After saving a rule, highlight the *next* open question so the user knows
what to define next.

---

### Cross-referencing Between Files

When a rule in one file depends on another, add a reference rather than
duplicating content. Example:
```
The losing player takes damage. See `damage-system.md` for the formula.
```

This keeps rules in one authoritative place and avoids them drifting out
of sync.

---

## Quick Reference — File Ownership

| Topic | Primary file |
|-------|-------------|
| Match format, HP, core loop | `game-design/game-overview.md` |
| Card values, deck, action cards | `game-design/card-types.md` |
| Turn flow, showdown sequence | `game-design/turn-and-round-rules.md` |
| Damage formula, edge cases | `game-design/damage-system.md` |
| Milestones | `project/project-milestones.md` |
| Solo project rules | `project/project-conditions.md` |
| Platforms, Unity, Linear | `project/platforms-and-tech-stack.md` |
