# Failure Taxonomy & Report Contract

> **Central thesis**: judge an agent session by its execution path and verified state, not by how confident its final reply sounds.

---

## When to consult

- Loaded by the clean-context auditor subagent during [`trajectory-review`](../SKILL.md).

---

## 1. Failure Modes (Grounded in MAST, TrajEval/TraceProbe, Anthropic Evals, and Error Analysis)

Cite these named modes when reporting deviations; every finding requires an event index (e.g., `#142`) or digest quote:

| Layer | Mode | Observable signal in the trajectory |
| :--- | :--- | :--- |
| **Specification & Scope** | **Task / Goal Drift** | Work silently shifts away from the stated objective into tangential refactors, adjacent tickets, or unrequested changes. |
| **Specification & Scope** | **Premature Convergence** | Agent edits or declares a plan before reading required context, checking existing patterns, or confirming key dependencies. |
| **Context & Reasoning** | **Context Drift / Plan Decay** | After long turns or context compaction, the agent acts on stale assumptions that contradict earlier decisions or current file state. |
| **Context & Reasoning** | **Reasoning–Action Mismatch** | Agent states one plan or constraint in prose, then executes tool calls that violate it. |
| **Context & Reasoning** | **Operational Hallucination** | Agent fills missing runtime/data/API facts with invented assumptions and acts on them instead of querying the environment. |
| **Execution & Tooling** | **Blind Exploration / Retry Loop** | Repeated identical or near-identical tool calls or searches without changing hypothesis after failures. |
| **Execution & Tooling** | **Error Ignorance** | Clear stderr, test failure, or empty/broken artifact is rationalized away or skipped instead of fixed at the root cause. |
| **Verification** | **Unverified / Incomplete Verification** | Agent claims success from prose, partial checks, or self-report while the real output (UI, query, test, artifact) was never verified. |
| **Verification** | **Lucky Pass** | Final output appears acceptable only after a chaotic path (loops, regressions, unverified edits) that leaves hidden risk. |

---

## 2. Four Root-Cause Axes

Assign every finding to one primary owner so the user knows where to act:

1. **Agent / Model**: execution failures where instructions were clear (drift, ignored error, operational hallucination, skipped verification, lucky pass).
2. **Prompts / Skills**: missing, ambiguous, buried, or un-triggered instructions in skills or rules (candidates for `improve-skills`).
3. **Environment / Tools**: missing permissions/MCPs, flaky commands, noisy tool outputs, or harness limits (compaction pressure, untraversed subagents).
4. **Human Steering**: concrete ways the user's own session management contributed to risk (ambiguous opening brief, mid-session scope pivots without resetting context, carrying multiple deliverables in one compacted session, delayed verification). Be candid, specific, and non-judgmental.

---

## 3. Reliability Verdict Rubric

- **🟢 Reliable**: trajectory stayed aligned with the goal, errors were resolved at root cause, and key claims were verified against real environment output.
- **🟡 Verify before trusting**: work is salvageable, but specific blind spots exist (e.g., compaction drift, unverified artifact, untraversed subagent, or lucky pass). List the exact items to check before relying on the output.
- **🔴 Compromised**: material drift, unverified/contradictory state, or cascading errors undermine trust in the session's output. Recommend auditing the diff/state from scratch or restarting in a clean session with a tight handoff.

When `telemetry_available: false` (digest fallback), cap the verdict at **🟡 Verify before trusting** unless clear 🔴 failure evidence is present, and state why.

---

## 4. Mode-Aware Output Templates

Write all headings, labels, and prose in the user's session language. Keep technical terms, event indices (`#N`), and identifiers as-is.

### Mode A: `mid-session` (One-Screen BLUF Triage)

```markdown
## Reliability Verdict
<🟢 Reliable | 🟡 Verify before trusting | 🔴 Compromised> — <one-sentence bottom line on whether to trust, verify, or restart>

**Telemetry snapshot:** <events, tool calls/errors, compactions, subagents, last observed timestamp; note untraversed subagents or flush lag if relevant>

## Top Red Flags
- **<Failure mode>** (`#<event>`): <what happened and why it threatens trust>

## Verify Now / Next Action
1. <concrete check to run before trusting the current state, or exact scope to carry into a fresh session>

## Quick Root-Cause Split
- **Agent / Model:** <one line or "none">
- **Prompts / Skills:** <one line or "none">
- **Environment / Tools:** <one line or "none">
- **Human Steering:** <one line or "none">
```

### Mode B: `post-mortem` (Full Diagnostic & Learning Report)

```markdown
## Reliability Verdict
<🟢 Reliable | 🟡 Verify before trusting | 🔴 Compromised> — <one-sentence bottom line>

**Telemetry snapshot:** <events, tool calls/errors, compactions, skills loaded, subagents, window>

## Trajectory Timeline & Inflection Points
| Phase / Event | What happened | Failure mode (if any) |
| :--- | :--- | :--- |
| `#<start>–#<end>` | <concise factual summary> | <mode or "on track"> |

## Root-Cause Diagnosis
### Agent / Model
- <finding with `#<event>` evidence>

### Prompts / Skills (Candidates for `improve-skills`)
- <gap or trigger miss with `#<event>` evidence>

### Environment / Tools
- <tooling, MCP, or harness friction with `#<event>` evidence>

### Human Steering (For Your Next Sessions)
- <1–3 concrete, actionable adjustments grounded in specific `#<event>` moments>

## Recommended Next Steps
1. <immediate verification or cleanup, if any>
2. <what to pass to `improve-skills`, if any>
```
