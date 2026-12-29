---
name: improve-product
description: >-
  Discovers and proposes concrete product improvements for a repository's
  product in a stateless, read-only pass: reads live product reality, real
  usage data when available, and external benchmarks, traces real user journeys
  to find workflow gaps and missing measurements, and presents a plain-language
  proposal tree for human approval. Triggered when asked to suggest product
  improvements, find product gaps, run continuous product discovery, or decide
  what to build next in a product.
argument-hint: "[product area, user flow, or goal — default: whole product]"
---

# Improve Product

An explicit, stateless entry point for continuous product improvement. Reads only live sources on each run, writes no state files, and modifies nothing until the user chooses what to pursue.

---

## 1. Read Live Product Reality

Inspect what exists right now before proposing anything:

- **Product and codebase**: README, product docs, user-facing routes, screens, or CLI commands, and recent `git log` (around the last 20 commits).
- **Existing backlog and past decisions**: open and closed issues and pull requests (via `gh` or available tracker tools) so you do not re-propose work already tracked or recently rejected.
- **Real usage and feedback data**: telemetry, error logs, analytics, or feedback files already accessible in the repository or environment. Before basing a proposal on this data, check in it which role really performs each step, cross the candidate variables to rule out confounders, and compare recent cohorts only with mature ones at the same age. When no usage data exists, state that gap explicitly instead of inventing user quotes or assumed pains.
- **External benchmark**: run targeted web searches on direct competitors or category references when external comparison adds concrete evidence.

---

## 2. Map Real User Journeys and Find Gaps

Trace the product's core end-to-end flows—how a real user completes their actual job—and locate concrete **gaps** where:

- the product stops halfway and pushes work to manual steps outside the system;
- data or capabilities already in the product stay disconnected from the next step of the flow; or
- product decisions are made in the dark because a key number is not measured yet.

Filter out generic wishlists and ideas that are easy for AI to build but carry ongoing maintenance cost without clear user value, per [`scope-review`](../scope-review/SKILL.md).

---

## 3. Present the Read-Only Proposal Tree

Write an executive **one-screen report** in the user's session language. Use plain, direct language—no product-management jargon and no numeric scores or rankings.

Include four sections:

1. **Sources and Data Gaps**: what live sources and benchmarks were inspected, and what real usage or feedback data is missing.
2. **Proposal Tree by User Flow**: a Unicode box-drawing tree grouping **3 to 5** high-value proposals under the real user flows they improve. Under each proposal, state:
   - **Gap**: the concrete friction or missing step, tagged with its source (`product evidence`, `benchmark`, or both).
   - **Full idea** and, when a smaller option exists, **Leaner version**.
   - **Data to measure**: the concrete metric that proves whether the change worked. Add an optional A/B test or small experiment only when it genuinely fits; do not force experiments onto every item.
   - **Change weight**: one level from [`design-weight`](../design-weight/SKILL.md) (`local`, `internal`, `boundary`, or `architecture`).
3. **Key Data Worth Collecting**: 1 to 3 measurements the product does not track today that would unlock better product decisions, even before building new features.
4. **Cut on Purpose**: 1 to 2 tempting ideas explicitly left out, with why their continuing cost outweighs their benefit.

---

## 4. Human Gate (Opt-In)

Product scope and behavior are Human Layer decisions. Stop after presenting the report and ask what the user wants to do with each item:

- stress-test behavior and business rules via [`grill-me`](../grill-me/SKILL.md);
- test a UI or logic fork cheaply via [`prototype`](../prototype/SKILL.md);
- log as actionable tasks via [`report-work`](../report-work/SKILL.md);
- build an approved item as a standard delivery via [`software-designing`](../software-designing/SKILL.md), [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md), and [`coding`](../coding/SKILL.md); or
- discard it.

When a product benefits from periodic read-only discovery, suggest scheduling a recurring run via [`roostr`](../roostr/SKILL.md) without creating it unprompted.

---

## Success Validation

- [ ] Live product reality, recent history, existing issues or PRs, available usage data, and relevant benchmarks were inspected without creating or reading local state files.
- [ ] Data behind a proposal was checked for real roles, confounders, and immature cohorts; missing usage or feedback data was declared plainly, with zero invented user quotes or assumed pains.
- [ ] Proposals trace concrete gaps in real user flows, written in plain language without product-management jargon or numeric scores.
- [ ] Every proposal includes its evidence source, full and leaner option when applicable, what to measure (with optional A/B experiment only where it fits), and its `design-weight` level.
- [ ] The report lists 1 to 3 key data blind spots worth measuring and 1 to 2 tempting ideas cut on purpose.
- [ ] Zero files, issues, PRs, or scheduled jobs were created or modified before explicit user approval.
