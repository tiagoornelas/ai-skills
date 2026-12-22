---
name: trajectory-review
description: >-
  Audits how an AI agent session ran, usually after it ended, by extracting
  deterministic telemetry from the transcript and delegating a read-only
  review to a fresh clean-context subagent. Evaluates reliability, context
  drift, verification gaps, lucky passes, tool loops, and root causes across
  four axes (agent/model, prompts/skills, environment/tools, and human
  steering), handing off prompt improvements to improve-skills without editing
  files. Triggered when the user asks to review or audit a session trajectory
  or diagnose why a session went off track, and by i-dont-trust-you as its
  check of how a live session ran. A user who lost confidence in ongoing work
  gets i-dont-trust-you instead.
argument-hint: "[session-id or transcript path] [mid-session|post-mortem]"
---

# Trajectory Review

Read-only audit of how an agent session actually ran, separate from what the agent claims it did. Never edit project code, skills, or transcripts; route durable skill or rule fixes to [`improve-skills`](../improve-skills/SKILL.md).

## 1. Set Mode and Locate the Transcript

Determine **mode** from the user's request:
- `mid-session` when auditing an active session, as [`i-dont-trust-you`](../i-dont-trust-you/SKILL.md) does.
- `post-mortem` when auditing a finished or past session for root causes and learning.

Locate the target transcript without reading the body of any unrelated session:
1. If the user gave a file path or session ID, or the harness exposes the current session ID in context, pass it directly to `scripts/extract_trajectory.py`.
2. Otherwise, run:
   ```bash
   python3 <skill-dir>/scripts/extract_trajectory.py --list-recent --cwd "<current-working-dir>"
   ```
   Match the current session's opening prompt against the listed metadata. If several sessions still match, ask the user which one to audit.
3. **Digest fallback**: when `python3` is unavailable, no transcript exists for the harness, or the extractor reports `unsupported_format`, write a tight structured digest of the session (goal, key turns, tool errors, compactions, user corrections, and unverified claims) and continue to Step 3 with `telemetry_available: false`.

## 2. Extract Deterministic Telemetry

Run the extractor on the resolved target:

```bash
python3 <skill-dir>/scripts/extract_trajectory.py "<target>"
```

Record the full output. It gives event-indexed counts (compactions, tool calls and errors, repeated-call loops, skills loaded, subagents spawned, last observed timestamp) and the user-turn spine so the auditor inspects only targeted slices.

## 3. Delegate to a Clean-Context Auditor

Launch **one fresh, read-only subagent** briefed verbatim with [auditor-brief.md](references/auditor-brief.md), per [subagent-delegation.md](../ai-assisted-software-development/references/subagent-delegation.md). Pass:
- The mode (`mid-session` or `post-mortem`) and the user's session language.
- Absolute paths to [failure-taxonomy.md](references/failure-taxonomy.md), `scripts/extract_trajectory.py`, and the transcript target (or the Step 1 digest when `telemetry_available: false`).
- The full Step 2 telemetry output.

An active session that may be drifting must never grade itself. Fall back to running the audit in-context only when the harness has no subagent tool; when doing so, prepend a one-line caveat noting reduced independence.

## 4. Present the Report

Present the auditor's report verbatim in the user's session language; when `i-dont-trust-you` called it, that skill says what to show. Prepend a caveat only when `telemetry_available: false` (capping verdict confidence) or when the audit ran without a clean-context subagent.

## References

| Reference | Load when… |
| :--- | :--- |
| [auditor-brief.md](references/auditor-brief.md) | Briefing the clean-context auditor subagent (Step 3). |
| [failure-taxonomy.md](references/failure-taxonomy.md) | Loaded by the auditor to classify failures, score reliability, and format the report. |

---

## Success Validation

- [ ] Target transcript was resolved without reading the body of any unrelated session, or a structured digest was built when no readable transcript or `python3` was available.
- [ ] Deterministic telemetry was extracted before qualitative review, or its unavailability was explicitly flagged.
- [ ] Qualitative audit ran in a fresh, read-only subagent briefed with [auditor-brief.md](references/auditor-brief.md), or reduced independence was explicitly noted when the harness lacks subagents.
- [ ] The report matched the requested mode (`mid-session` or `post-mortem`), cited event indices or digest evidence, and kept secrets redacted.
- [ ] Root causes separated agent/model, prompts/skills, environment/tools, and human steering, routing prompt/rule improvements to `improve-skills` as candidates.
- [ ] No code, skill, rule, or transcript file was modified.
