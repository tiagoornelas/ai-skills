# Task State

> **Central thesis**: one task reads in one screen, in the order the user acts on it: first whether anything depends on them, then the issue, the PRs, and the conversations around it. Every line is derived from its source when asked, never kept anywhere. Skills that show a task ([`tl-dr`](../SKILL.md)) use this format.

---

## When to consult

- Showing the state of one task, or of each task in an overview.

---

## 1. Sources

A task is one delivery: its issue, its PRs (one per repository, the same branch name, per [`agentic-parallel-work`](../../agentic-parallel-work/references/branch-and-worktrees.md)), the threads about it, and the agent sessions working on it. Read each where [its facts live](../../ai-assisted-software-development/SKILL.md#6-where-a-tasks-facts-live):

| Line | Read from |
| :--- | :--- |
| Issue | The tracker the repository or context points to (key in the branch or commits): status, and the acceptance criteria met when the issue says so. |
| PRs | The code host (`gh pr view`, `gh pr checks`) and the evidence notes on each PR head, written as the [PR line](../../ai-assisted-software-development/references/change-card.md#4-pr-line). |
| Stage | The [delivery stage](../../agentic-parallel-work/SKILL.md#2-the-stages), derived from the sources above (no PR yet, PR without proof, proof ok and waiting for the user, merged), and the change card's last line, rebuilt from the delivery's diff with the ratifications of the issue or the conversation. |
| Threads | Unresolved review threads of each PR; chat or tracker threads the issue or PR links, or the user names. |
| Agent sessions | When the Herdr App is active, the terminals using the task's worktrees and their state, per [`herdr`](../../herdr/SKILL.md#2-read-the-state). |

Every source is optional. One the session cannot reach becomes a `Skipped:` item saying which and why; nothing from it is guessed.

## 2. Blocks

In the user's session language, block titles, labels, the PR line's step names and notes included; only the card's marks and emojis stay as they are. Each block is a title with its items indented under it, never labels padded into a column:

1. **Header**: the task in product terms.
2. **What depends on the user**: titled `DEPENDS ON YOU (N)`, or `✅ NOTHING DEPENDS ON YOU` with no items. One item each, marked per the [emoji vocabulary](../../ai-assisted-software-development/references/human-facing-communication.md#4-emojis-as-signals), with its detail on an indented second line: ⚖️ a decision to ratify (a [`?` or `!` item](../../ai-assisted-software-development/references/change-card.md#2-the-tree) of the card), with its cost to reverse · ⚖️ a question to the user (an action where the agent stops, in the issue or a thread), with its options and the recommendation · 👀 a PR whose line reads `👀 you`, or a review requested from the user · 💪 an agent stopped at a dialog, with the tab to open.
3. **Progress**, one bullet each: `Issue: key · status · acceptance criteria met` (one per issue, criteria when known) · `Stage: N/7 · <name>`, with the change card's last line when the delivery has a diff · `Next:` who acts and on what (🤖 the agent's step, ⏸️ with what it waits for, or the user) · `Skipped:` when a source was skipped.
4. **PRs**: one [PR line](../../ai-assisted-software-development/references/change-card.md#4-pr-line) each.
5. **Threads**: `• where: what is open, in one phrase (whose move: yours, the author's, a reviewer's)`. Resolved threads are only counted.

Blocks and items with nothing to say are left out. Past one screen, group the rest ("+3 resolved threads"). A line not read from a source is marked *(inferred)*; a missing note reads ⬜, never "not reviewed".

## 3. Example

A fictional task across three repositories:

```text
Export invoices as PDF

DEPENDS ON YOU (3)
  ⚖️ decided: PDFs deleted after 90 days
     hard to reverse: deleted PDFs are gone
  ⚖️ decided: bucket storage, about $4 a month
     easy to reverse
  👀 web-app#212 is ready for your review
     proven on its current commit

PROGRESS
  • Issue: BILL-142 · in progress · 3 of 4 acceptance criteria met
  • Stage: 4/7 · PR and proof
  • Next: 🤖 billing-api#88 runs its proof once infra#41 is green

PRS
  • billing-api#88 — invoice PDF export (draft)
    ✅ CI ─ ✅ agent ─ ⬜ proof ─ ⬜ you
  • web-app#212 — download PDF button
    ✅ CI ─ ✅ agent ─ ✅ proof ─ 👀 you
  • infra#41 — invoice PDF bucket (draft)
    ⏳ CI ─ ⬜ agent ─ ⬜ proof ─ ⬜ you

THREADS
  • team chat: support asked when PDFs ship (your move)
    +1 thread, author's move
```

## 4. Success Validation

- [ ] The first block said whether anything depends on the user, and those items came first, each with its mark and what it unblocks.
- [ ] Progress, PR lines, and open threads followed, each read from its source when asked, PRs exactly in the PR line format.
- [ ] No line was guessed: inferences were marked, missing notes read ⬜, unreachable sources were named under `Skipped:`.
- [ ] The state fit in one screen, in titled blocks with no space-padded columns, in the user's language, with empty blocks left out.
