---
name: testing
description: >-
  Defines what constitutes a high-value automated test, the default test
  portfolio (sociable component tests, pure-logic units, thin in-memory port
  fakes, contract fixtures), mocking boundaries, what not to test, and
  risk-based TDD. Must be loaded before writing, reviewing, or refactoring
  automated tests in any project; referenced by coding, agent-self-review,
  pr-code-review, and improve-tests.
---

# Testing

> **Central thesis**: the unit of a test is an **observable behavior through a public interface**, not a class or method. A good test runs real internal collaborators, asserts observable outcomes, and **breaks only when observable behavior changes**, never during internal refactoring.

---

## 1. Test Portfolio

Choose the lightest altitude that exercises real behavior without mocking internals:

| Posture | Test Type | When to Use |
| :--- | :--- | :--- |
| **Prioritize** | **Component / Sociable Tests** | Default for UI components, modules, stores, hooks, and use cases: run real internal collaborators together, doubling only external boundaries. |
| **Prioritize** | **Pure-Logic Unit Tests** | Discrete calculations, business rules, parsers, and state machines (input → output, no I/O). |
| **Prioritize** | **Thin In-Memory Port Fakes** | Lightweight code implementations of domain ports (e.g., an in-memory map repository) for use cases that touch external storage. |
| **Prioritize** | **Contract Fixtures** | Payloads verified against the real upstream/downstream contract so boundary doubles do not drift. |
| **Prioritize** | **Static Analysis and Types** | Type checkers, linters, and static rules for type shapes and structural invariants—never duplicated as runtime tests. |
| **Repo-ordered only** | **End-to-End (E2E)** | Only when the repository explicitly mandates E2E, restricted to critical user journeys without duplicating component or unit coverage. |
| **Do not write** | **Solitary Mocked Unit Tests** | Mocking internal collaborators couples tests to implementation and proves mock wiring rather than behavior. |
| **Do not write** | **Heavy / Emulated DB Integration Tests** | Avoid Testcontainers, test databases, and emulated SQL suites for application logic; they add heavy setup and maintenance cost. |
| **Do not write** | **DOM / Visual Snapshots** | Break on harmless layout changes and encourage blind updates. Snapshots are acceptable only when the captured payload **is** the public contract (e.g., a REST JSON response). |

- **Never expose internal symbols solely for testing.** Nothing is exported, widened to public visibility, or accessed via reflection or private fields just so a test can reach it.
- If an internal piece cannot be tested through the public interface, extracting it into its own module is an architectural decision (Human Layer).

---

## 2. Tests Break Only When Behavior Changes

Do not assert on:

- **Text**: prompt wording, marketing copy, visual UI labels, error strings, or log messages.
- **Structure**: DOM/markup nesting, CSS classes, inline styles, internal call sequences, private fields, or collection sizes that are not the contract.

**Component litmus test**: *If CSS and markup change completely while behavior stays identical, does the test still pass?* If not, rewrite it.

### UI Text: Locate, Assert, Source

| Operation | Rule |
| :--- | :--- |
| **Locate** | Query as a user or assistive technology does: `getByRole(role, { name })` or `getByLabelText` first; `data-testid` only when no accessible semantics exist. |
| **Assert** | Do not assert copy (`toHaveTextContent`, `getByText` as the assertion), except when the text is the contract itself or computed by logic under test (e.g., `"9+"`, a formatted date). |
| **Source** | Resolve expected labels from the same source the component renders (exported constant, i18n catalog, registry lookup); never copy literals. When no importable source exists, declare the literal once per test file. |

---

## 3. Test Doubles Only at External Boundaries

- Use test doubles strictly at boundaries outside runtime control: third-party services, network I/O, system clock, randomness, and LLM APIs.
- **Internal collaborators run for real.** Never stub internal modules, stores, hooks, services, or child components with module mocks (`vi.mock`, `monkeypatch.setattr`), spies, or sentinel stand-ins (`object()`, `{}` cast to a type, bare `MagicMock()`).
- **Thin port fakes over ORM/framework fakes**: implement domain ports in memory rather than faking ORM sessions, query builders, or asserting compiled SQL strings. See [dependency-direction.md](../software-designing/references/dependency-direction.md).
- **Mock accuracy**: boundary doubles must match the real external response format, not optimistic internal types.

---

