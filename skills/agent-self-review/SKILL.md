---
name: agent-self-review
description: >-
  Autonomous quality gate executed by the coding agent on its own work prior to
  human review. Audits static tooling, project rules, Definition of Done (DoD)
  coverage, test sanity, and code quality below contracts over everything
  committed since the last clean checkpoint (increment mode) or over the whole
  branch before a pull request is opened (branch mode), in a self-correction
  loop that budgets discretionary improvements while keeping critical defects and
  project standards outside the budget. Triggered after committing work and
  before delivering it to the human or opening a pull request.
---

# Agent Self-Review

---

## 1. Operational Principle

No mechanical defect, typing error, linter regression, project rule violation, or unverified DoD behavior reaches the human. The goal is code that is **correct, covered, and free of high-cost defects**, not aesthetic perfection: apply the few highest-impact corrections and stop; a marginal stylistic improvement never justifies another loop iteration.

The "zero-tolerance" posture of [`software-designing`](../software-designing/SKILL.md) applies to **architectural design decisions**. Below contracts, the Section 5 budget applies only to discretionary improvements; critical defects and project standards remain mandatory.

---

## 2. Finding Classifications

Every discovered finding falls into one of four distinct categories. The category determines the exact action to take.

| Category | Definition | Action |
| :--- | :--- | :--- |
| **Blocking** | Tool or test failure; violation of an applicable documented project rule, including a preference-worded standard (Phase 2); a comment the reviewed range adds outside Section 2 of [comments.md](../coding/references/comments.md), in any repository; unsafe database migration; DoD behavior lacking test coverage and lacking explicit declaration; or a critical defect with a concrete failure scenario. Critical means a credible path to data loss or corruption, security exposure, irreversible side effects, or failure of a required behavior. A credible critical risk blocks even when no run can prove it ([proven-findings.md](../ai-assisted-software-development/references/proven-findings.md)). | Fix regardless of budget. If unresolved, report a blocked verdict. |
| **Should fix** | Judgment **with a concrete failure scenario** that does not meet the Blocking criteria: a lower-impact bug proven by a run per [proven-findings.md](../ai-assisted-software-development/references/proven-findings.md), expensive future change, or reader confusion. | Fix within the budget (Section 5) or justify in one line why it remains. |
| **Discard** | Judgment lacking a concrete scenario, personal style preference, "could be slightly cleaner". | Do not fix and do not record. |
| **Escalate** | The remediation would alter a public contract, module boundary, or dependency direction; or a checkable rule has no automated check (Phase 2). | Not a self-review fix: decide it through [`software-designing`](../software-designing/SKILL.md), apply it, and show it on the change card as a decision to ratify. A rule without a check is reported to the user as a check to build. |

Classify severity before applying any budget. When uncertain whether a credible scenario is critical, keep it Blocking until evidence rules out the critical impact. When uncertain between **Should fix** and **Discard**: if a concrete failure scenario does not come to mind immediately, discard it.

---

## 3. Scope

The scope is a **git range**, never a description of the work. An author-written summary ("Change: … Files: …") may orient the review, but it never defines what is inspected: code the summary omits is still in scope.

### 3.1. Increment Mode (default)

Inspect everything since the **last clean checkpoint**: `<checkpoint>..HEAD` plus uncommitted changes (`git diff HEAD`). This includes merges authored in the session, commits made by any other agent or session, and code written after a previous run started.

- **Checkpoint**: the nearest ancestor of `HEAD` carrying a self-review note (Section 6):
  ```bash
  git rev-list HEAD | grep -Fx -f <(git notes --ref=self-review list | cut -d' ' -f2) | head -1
  ```
- **No checkpoint found**: fall back to the merge-base with the branch the work will merge into (`git merge-base HEAD origin/<base>`).
- Merge commits: inspect the merge result (`git diff <checkpoint>..HEAD`), not each parent separately; conflict resolutions and code brought in by the merge that this branch did not author are out of scope.

### 3.2. Branch Mode (once, before a pull request)

