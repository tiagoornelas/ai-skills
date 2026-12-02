---
name: coding
description: >-
  Instructions and guidelines for implementing, writing, testing, and
  refactoring software code. Must be triggered whenever developing or modifying
  code in any project: new features, bug fixes, refactorings, and automated
  tests.
---

# Coding

## Starting Work
Before the first edit, load [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md) and work on the delivery's own branch and worktrees: one worktree per repository, all with the same branch name.

## Testing
Before writing or modifying any test, load [`testing`](../testing/SKILL.md) in full, then apply [test-driven-development.md](../testing/references/test-driven-development.md).

## Comments
Code explains itself: write no comment except those [comments.md](references/comments.md) lists.

## Debugging
Fix bugs at the root cause following [debugging.md](references/debugging.md).

## Refactoring
Refactor before modifying code that is difficult to change, and after every passing test, restricted to the code touched by the current task, following [refactoring-principles.md](references/refactoring-principles.md).

## References

| Reference | Load when… |
| :--- | :--- |
| [`testing`](../testing/SKILL.md) | Writing, reviewing, or refactoring automated tests. |
| [test-driven-development.md](../testing/references/test-driven-development.md) | Beginning to implement a task or fix a bug. |
| [refactoring-principles.md](references/refactoring-principles.md) | Refactoring, or evaluating whether a structural improvement is worth the investment now. |
| [debugging.md](references/debugging.md) | Investigating a bug or a failing test, or when a fix did not work. |
| [domain-models-and-types.md](references/domain-models-and-types.md) | Writing stateful or branching logic, designing types or signatures, or parsing external data. |
| [retries-and-concurrency.md](references/retries-and-concurrency.md) | Writing jobs, commands, scripts, or backfills that mutate state, or when concurrent actors may write the same state. |
| [measuring-performance.md](references/measuring-performance.md) | Running a benchmark, or reporting or acting on a performance number. |
| [naming.md](references/naming.md) | Naming variables, functions, classes, or internal fields. |
| [functions.md](references/functions.md) | Writing, splitting, or reviewing functions. |
| [comments.md](references/comments.md) | Authoring, modifying, or reviewing any code. |
| [error-handling.md](references/error-handling.md) | Code may fail (I/O, network, external input, third-party services), or dealing with `try/catch`, error returns, or nullable types. |
| [code-smells.md](references/code-smells.md) | Evaluating or cleaning up code below contracts (conditionals, state, internal data, code placement). |
| [database-and-migrations.md](references/database-and-migrations.md) | Writing, reviewing, or refactoring database migrations, schema DDL, queries, or ORM access patterns. |
| [`prompt-engineering`](../prompt-engineering/SKILL.md) | The change creates or edits text a model reads as instruction: prompts, agent instructions, skills, rule files, tool descriptions. Mandatory, even for a one-word change. |
| [`design-patterns`](../design-patterns/SKILL.md) | Evaluating structural refactoring, object creation, or behavioral decoupling patterns under strict parsimony. |

For material architectural opportunities encountered during normal work, follow the [proportional observation rule](../ai-assisted-software-development/SKILL.md#5-derived-operational-workflows); use [improve-architecture](../improve-architecture/SKILL.md) when a dedicated investigation is requested.

## Quality Gate
Upon completing code changes, commit them with [`commit`](../commit/SKILL.md) and run [`agent-self-review`](../agent-self-review/SKILL.md) until a clean branch-mode verdict, then carry the delivery through [stage 4 of `agentic-parallel-work`](../agentic-parallel-work/SKILL.md#2-the-stages) without stopping: the draft PR with [`pull-request`](../pull-request/SKILL.md), [`provide-evidence`](../provide-evidence/SKILL.md) verify on the head, and the delivery report. A clean self-review is not a place to stop.

---

## Success Validation

- [ ] Changes were made on the delivery's branch and worktrees per [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md), never in a checkout shared with other work.
- [ ] Implementation was test-driven (TDD) adhering to [test-driven-development.md](../testing/references/test-driven-development.md).
- [ ] Tests verify observable behavior through public interfaces adhering to [`testing`](../testing/SKILL.md).
- [ ] Refactorings preserved behavior with green tests adhering to [refactoring-principles.md](references/refactoring-principles.md).
- [ ] All modifications passed [`agent-self-review`](../agent-self-review/SKILL.md) with a clean branch-mode verdict on committed work, and the delivery went on through `pull-request`, `provide-evidence`, and the delivery report.
