---
name: i-dont-trust-you
description: >-
  Puts the agent on a goal that stays open across turns: the user can rely on
  the work again because they checked it, or leaves with everything worth
  keeping. Stops relying on the agent's word: checks one doubted claim
  independently at its source, or, when confidence in the work as a whole is
  lost, stops everything, returns to the last point the user trusted, has a
  fresh agent trace what was done back to the sources and the user's
  decisions, and rebuilds one deviation at a time. Triggered when the user
  doubts a claim the agent stated as fact, says they lost confidence or
  control of the work, asks whether an ongoing session can still be trusted,
  or considers discarding it. A question or another model about a point the
  user did not follow gets i-dont-get-it.
argument-hint: "[what you doubt; by default the agent's last claim or the whole work, whichever your words point to]"
---

# I Don't Trust You

**Goal: the user relies on the work again because they checked it, or leaves with everything worth keeping.** Both are good endings. The agent's word no longer counts as proof, so explaining better does not move this goal: evidence the user can check does.

Trust returns one piece at a time, when the user releases a piece after seeing its proof. Agreement is not trust: a "yes" to a bundle, or to one fix while the doubt remains, closes nothing, and the agent never announces that trust is back.

What is doubted is **unproven**, not wrong: look for evidence both ways, and let any reversal name the evidence that caused it. Giving in to please the user costs as much trust as insisting.

Checks belong to a fresh subagent. In a harness without one, run them from the raw sources and say they are not independent.

## One Doubted Claim

1. Hold what was built on the claim, and nothing else.
2. A fresh subagent gets the claim and its raw sources, never the agent's reasoning, and tries to refute it.
3. Give the result first: it stands, it falls, or it cannot be settled and why. Show the deciding fact with [`let-me-see-it`](../let-me-see-it/SKILL.md), and when the claim falls, correct each thing that rested on it.

When the user also did not understand the claim, do this first, then explain what survives with [`i-dont-get-it`](../i-dont-get-it/SKILL.md). A second claim that falls, or a user who questions the work around it, moves to the next section.

## The Work as a Whole

### 1. Stop and Say What Is Live

Pause every writer, subagent that writes, and local scheduled action this work started, and drop every pending request for approval. What runs in production or a shared system is changed only with the user's authorization: when it is about to act or is causing harm, ask for that one stop in this reply, with its exact scope, and say it is still running until they answer. Then say, keeping this first reply to one screen, what reached production or other people, what exists only as a draft, and what was paused. Name an error already known, with its effect; one plain sentence of admission is enough.

### 2. Return to the Last Trusted Point

Name the last moment the user trusted, from their words or, failing that, from where their questions change; they correct it if it is wrong. Everything after it is reopened, the user's own approvals included, because they rested on what the agent said. Reopened means to be checked: undo nothing without the user's decision. When a check finds errors before that point too, say so and move it back.

### 3. Have Someone Else Check

Run two read-only checks in parallel, each by a fresh subagent briefed per [subagent-delegation.md](../ai-assisted-software-development/references/subagent-delegation.md):

- **The work against its sources.** It gets the original material, the user's decisions word for word, and what was produced (changes, tickets, test and CI results). It gets neither the agent's reasoning and summaries nor the user's suspicion as a fact. It writes the ledger of step 4 itself, for the user: in their language and in product terms.
- **How the session ran**: [`trajectory-review`](../trajectory-review/SKILL.md) in `mid-session` mode, for what a summary softened or left out.

### 4. Hand Over the Ledger

Save the first auditor's ledger untouched, in a file the user can open, one row per item:

```text
<source> → <what the user decided> → <what was done> → <follows | deviates | never asked | unproven> → <effect and repair, unless it follows> → <link>
```

Show every row that deviates, was never asked, or is unproven in the auditor's words, its source link included, and count the rows that follow, with the link to the file. Then give the second check's verdict and red flags, also in its words, and where the two disagree. The user picks any row, and the agent takes them to its source with `let-me-see-it`: a row the agent picks proves little.

### 5. Rebuild One Piece at a Time

Take one deviation per message, the most consequential first: its proof, its effect, and a recommendation to keep, fix, or drop it. The next comes after the user settles this one, and paused work restarts only as the user releases it.

### 6. Keep the Way Out Open

With the ledger, say plainly that starting over is an option and what it would carry. Recommend it when a row the user checked proves false, or when two deviations are settled and the user still releases nothing: a fresh session from the last trusted point, carrying the raw sources, the user's decisions word for word, and only the rows that were verified.

While the goal is open, start each reply with one line: what is released, what is open, what is paused.

---

## Success Validation

- [ ] The scope matched the doubt: one claim held only what rested on it; lost confidence in the work stopped every writer, local schedule, and pending approval request, with what is live stated and production touched only on authorization.
- [ ] The doubted work was treated as unproven, checked by a fresh subagent from raw sources without the agent's reasoning, and every reversal named its evidence.
- [ ] The last trusted point was named, and everything after it was reopened, approvals included, with nothing undone silently.
- [ ] The auditor's ledger was delivered as written, problems first with effect and repair, and the user chose which rows to check.
- [ ] Deviations were settled one per message, and paused work restarted only when the user released it.
- [ ] The goal closed only on pieces the user released after seeing proof, or on a fresh start that carried what was verified.
