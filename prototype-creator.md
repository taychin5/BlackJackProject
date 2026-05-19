---
name: prototype-creator
description: >
  Use this skill when creating or iterating browser-based playtest prototypes,
  especially standalone HTML tools, two-browser PeerJS sessions, fast UI/rules
  experiments, live deploys, and keeping prototype behavior aligned with the
  current project's Resource game-rule files.
---

# Prototype Creator

Use this workflow for fast playable prototypes. The skill is project-agnostic:
detect the current repo structure first, then adapt the steps to the files and
rules that exist in that project.

## Before Editing

1. Read local project instructions first, such as `AGENTS.md`, `CLAUDE.md`, or
   another root workflow file if present.
2. Check whether the project has a `Resource/` folder. If it does, treat it as
   the source of truth for game rules, mechanics, project constraints, and open
   design decisions.
3. Read only the relevant Resource files for the requested change. Common names
   to search for:
   - `Resource/game-design/`
   - `Resource/rules/`
   - files containing `card`, `turn`, `round`, `phase`, `damage`, `health`,
     `pool`, `deck`, `action`, or the mechanic named by the user
4. Inspect the current prototype before changing it:
   - Find code with `rg`
   - Read focused ranges with `sed`
   - Keep changes scoped to the requested behavior

## Rule Alignment

- If a requested prototype behavior conflicts with Resource game rules, call out
  the conflict briefly and make the smallest reasonable change.
- After implementing, re-check the affected Resource rule files.
- If the prototype intentionally changes a rule, update the matching Resource
  file in the same turn.
- If the prototype is only testing a temporary UX/tool behavior, do not rewrite
  core game rules unless the user asks to make the rule official.
- Never let implementation and Resource rules drift silently.

## Prototype Principles

- Prefer one standalone HTML file for quick playtests unless the user asks for a
  framework or the prototype is already framework-based.
- Keep game mechanics separate from display-only helpers.
- Preserve hidden information:
  - Do not reveal private card names, draft choices, hidden cards, or private
    logs to the wrong player.
  - Public logs should describe private actions generically.
- Make public information explicit:
  - Face-up cards, visible totals, status badges, and public calculations should
    be easy to scan.
  - If a display is derived from hidden/public information, show the formula
    when ambiguity would confuse playtesting.
- Avoid adding persistence for realtime sessions unless reconnect behavior is
  also handled. Browser refresh usually breaks peer/websocket connections.

## Implementation Checklist

1. Identify affected state fields, render helpers, action handlers, and network
   handlers.
2. Patch files with `apply_patch`.
3. If the behavior affects official rules, patch Resource docs in the same turn.
4. Validate the prototype with the lightest reliable check:
   - For standalone HTML with inline JavaScript, extract and parse the script.
   - For a project with tests or build scripts, run the focused test/build.
5. If the user expects a live URL, deploy with the project's existing deploy
   command.
6. Report what changed, what was validated, whether Resource docs were updated,
   and the live URL if deployed.

## Common Patterns

### Adding A Card Or Ability

Update all relevant places:

- Card/ability definition table or constant
- Deck/draft/source list generation
- Validation blockers
- Immediate/pending/resolution handler
- Rendering or library/details view
- Private/public logs
- Resource rule file, if the rule is official

Private information effects should write details only to a private log or local
player view, with generic public logs.

### Changing Turn Flow

Check the functions that decide:

- Who can act
- What ends a turn
- Whether drawing/standing locks the player
- How the next actor is selected
- Whether action cards count as a draw or free action

If an action draws a gameplay card and should behave like a normal draw/hit,
advance the turn after a successful draw.

### Changing Round End Or Showdown

Prefer a two-step UX for round-end confirmation:

1. Prepare/preview: resolve pending effects once, reveal what should be public,
   calculate totals/damage, and store a preview result.
2. Confirm/apply: apply the stored result, clear the preview, reset or advance
   the round, and close the modal.

This prevents random effects from resolving twice and avoids modals that need
extra clicks.

### Public Pool Or Shared Deck Displays

Separate actual draw mechanics from display helpers.

When hidden information exists, do not remove hidden cards from a public display
if doing so reveals them by omission. Prefer formulas such as:

```text
All cards - My face-up cards - Foe face-up cards = visible unknown pool
```

Adapt the formula to the current game's rule language.

### PeerJS / Two-Browser Safety

- Keep one authority for state, usually the host.
- Guest/client sends actions with its seat/player id.
- Host/server validates actions using the sender seat/player id.
- Do not validate a remote action using the host's local seat.
- Broadcast authoritative state after accepted actions.
- Be clear that browser refresh requires reconnect unless the networking layer
  explicitly supports session resume.

## Validation Examples

Standalone HTML inline-script parse:

```bash
node -e 'const fs=require("fs"); const html=fs.readFileSync("PATH_TO_FILE.html","utf8"); const script=html.match(/<script>([\s\S]*)<\/script>/)[1]; new Function(script); console.log("inline script parses");'
```

Use the actual project path instead of `PATH_TO_FILE.html`.

## Deployment

- Use the deployment command already established in the project.
- If the project uses Vercel and the prototype is static, `npx vercel --prod --yes`
  is usually appropriate from the prototype directory.
- If deployment fails because of auth, network, or missing config, say so and ask
  for the needed approval or credentials.

## Final Response

Keep the final update short:

- What changed
- Whether Resource docs were updated
- Validation run
- Live URL, if deployed
