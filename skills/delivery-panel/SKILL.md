---
name: delivery-panel
description: >-
  Shows where one delivery stands, at any stage, as the delivery report would
  read right now: what changes for whom, what depends on the user (decisions
  to ratify, PRs to see, agents waiting on them), the change card, the six
  proofs as they stand on the current commit, the stage and who acts next,
  the PRs, and open threads, each derived from its source when asked.
  Read-only; producing proof is provide-evidence's job, and judging a change
  is human-review's. Triggered when the user asks for the panel, the delivery
  panel, or where a delivery, task, issue, PR, or branch stands, from the tab
  doing the work or from any other.
argument-hint: "[task, issue, PR, or branch; nothing = this session's delivery]"
---

# Delivery Panel

The [delivery report](../ai-assisted-software-development/references/human-facing-communication.md#3-the-delivery-report) is the message that hands a finished delivery to the user. This skill shows the same panel at any [stage](../agentic-parallel-work/SKILL.md#2-the-stages), with the delivery's real state, so the user can check on a delivery whenever they like.

## 1. Scope

The task, issue, PR, or branch given as argument; without one, the delivery of this session (its branch). When the input matches several deliveries, list them in one line each and ask which one.

The panel only reads: it never runs tests, comments, sends, or changes a status. Everything is written in the user's session language, block titles and labels included, with handles kept only as lookup keys beside what they are.

## 2. Sources

A delivery is its issue, its PRs (one per repository, the same branch name), the threads about it, and the agent sessions working on it. Read each where [its facts live](../ai-assisted-software-development/SKILL.md#6-where-a-tasks-facts-live), at the moment of asking:

| Block | Read from |
| :--- | :--- |
| Issue | The tracker the repository or context points to (key in the branch or commits): status, and the acceptance criteria met when the issue says so. |
| Change card and decisions | The [change card](../ai-assisted-software-development/references/change-card.md), rebuilt from the delivery's diff, with the ratifications recorded in the issue or the conversation. |
| Proofs and PRs | The code host (`gh pr view`, `gh pr checks`) and the evidence notes on each PR head, read by [`provide-evidence`](../provide-evidence/SKILL.md)'s show rules; each PR written as a [PR line](../ai-assisted-software-development/references/change-card.md#4-pr-line). |
| Stage | Derived from the sources above: no diff yet, building, PR without proof, proof ok and waiting for the user, merged. |
| Threads | Unresolved review threads of each PR; chat or tracker threads the issue or PR links, or the user names. |
| Agent sessions | When the Herdr App is active, the terminals using the delivery's worktrees and their state, per [`herdr`](../herdr/SKILL.md#2-read-the-state). |

Every source is optional. One the session cannot reach becomes a `Skipped:` item saying which and why; nothing from it is guessed.

## 3. The Panel

The content of the delivery report, in blocks, each a title with its items indented under it, never labels padded into a column:

1. **Header**: one sentence on what changes, for whom, where in the product, then the status: `✅ proven on the current version`, or ⚠️ with what is still missing.
2. **What depends on the user**: titled `DEPENDS ON YOU (N)`, or `✅ NOTHING DEPENDS ON YOU` with no items. One item each, with its detail on an indented second line: ⚖️ a decision to ratify (a `?` or `!` item of the card), with its cost to reverse, ordered by it · ⚖️ a question to the user, with its options and the recommendation · 👀 a PR or screen to see with their own eyes · 💪 an agent stopped at a dialog, with the tab to open.
3. **Change**: the whole change card (tree, sentences, weight line, last line), when the delivery has a diff.
4. **Proofs**: the six lines of the [evidence dossier](../provide-evidence/references/evidence-dossier.md) for the current commit, one line each with its mark, claim, and proof. A line not produced yet reads ⬜; an outdated record reads "outdated: proves X, the head is at Y".
5. **Progress**: `Issue: key · status · acceptance criteria met` · `Stage: N/7 · <name>` · `Next:` who acts and on what (🤖 the agent's step, ⏸️ with what it waits for, or the user) · `Skipped:` when a source was skipped.
6. **PRs**: one PR line each.
7. **Threads**: `where: what is open, in one phrase (whose move)`. Resolved threads are only counted.

Blocks and items with nothing to say are left out. Past one screen, group the rest ("+3 resolved threads"). A line not read from a source is marked *(inferred)*. Only at stage 5 does the panel close with the delivery report's request to ratify and merge; before it, the `Next:` item is the closing line.

A fictional delivery across three repositories, before all its proofs exist:

```text
Customers download each invoice as a PDF from the invoices screen · ⚠️ 2 of 3 PRs not proven yet

DEPENDS ON YOU (2)
  ⚖️ decided: PDFs deleted after 90 days
     hard to reverse: deleted PDFs are gone
  👀 web-app#212 is ready for your review
     proven on its current commit

CHANGE
  <change card tree and the sentences after it>
  Design weight  ○───○───●───○  boundary
  ⚖️ 1 to ratify

PROOFS (billing-api#88)
  ✅ (a) Why: customers ask support for invoice copies — BILL-142
  ⬜ (c)–(f): not produced yet

PROGRESS
  • Issue: BILL-142 · in progress · 3 of 4 acceptance criteria met
  • Stage: 4/7 · PR and proof
  • Next: 🤖 billing-api#88 runs its proof once infra#41 is green

PRS
  • billing-api#88 — invoice PDF export · 12 files (+340 -82) (draft)
    ✅ commits ─ ✅ PR ─ ⬜ CI (no checks) ─ ✅ agent ─ ⬜ evidence
  • web-app#212 — download PDF button · 4 files (+95 -12)
    ✅ commits ─ ✅ PR ─ ✅ CI ─ ✅ agent ─ ✅ evidence

THREADS
  • team chat: support asked when PDFs ship (your move)
```

---

## Success Validation

- [ ] The scope was the delivery asked for, or this session's, and nothing was run, written, sent, or changed.
- [ ] The header gave what changes for whom and whether it is proven; what depends on the user came next, each item with its mark and detail.
- [ ] The change card, the six proofs, the stage, and who acts next were derived from their sources at the moment of asking; missing proofs read ⬜ and nothing was guessed.
- [ ] Ratify and merge was requested only at stage 5.
- [ ] It fit one screen, in the user's language, with empty blocks left out.
