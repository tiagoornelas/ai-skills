---
name: delivery-panel
description: >-
  Shows where one delivery stands right now in one screen: what changes for
  whom, what depends on the user (decisions to ratify, PRs or screens to see),
  the change card with its design weight ruler, both verification pillars
  (code/test quality and real-commit evidence), the PR ruler, and open threads.
  Read-only. Triggered when the user asks for the panel, the delivery panel,
  or where a delivery, issue, PR, or branch stands.
argument-hint: "[task, issue, PR, or branch; nothing = this session's delivery]"
---

# Delivery Panel

Shows the live state of a delivery in one screen, derived on demand from Git, the code host, and local verification notes. Strictly read-only: never runs tests, edits files, comments, or changes status.

---

## 1. Scope and Sources

- **Scope**: the issue, PR, or branch given as argument; without one, the current branch.
- **Sources** (all optional; skip unreachable sources without guessing):
  - **PR & CI**: `gh pr view` (`number,title,url,state,isDraft,changedFiles,additions,deletions,mergeable,statusCheckRollup,headRefOid,commits,body`).
  - **Change card & decisions**: rebuilt from the diff per [change-card.md](../ai-assisted-software-development/references/change-card.md), with ratifications from the issue or conversation.
  - **Verification**: `git notes --ref=self-review show <head>` (Pillar 1 — code & test quality) and `git notes --ref=evidence show <head>` (Pillar 2 — real proof on `HEAD`).
  - **Threads**: unresolved PR review threads or linked discussion threads.

---

## 2. Layout

Write all headings and labels in the user's session language (omit empty blocks):

```text
<1 sentence: what changes, for whom, where> · <issue link if any> · <✅ ready | ⚠️ missing X>

DEPENDS ON YOU (N)
  ⚖️ <decision to ratify, ordered by cost to reverse>
     <why and cost to reverse>
  👀 <PR or screen to inspect>

CHANGE
  <change card tree and plain sentences>
  Design weight  ○───○───●───○  boundary
  ⚖️ N to ratify

VERIFICATION
  • Quality (self-review): ✅ branch clean on <sha> | ⬜ not run on <sha>
  • Evidence (works): ✅ <claim + real proof on <sha>> | ⚠️ outdated | ⬜ not run on <sha>

PRS
  • <repo>#<n> — <short name> · <N> files (+<add> -<del>)[ (draft)]
    ✅ commits ─ ✅ PR ─ ✅ CI ─ ✅ quality ─ ✅ evidence

THREADS
  • <where>: <open topic (whose move)>

Next: <who acts next and on what>
```

- **PR ruler** follows [change-card.md](../ai-assisted-software-development/references/change-card.md#4-pr-line): `commits`, `PR`, and `CI` are read statelessly from `gh`; `quality` and `evidence` read the local `self-review` and `evidence` git notes on `HEAD` (`⬜` when absent on `HEAD`, `⚠️` when only on an older commit).
- When all proofs pass and decisions are ready for the user, close with the ratification and merge question; otherwise end on `Next:`.

---

## Success Validation

- [ ] Scope matched the requested or current delivery, and nothing was modified, executed, or sent.
- [ ] Header, `DEPENDS ON YOU`, `CHANGE` (with design weight ruler), `VERIFICATION` (both pillars), `PRS` (with PR ruler), and `Next:` were derived live from their sources.
- [ ] Missing or outdated verification notes read `⬜` or `⚠️` — never guessed.
- [ ] Output fit one screen in the user's session language with empty blocks omitted.
