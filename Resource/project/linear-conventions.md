# Linear Conventions

All issues in the **Black Jack - First game** project follow these conventions.

---

## Issue Naming

```
[TaskType] - Name of issue
```

**Examples:**
- `[Feature] - Add player hand UI`
- `[Bug] - Fix showdown damage calculation`
- `[Chore] - Update .gitignore for Unity`
- `[Research] - Compare Photon vs Mirror for networking`

---

## Label Groups

Every issue must have at least one **Task Type** label. If the task type is Feature, also apply the relevant **Feature Type** sub-label.

### Task Type (required on every issue)

| Label | Color | When to use |
|-------|-------|-------------|
| Feature | Purple | New functionality or user-facing capability |
| Bug | Red | Something broken that needs fixing |
| Chore | Orange | Non-feature work: config, tooling, CI, refactors, docs |
| Research | Teal | Investigation, spike, design exploration, competitive analysis |

### Feature Type (apply when Task Type = Feature)

| Label | Color | When to use |
|-------|-------|-------------|
| Improvement | Blue | Enhancement to an existing feature |

---

## Issue Description Template

```markdown
## Overview
<One or two sentences — what this is and why it matters.>

## TODO Task
- [ ] <Concrete action item>
- [ ] <Concrete action item>

## Acceptance Criteria
- [ ] <Observable outcome that proves the task is done>
- [ ] <Observable outcome that proves the task is done>

## Solution Architecture *(tech tasks only)*
<Components affected, data flow, approach.>

## Testing Scenarios *(tech tasks only)*
| # | Scenario | Steps | Expected Result |
|---|----------|-------|-----------------|
| 1 | Happy path | ... | ... |
| 2 | Edge case | ... | ... |
```

---

## Milestones

Issues are grouped into 9 milestones representing project phases. See `project-milestones.md` for the full list.

---

## Project Conditions

This is a **solo hobby project** — no cycles, sprints, or team triage. Linear is used as a personal task tracker. See `project-conditions.md` for details.