Inspect the full branch diff against its merge-base with the target branch. Run it **once** before a pull request is opened or marked ready, and again only if commits land after it. Its purpose is what increment runs cannot see: issues that emerge across commits (the same logic duplicated by different increments, rules drifting between commits, a merge that reintroduced a violation).

- Phases 1–3 and 4a run in full over the branch diff.
- Phases 4b–5 do not re-judge each line: increment runs already did. They look strictly for **cross-commit** concerns: duplicated logic or queries introduced by different commits, inconsistent patterns for the same problem, dead code left behind by later commits.
- **Delivery workflow**, checked once over the branch: every commit message passes [`commit`](../commit/SKILL.md); the PR body, when one exists, follows [`pull-request`](../pull-request/SKILL.md); and the delivery followed [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md): one writer, a branch named and based per its rules, no conversation between agents. A deviation is **Blocking**; fix it (reword unpushed commits, edit the PR body) or report it.
- If the branch diff exceeds 60 changed files, run Phases 4b–5 only over files changed in more than one commit, and state that limit in the verdict.

### 3.3. Pre-existing Code

- Pre-existing defects in code the range did not touch are out of scope, even if genuine.
- Exception: if a pre-existing issue causes project build/lint tooling to fail, treat it as **Escalate**, rather than scope-creeping cleanup.

---

## 4. Verification Phases