## 4. Repository Infrastructure and Database-Intrinsic Invariants

- **Inspect reality, not prose**: determine a repository's real test infrastructure from its test directories, runner config, pre-commit hooks, and CI workflows—never trust prose claims in `AGENTS.md` or `CLAUDE.md` alone.
- **Use existing runners and conventions.** Introducing new test infrastructure (runners, containerized databases, browser harnesses) is a Human Layer decision presented for ratification, never a side effect of a task.
- **Database-intrinsic invariants** (row locks, transaction isolation, SQL aggregations, schema constraints): never fake an ORM session to pretend they are tested. Declare them untestable via code with concrete real-environment verification steps, unless an existing real-database harness executes them in CI.

---

## 5. What Not to Test

Do not write automated tests for:

- **LLM prompt prose** and agent instructions;
- **visual UI layout**, CSS files, and marketing copy;
- **static configuration** files;
- **logic-less code**: getters, pass-through wrappers, constants, declarative glue code, and trivial 1:1 mappings without branching or domain rules;
- **compiler-guaranteed types** (`expectTypeOf` or type-shape assertions already checked by `tsc`, `mypy`, or similar);
- **element existence without behavioral purpose** (asserting a `<div>`, `<span>`, or icon renders when removing it breaks no user-facing behavior).

Test what the system **does** with external inputs (e.g., parsing, validating, and routing a stubbed LLM response). Behaviors that cannot be verified via code are **declared**: what the behavior is, why it is not code-testable, how it was verified, and manual validation steps.

**Prompt evals** are distinct from code tests. Create or edit evals only when explicitly requested.

---

## 6. Selecting What to Test and Test Quality

- **Test for risk, not vanity coverage.** Concentrate tests where failure has the highest likelihood and impact. Never write trivial, tautological, or over-mocked tests to satisfy a global coverage threshold: cover the behavior at a higher sociable altitude or escalate the threshold/exclusion gap to the human.
- **Explore edge cases**: empty inputs, zero, negative numbers, invalid payloads, and boundary limits.
- **Every bug begins with a reproducing test** ([test-driven-development.md](references/test-driven-development.md)).
- **Fresh fixture per test**: no shared mutable state; execution order never matters.
- **One behavior per test**: its name states the scenario and expected outcome, and its assertion messages say what each check proves, never a docstring or comment unless a repository rule requires one; fast and deterministic.

---

## Red Flags

- Tautological tests: asserting a mock's configured return value, mirroring implementation branches step by step, or asserting `toHaveBeenCalled` without verifying an observable effect.
- Fake ORM/database sessions simulating query execution or asserting compiled SQL strings.
- Module mocks, spies, or monkeypatches replacing internal collaborators, stores, hooks, or child components.
- Sentinel stand-ins (`object()`, empty casts, bare `MagicMock()`) where a real collaborator or thin port fake can run.
- Tests for logic-less code (getters, pass-through wrappers, constants), compiler-guaranteed types, CSS/static assets, or purposeless element existence.
- Assertions on UI copy, HTML markup, CSS classes, log messages, or non-contract collection sizes; DOM layout snapshots.
- Private symbols exported or widened solely for testing.
- Registration or wiring behavior (plugin list, route table) with no test that fails if the registration line is deleted.
- Conditionally skipped suites (`skipif`, `.skip`) hiding unexecuted coverage under a green run.
- A test that has never failed, or a test breaking during behavior-preserving refactoring.

---

## References

| Reference | Load when… |
| :--- | :--- |
| [test-driven-development.md](references/test-driven-development.md) | Beginning to implement a task or fix a bug. |

---

## Success Validation

- [ ] Tests exercise observable behavior through public interfaces at sociable component or pure-logic altitude, with real internal collaborators.
- [ ] Test doubles sit strictly at external boundaries, match real contracts, and use thin domain-port fakes rather than ORM/framework session fakes or sentinel stand-ins.
- [ ] Zero tautological tests, logic-less code tests, compiler-redundant type tests, DOM snapshots, or tests written merely to pad coverage thresholds.
- [ ] Database-intrinsic invariants and other non-code-testable behaviors are explicitly declared with verification steps rather than faked.
- [ ] Repository test infrastructure was verified from actual test directories and runner configs rather than prose docs alone.
- [ ] Every test is isolated, deterministic, fast, and passes the refactoring litmus test.
