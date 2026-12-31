---
name: agent-self-review
description: >-
  Autonomous code and test quality gate executed by the coding agent on its
  branch before opening a pull request or delivering to the human. Audits
  static tooling, project rules, DoD test coverage, test sanity, and code
  quality below contracts over the full branch diff, fixing defects until clean
  and stamping a local git note on HEAD.
---

# Agent Self-Review

Verifies **Pillar 1 — implementation and test quality** before any human sees the branch. The goal is code that is **correct, tested, compliant with project rules, and free of concrete defects** — never endless stylistic churn.

---

## 1. Scope

Inspect the full branch diff against its merge-base with the target branch:

```bash
git diff "$(git merge-base HEAD origin/<base>)"..HEAD
```

Include uncommitted changes if any exist, and exclude pre-existing defects in untouched code (unless they break build/lint tooling).

---

## 2. Verification Checks (in Order)

1. **Static tooling and tests (blocking)**: run linters, type checkers, and the tests touched by the change (reusing CI or an earlier run on the same commit when already green). Fix all failures without silencing alerts.
2. **Project rules (blocking)**: read every applicable rule file in full (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `docs/rules/`, and [comments.md](../coding/references/comments.md) unless overridden). Check every touched file (tests included).
3. **DoD coverage and test sanity (blocking)**: apply [`testing`](../testing/SKILL.md).
   - Every DoD behavior has a real public-interface test (name the test and the assertion that would fail if the behavior broke) or an explicit declaration of why it cannot be code-tested and how to verify it manually.
   - Every removed test case has a clear reason (removed behavior, replacement test, or approved cleanup).
   - No mocks/spies replacing internal collaborators, no tautological tests, no private symbols exposed solely for tests.
4. **Code quality and failure paths**: apply [`coding`](../coding/SKILL.md).
   - Check partial failures on multi-step state mutations, delimiter/boundary edge cases, silent fallbacks that widen scope, and per-event scaling issues.
   - Fix defects with a concrete failure scenario (bug, expensive future change, or real reader confusion); discard pure style preferences.
   - Check prompt/skill edits against [`prompt-engineering`](../prompt-engineering/SKILL.md).
   - If a fix requires changing a public contract, module boundary, or dependency direction, decide it through [`software-designing`](../software-designing/SKILL.md) and surface it on the change card for ratification.

---

## 3. Remediate and Stamp

- Fix all blocking findings and high-impact defects directly on the branch, then re-run affected tests and rule checks on the changed lines.
- Commit cleanly following [`commit`](../commit/SKILL.md).
- Once zero blocking findings remain and tests pass on `HEAD`, stamp the local git note (read by [`delivery-panel`](../delivery-panel/SKILL.md)):

```bash
git notes --ref=self-review add -f -m "branch clean $(date -u +%Y-%m-%dT%H:%M:%SZ)" HEAD
```

Never stamp a note when blocking issues remain or uncommitted changes exist. A clean self-review is not a stopping point: continue immediately to [`pull-request`](../pull-request/SKILL.md), [`provide-evidence`](../provide-evidence/SKILL.md), and the [delivery report](../ai-assisted-software-development/references/human-facing-communication.md#3-the-delivery-report).

---

## Success Validation

- [ ] The full branch diff against `origin/<base>` was reviewed, not a summary.
- [ ] Static tooling, tests, and all applicable project rule files (read in full) passed with zero blocking violations.
- [ ] Every DoD behavior has a verified test or explicit manual verification declaration, and every removed test has a reason.
- [ ] Concrete failure paths and code-quality issues below contracts were fixed; boundary/contract changes were surfaced for ratification.
- [ ] Tests passed on the committed `HEAD` and a local `self-review` git note was stamped only after a clean pass.