### Phase 1: Static Tooling and Tests (Objective → Blocking)
- Run project linters, static type checkers (`tsc`, `mypy`, etc.), and the tests the change touches.
- The full suite's evidence is where it already runs: the commit hook's run on the last commit, or CI on the pushed head at the PR-and-proof stage, whose failure reopens this phase. Run it by hand only when neither runs it, per [the shared machine](../agentic-parallel-work/SKILL.md#5-limits).
- Resolve any syntax error, formatting defect, typing mismatch, or broken test. Never silence alerts with suppression directives without imperative justification.

### Phase 2: Project Rules and Migration Safety (Mandatory → Blocking)

Build a **rule ledger** once per run, then check every file in scope against it.

1. **Enumerate rule sources**: repository `AGENTS.md`/`CLAUDE.md` and every file they point to, every file under `docs/rules/`, and `CONTRIBUTING.md`/`CODING_STANDARDS.md` if present, both on the branch and on `origin/<base>`: a rule the base gained after the branch was cut applies too. List them by name, and add Section 2 of [comments.md](../coding/references/comments.md) as an entry for the comments the reviewed range adds, unless a repository rule overrides it; this entry is never escalated as a mechanizable rule.
2. **Select by applicability**: keep a rule file when its subject matches any path in scope (language, layer, directory, file type). **Test files are in scope**: testing, documentation, and language rules apply to them as much as to production code.
3. **Read each selected file in full.** Never sample a rule file with `head`, `tail`, or `grep`: a rule past the cut-off is a rule never applied.
4. **Extract rules**: short entries of the form *rule → where it applies → how to check it*. For preference-worded standards ("prefer", "avoid", "when possible"), record the conditions under which an alternative is allowed. Apply judgment to decide whether a violation exists; once identified, it is **Blocking** and budget-exempt. If the rule's meaning cannot be resolved from the source, apply the most defensible reading and record it on the change card as a decision to ratify.
5. **Check** every file in scope against every applicable ledger entry.

Reporting obligations:
- Every violation cites the rule **verbatim** (quoted text, rule file and section) and the `file:line` that breaks it.
- Every claimed exception quotes the exception clause that permits it. If no clause can be quoted, the exception does not exist and the violation stands. This applies with equal force to code written by the agent in this run.
- **Mechanizable rules**: when a rule can be checked by a linter, formatter, semgrep pattern, or test-framework setting that the project does not yet run, record one **Escalate** entry per rule proposing that automated check. Do not build the tooling. Each rule is escalated once, not once per violation.

**Migration Safety**: if database schema migrations or DDL files were added or modified, audit them against [database-and-migrations.md](../coding/references/database-and-migrations.md). Any table-locking DDL on active tables, missing `lock_timeout`, non-concurrent index creation, or destructive single-step schema change is **Blocking**. General quality judgments belong in Phase 5.

### Phase 3: BDD Definition of Done Coverage (Objective → Blocking)
For each requirement or acceptance criterion of the task:
1. **Verified via code**: name the test that verifies the behavior through the public interface (`file::test name`, not just a file), adhering to [`testing`](../testing/SKILL.md), and answer in one line: *if this behavior were removed, which assertion would fail?* Tests verifying internal details, adjacent concerns, or the behavior only indirectly do not qualify as coverage. Reason about it; never run mutation testing.
   - **Claims of enforcement** ("at most N", "never", "always", "rejected when"): name the code that enforces the claim (schema, validator, guard). A claim enforced only by prompt prose or documentation is not ✅.
   - **Wiring**: when a behavior exists only because something is registered or composed (plugin list, route table, dependency container, event subscription), ask *if the registration line were deleted, which test would fail?* If none, the behavior lacks coverage: test it through the composed entry point, not the glue in isolation.
2. **Untestable via code**: if the behavior cannot be code-tested ([`testing`](../testing/SKILL.md), Section 5), explicitly declare the following. A behavior that could be enforced by code (a limit a schema can express, a rule a validator can check) is testable: declaring it untestable is not allowed; if enforcing it requires a contract change, the behavior stays uncovered and the change is **Escalate**.
   - what the behavior is;
   - why it cannot be tested via code;
   - how it was verified through alternative means;
   - step-by-step instructions for human manual validation.

3. **Missing infrastructure**: if the behavior could only be tested with infrastructure the project currently lacks, declare it per Item 2 and flag the missing infrastructure as **Escalate**: building it is a decision to ratify, never a silent side effect.

4. **Removed tests**: list the test cases the range deletes, once per run:
   ```bash
   git diff -U0 <range> | grep -E '^-\s*(it|test|describe)(\.\w+)*\(|^-\s*(async\s+)?def test_'
   ```
   Each removed case needs a destination: the behavior was removed on purpose (cite the DoD item or decision), a named replacement test covers it, it is declared per Item 2, or it was a redundant, tautological, or logic-less test deleted as part of approved cleanup (cite the violated rule in [`testing`](../testing/SKILL.md)). A removed test with no destination is **Blocking**. Above 30 removed cases, group them by file.

> 🚨 Any DoD behavior lacking automated tests and lacking an explicit declaration is **Blocking**.

### Phase 4: Test Suite Sanity

Apply [`testing`](../testing/SKILL.md) to the tests in scope. Project testing rules (Phase 2 ledger) prevail over `testing` where they conflict, **except** for vanity coverage thresholds or stale docs contradicting real test tooling: never write trivial, tautological, or over-mocked tests to satisfy a global coverage threshold—cover the behavior at a higher sociable altitude or **Escalate** the contradictory threshold or stale rule to the human.

**4a. Objective checks (Blocking)**, on test lines added or altered in the range:
- a production symbol that is private by convention or visibility (`_name`, `#field`, non-exported) imported or accessed by a test;
- a spy, mock, or monkeypatch replacing an internal collaborator (a module, store method, hook, child component, or class this codebase owns) instead of an external boundary listed in `testing` Section 3;
- a sentinel stand-in (`object()`, `{}` cast to a type, bare `MagicMock()`) where the real collaborator or a thin port fake could run;
- a tautological test: asserting a mock's configured return value, mirroring implementation branches without verifying an observable effect, or asserting compiled SQL strings on a fake ORM session;
- a test for compiler-guaranteed types (`expectTypeOf`), static CSS/config files, or logic-less code (getters, pass-through wrappers, constants, trivial 1:1 mappings).

When no public path exists to reach the behavior, the remedy is a module extraction: **Escalate** instead (`testing` Section 1). Legacy scaffolding already present in the file stays out of scope (Section 3.3), but every newly added test case must pass all Phase 4a blocking checks.

**4b. Judgment checks (Should fix)**: tests prone to breaking during refactoring without behavior change (asserting copy, markup structure, CSS class names, log text, or non-contract collection sizes) and redundant cases inside an otherwise valid test, subject to the Section 5 budget.

### Phase 5: Code Quality and Query Performance (Judgment → Blocking or Should fix)
- **Failure-path questions first.** Before judging style or structure, answer these over the code in scope; each "yes, and nothing handles it" is a candidate finding with a ready-made failure scenario:
  1. **Partial failure**: in an operation of several steps that mutate state (files, config, lock files, remote resources, database rows), what is left behind if step *k* fails, and does a rerun converge ([retries-and-concurrency.md](../coding/references/retries-and-concurrency.md))?
  2. **Delimiters and boundaries**: in parsers, stream handlers, and text protocols, what happens when the delimiter appears inside the payload, or the input is truncated or empty?
  3. **Silent fallbacks**: when an optional value is missing, does the code widen its scope (whole session instead of current turn, all records instead of one) or pick an arbitrary element (`[0]` where the latest was meant)?
  4. **Per-event cost**: in handlers that run per keystroke, per stream chunk, or per render, is work proportional to total history rather than to the event?
  5. **Guards on identifiers**: does a safety check trust a value the caller controls (a name, a flag) instead of the property it is meant to protect?
- Then apply [`coding`](../coding/SKILL.md) references (naming, functions, comments, error handling, code smells, and [database-and-migrations.md](../coding/references/database-and-migrations.md)) to the code in scope, prioritized by impact:
  1. **Operational and bug risk**: hot-path N+1 queries, unindexed filter/join predicates on growing tables, long transactions wrapping external I/O per `database-and-migrations.md`, and severe code smells per [code-smells.md](../coding/references/code-smells.md).
  2. **Change cost**: architectural rigidity below contracts, duplicated logic or queries, missing pagination limits.
  3. **Readability**: function bloat, obscure naming, dead code.
- Prompt text in scope (agent instructions, skills, rule files, tool descriptions) is checked against the Success Validation of [`prompt-engineering`](../prompt-engineering/SKILL.md): a failed item is **Should fix**, or **Blocking** when it breaks a project prompt rule.
- Category mapping per Section 2: credible critical scenario → **Blocking**; other concrete scenario → **Should fix**; no concrete scenario → **Discard**; touches contract/boundary → **Escalate**.
- All remediations adhere to [refactoring-principles.md](../coding/references/refactoring-principles.md): preserved behavior, green tests.
- Architectural smells at module or contract scale are always **Escalate**, never local refactorings.

---

## 5. Loop and Convergence

### Phase Ordering
Execute objective checks (Phases 1, 2, 3, and 4a) first. Then execute judgment checks (4b, 5), classify critical scenarios and project rule violations as **Blocking**, and resolve all Blocking issues before discretionary Should fix remediations. A later discovery of a Blocking issue interrupts discretionary work.

### Budget
- Maximum of **5 Should fix remediations** per run, combining Phases 4b and 5, prioritized strictly by impact. Blocking findings, including critical risks and project standards, never consume this budget and cannot be listed as over budget or justified away.
- Judgment findings exceeding the budget are not deferred; they are named in a single line of the verdict (`Over budget: <title>, <title>`), so the human sees what was left.
- A finding classified **Should fix** never disappears silently: it ends as fixed, justified in one line, or over budget.

### Re-evaluation
- After applying fixes, re-run Phases **1 and 3** in their entirety (they are fast and deterministic).
- Re-run Phase **2** against the existing rule ledger, over the lines changed by the fixes. Do not rebuild the ledger or re-read rule files. Fixes are code like any other: a fix that breaks a ledger rule is Blocking.
- Re-run Phase **4a** over test lines changed by the fixes.
- **Zero second-order discretionary findings**: do not repeat the full Phases 4b–5 review. Inspect every remediation only for newly introduced critical defects or project rule violations; those remain Blocking.

### Iteration Limit
- Maximum of **3 rounds** of evaluate → fix → re-evaluate. This is a stopping limit on autonomous attempts, never an acceptance threshold for Blocking findings.
- If **Blocking** issues persist after round 3, stop with a **blocked** verdict. Report it in the shape of the [delivery report](../ai-assisted-software-development/references/human-facing-communication.md#3-the-delivery-report): the change card, one ❌ line per unresolved finding with its impact, what was attempted, the options, and a recommendation, and the stage line saying the delivery is blocked at stage 3. Do not deliver the code as clean, open or mark a pull request ready, or create a clean checkpoint. A later run must review the unresolved scope again.

### Anti-Oscillation
- If a proposed fix would revert a previous fix, or contradicts a decision already finalized in this review, **preserve the current implementation** and move forward only for discretionary findings. For Blocking findings, stop with a blocked verdict and document the conflict.

### Commit Traceability
- Self-review fixes are separate commits, authored after the implementation commit, adhering to [`commit`](../commit/SKILL.md). Never fold them into the implementation commit, even when the work was not yet committed when the review began: commit the implementation first.

---

## 6. Verdict

The deliverable is **clean** at the agent layer when:

- zero **Blocking** issues exist;
- every reported **Should fix** was remediated, justified in a single sentence, or named as over budget;
- every **Escalate** finding is on the change card as a decision to ratify.

Record a concise traceability log: the reviewed range and mode, the rule files in the ledger, the DoD table with named tests, the removed-test destinations, what was fixed, what was justified, what was over budget, and what was escalated. Findings classified **Discard** are not recorded.

**Evidence of execution**: a phase without its evidence in the log (Phase 1 commands and results, Phase 2 ledger, Phase 3 table and removed-test list, Phases 4–5 files examined) did not run, and the verdict is not clean. When the review is delegated to a subagent, its brief carries the absolute path to this skill, and a report lacking this evidence is rejected, not relayed.

**Open escalations** are carried forward: branch mode lists every Escalate recorded on the branch that the human has not resolved, so it reaches the pull request instead of being lost in an earlier run.

**Checkpoint**: only when the verdict is clean and all work is committed, mark `HEAD` so the next increment starts there. A blocked verdict never creates or updates a clean checkpoint:

```bash
git notes --ref=self-review add -f -m "<increment|branch> clean <ISO-8601 date>" \
  -m "Escalate: <title>" HEAD   # one -m per open escalation, if any
```

Branch mode collects the open escalations recorded on the branch with `git log --notes=self-review --format=%N <merge-base>..HEAD | grep '^Escalate:'`.

The note stays local (git does not push notes by default) and never alters commit history.

---

## 7. Escape Classification

When a later review accepts a rules, tests, or code-quality finding on code this pipeline authored, the reviewing skill classifies why self-review let it through, per [escape-classification.md](references/escape-classification.md). Escaped findings never open a self-review round of their own.

---

## 8. Success Validation

- [ ] Scope was a git range (increment from the checkpoint, or branch against the merge-base), including merges and commits by any other agent or session, never an author-written summary; branch mode ran at most once per head commit, with Phases 4b–5 restricted to cross-commit concerns.
- [ ] Objective checks (Phases 1–3, 4a) ran before judgment checks (4b, 5); the rule ledger lists every applicable rule file, on the branch and on the base, each read in full, test files included; every violation and claimed exception quotes the rule; mechanizable rules without automated checks were escalated once each; migrations and queries were audited against [database-and-migrations.md](../coding/references/database-and-migrations.md) when database code changed.
- [ ] Every ✅ DoD behavior names its test and the assertion that would fail without it, enforcement claims name the enforcing code, wiring behaviors are tested through the composed entry point, and every removed test case has a destination.
- [ ] Failure-path questions were answered before code-quality judgment; at most 5 Should fix remediations across at most 3 rounds, each ending fixed, justified, or over budget; no critical defect or project rule violation used that budget; fixes were re-checked against Phases 1–3 and 4a; every contract, boundary, or dependency direction change was decided through `software-designing` and shown on the change card as a decision to ratify.
- [ ] Commit messages follow `commit`, the PR body follows `pull-request`, and the delivery followed `agentic-parallel-work` (one writer, standard branch, no side conversation between agents).
- [ ] The log carries evidence for every phase (delegated runs without it were rejected); tests pass after the final remediation commit; fixes are committed separately; a clean checkpoint note is on `HEAD` only when zero Blocking findings remain.
