---
name: improve-tests
description: >-
  Audits and improves an existing repository's test suite, testing rules, and
  test environment against the testing skill. Classifies tests into Keep,
  Rewrite, Delete, and Missing, evaluates conflicting repo rules and missing
  static gates on test directories, and presents a clear before-and-after
  refactoring plan before applying approved changes. Triggered when asked to
  audit, review, clean up, or improve the tests or testing setup of a
  repository.
argument-hint: "[repository, directory, or focus area — default: whole repository]"
---

# Improve Tests

An explicit entry point for auditing and improving a repository's test suite, testing rules, and test tooling outside diff-scoped reviews. Governed by [`testing`](../testing/SKILL.md).

> **Authority in audit mode**: [`testing`](../testing/SKILL.md) prevails over repository testing rules when they conflict (such as vanity coverage thresholds, stale docs, or linters excluding test directories). Argue concretely why the repository rule should change rather than deferring to it.

---

## 1. Inspect the Test Environment and Rules

Inspect reality before reading individual tests:

- **Test infrastructure**: test directories, runner config (`vitest.config.*`, `jest.config.*`, `pyproject.toml`, `conftest.py`), and package scripts.
- **Repository rules**: `AGENTS.md`, `CLAUDE.md`, and `docs/rules/` testing docs. Flag contradictions with reality (e.g., docs claiming no suite exists when one runs) or with [`testing`](../testing/SKILL.md) (e.g., global coverage thresholds incentivizing test slop).
- **Static gates and CI**: check whether linters (ESLint, Ruff) and static scanners (Semgrep) exclude test directories, whether pre-commit hooks run gates that CI omits, and whether CI runs green while conditionally skipping suites (`skipif`, `.skip`).

---

## 2. Scale the Suite Inspection

1. **Deterministic scan** across the target scope: search for objective anti-patterns from [`testing`](../testing/SKILL.md) — internal module mocks (`vi.mock`, `monkeypatch.setattr`), sentinel stand-ins (`MagicMock`, `as any`), fake ORM/SQL sessions, DOM/CSS/copy assertions (`toHaveClass`, `querySelector`, `getByTestId`, snapshots), compiler-redundant type tests (`expectTypeOf`), private `_symbol` imports, and `skipif`/`.skip` markers.
2. **Depth by size**:
   - **≤ 30 test files**: inspect all files in depth.
   - **> 30 test files**: present the deterministic scan grouped by module/folder and **offer the user two choices**:
     - **A)** pick a module or slice to inspect deeply first; or
     - **B)** run a full deep inspection across all test files using parallel read-only subagents (per [subagent-delegation.md](../ai-assisted-software-development/references/subagent-delegation.md)).

---

## 3. Present the Read-Only Diagnosis and Plan

Default mode is **read-only**: modify no files until the user approves.

Present an executive **one-screen report** in the user's session language:

1. **Repo Environment & Rules**: tooling gaps (linters/Semgrep excluding tests, pre-commit/CI drift, silent skips) and repo testing rules that conflict with [`testing`](../testing/SKILL.md), with a concise argument for each proposed change.
2. **Scorecard**: counts by category — **Keep**, **Rewrite**, **Delete**, and **Missing** (high-risk behaviors currently uncovered or verified only through mocks).
3. **Before → After Plan**: a concrete side-by-side comparison of the current state versus the proposed post-refactoring state (test altitudes, mocking boundaries, repo rules, coverage/linter config, and CI signal).
4. **Top Offenders**: highest-impact defects with `file:line`, anti-pattern, and concrete failure or maintenance risk, followed by a compact table of the rest grouped by file or folder.

Close by asking which parts the user approves to apply (test refactoring, repo rule updates, and tooling/CI changes).

---

## 4. Apply Approved Improvements (Opt-In Delivery)

Execute only after explicit user approval, as a standard delivery via [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md) and [`coding`](../coding/SKILL.md):

- Work on a dedicated branch and worktree; commit changes with [`commit`](../commit/SKILL.md), run [`agent-self-review`](../agent-self-review/SKILL.md) until a clean branch-mode verdict, open the PR with [`pull-request`](../pull-request/SKILL.md), and verify with [`provide-evidence`](../provide-evidence/SKILL.md).
- Apply tooling, linter, coverage, or CI changes only when explicitly approved (Human Layer decisions).
- Deleting redundant, tautological, or logic-less tests approved in the plan requires no replacement test (`agent-self-review` Phase 3).
- When a repository warrants periodic inspection against recurring test debt, suggest scheduling a recurring read-only audit via [`roostr`](../roostr/SKILL.md) without creating it unprompted.

---

## Success Validation

- [ ] Test directories, runner configs, linters, CI, and repo docs were inspected before judging individual tests.
- [ ] Conflicts between repository rules and [`testing`](../testing/SKILL.md) were surfaced with concrete arguments favoring `testing`.
- [ ] Scopes over 30 test files offered the user the choice between slice inspection and full parallel deep audit.
- [ ] The read-only diagnosis fit a scannable executive summary with Environment & Rules, Scorecard, Before → After comparison, and Top Offenders.
- [ ] Zero files were modified before explicit user approval; approved refactoring ran as a standard delivery through `agentic-parallel-work`, `agent-self-review`, `pull-request`, and `provide-evidence`.
