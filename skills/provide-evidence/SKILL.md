---
name: provide-evidence
description: >-
  Owns Pillar 2 of delivery verification: proves that the exact delivered
  commit works against requirements and matches the declared change card.
  Supports "show" (read-only status of the change card and proofs) and
  "verify" (produces and stamps local evidence for HEAD, using an independent
  reviewer subagent for boundary/architecture changes or on request). Triggered
  before delivering a PR or whenever the user asks for proof.
argument-hint: "[PR number, URL, or branch] [verify]"
---

# Provide Evidence

Proves **Pillar 2 — the delivered commit works against the requirements and hides nothing new**. Every claim points to observable proof (command + output excerpt, test result, diff check, or screenshot) for the exact `HEAD` commit.

---

## 1. Scope and Action

- **Scope**: the PR or branch given as argument; without one, the current branch's PR (`gh pr view --json number`) or the current branch against its base.
- **Show** (default, read-only): read PR state, rebuild the [change card](../ai-assisted-software-development/references/change-card.md) from the diff, read `git notes --ref=self-review show <head>` and `git notes --ref=evidence show <head>`, and print the verdict. Never modify files or run tests in show mode.
- **Verify**: run after a clean `agent-self-review` on `HEAD` to attest the current commit and stamp `git notes --ref=evidence`.

---

## 2. How Verify Runs (By Design Weight)

1. **`local` or `internal` changes**: the author verifies directly on `HEAD`:
   - Rebuild the change card from `git diff --name-status <base>..HEAD` and confirm nothing new (table, job, route, client, config, mechanism) is undeclared.
   - Confirm no project rule or test was weakened.
   - Run real verification on `HEAD` (automated tests + real execution; for UI changes, screenshots via [`browser-test`](../browser-test/SKILL.md)).
   - Stamp the local `evidence` note on `HEAD`.
2. **`boundary` or `architecture` changes** (or whenever the user asks for independent verification): delegate to a **fresh read-only subagent** briefed with the PR/diff, objective, and [evidence-dossier.md](references/evidence-dossier.md) (never the author's answers). The independent reviewer:
   - Rebuilds the inventory of new/changed structures from the diff and compares it with the change card.
   - Audits boundaries, contracts, pattern consistency ("nothing built on the side"), and rollback/risk.
   - Runs real verification on `HEAD` and stamps `git notes --ref=evidence` on `HEAD`.
   - At most 2 review rounds; only 🔴 and behavior-changing 🟡 findings block.

---

## 3. Recording and Showing Proof

Stamp the local note only when verification passes on the exact `HEAD` commit:

```bash
git notes --ref=evidence add -f -m "<concise summary of verified claims, commands/outputs, and commit SHA>" HEAD
```

When showing evidence (in the user's session language):
- **Verdict line**: `✅ proven on <sha>` (clean `self-review` + current `evidence` note + matching change card) or `⚠️ not proven: <what is missing>`.
- **Change card**: rebuilt from the diff, flagging any undeclared new item as `!` and showing the design weight ruler.
- **Two pillars**:
  - **Quality (`self-review`)**: `✅ branch clean on <sha>`, `⚠️ outdated`, or `⬜ no record on this machine`.
  - **Works as required (`evidence`)**: claim + real proof (commands/outputs, links, or screenshots) on `<sha>`. For `boundary`/`architecture`, include the full [evidence dossier](references/evidence-dossier.md) lines.

Never present an older commit's note as current (`⚠️ outdated: proves <X>, HEAD is <Y>`), and never copy secrets into notes or output.

---

## Success Validation

- [ ] Show mode remained strictly read-only; verify ran only after a clean `agent-self-review` on `HEAD`.
- [ ] The change card was rebuilt from the actual diff and matched what was declared (any undeclared new item flagged).
- [ ] `boundary` and `architecture` changes (and explicit requests) were verified by a fresh independent reviewer subagent.
- [ ] Proof cited real runs, commands, outputs, or screenshots on the exact `HEAD` commit; stale notes were marked outdated.
- [ ] Local `evidence` git note was stamped on `HEAD` with zero secrets exposed.
