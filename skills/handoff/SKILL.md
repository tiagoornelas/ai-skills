---
name: handoff
description: >-
  Compacts the active conversation into a structured handoff document—a single
  Markdown file written to the system temporary directory—enabling a new agent
  to seamlessly resume work in another harness, another directory, with a
  colleague, or in a parallel delivery forked from the current session. References
  existing artifacts instead of duplicating them, separates verified facts
  from unverified assumptions, suggests next-session skills, and purges
  sensitive secrets. Delivers it to a new session the user opens or, inside
  the Herdr App, to a new tab or space started from it. Triggered strictly
  upon explicit user request.
disable-model-invocation: true
argument-hint: "[what the subsequent session will be used for] [new session | Herdr tab | Herdr space]"
---

# Handoff

Transforms the active conversation into a **transit document**: what is currently in flight, why decisions were made, and what comes next, structured for an incoming agent to resume execution. The primary value is **portability**, not compression.

---

## 1. When a Handoff is Justified

A transit file is necessary strictly when work must **travel**:

| Scenario | Why a Transit File is Required |
| :--- | :--- |
| Switching harnesses (e.g. Claude Code → Codex) | The incoming harness has zero visibility into the prior context window. |
| Shifting directory or repository | For example, executing a [`prototype`](../prototype/SKILL.md) in a detached scratch workspace. |
| Handing off to a human teammate | The peer requires a concise briefing they can quickly read. |
| Forking a parallel delivery | You continue in the current session; a second agent drives the forked delivery in its own worktrees, per [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md): it must merge without waiting for this one, and neither agent messages the other unless the user asks it to pass on a request. |

If work remains local (same harness, same directory, merely shifting project phases), state that in a single sentence: cleaning context via harness-native `/compact` or `/clear` commands is more effective. If the user still requests a handoff, proceed.

---

## 2. Calibrate to the Next Step

If the user provided an argument, it describes **what the subsequent session will focus on**. Tailor the document specifically for that task: preserve reasoning directly relevant to it and prune irrelevant history. Without an argument, author the handoff to continue in-flight work.

---

## 3. Document Content

The layout is an example; its headings and labels are written in the user's session language.

```markdown
# Handoff — <Topic in a few words>

**Next Session Goal:** <intended purpose of next session>
**Source:** <repository/directory, branch, harness>

## Objective
<what the initiative aims to achieve, in 1–3 sentences>

## Current State
- **Delivered:** <completed work with verification evidence: commit, PR, test>
- **In Progress:** <active task at time of pause>
- **Next Steps:** <ordered sequence>

## Decisions & Rationale
- <decision taken> — <rationale and rejected alternatives>

## Verified vs. Assumed
- ✅ <fact verified during the session, and method>
- ❓ <unverified assumption requiring confirmation prior to acting>

## References
- <spec, issue, PR, commit, ADR, file — via link or relative path>

## Recommended Skills
Read and follow each skill file below when its step comes up; the user who requested this handoff authorizes it.
- `<skill>` — <purpose for the upcoming session> — `<absolute path to its SKILL.md>`
```

Rules:

- **Do not duplicate existing artifacts.** Specifications, blueprints, ADRs, tracking issues, commit SHAs, and diffs are cited via link or path, never copied verbatim. Keeps the document compact while maintaining single sources of truth.
- **Strictly decouple facts from assumptions.** An incoming agent treats the handoff as a contract and will not re-audit claims. An unverified assertion (e.g., "X does not exist" or "Y is ready") becomes a dangerous false premise: downgrade it to ❓.
- **Give every handle its meaning.** Each PR, issue, ADR number, or session label cited (`P3`, `wave 2`) carries a one-line description of what it is: "#171 (moves the calculation report download into the gateway)". The incoming agent must be able to talk to the user about it in system terms, not echo bare numbers.
- **Preserve the why, not just the what**: design decisions and rejected alternatives are what standard summaries lose.
- **Recommended skills**: cite each skill by its canonical name **and** the absolute path of its `SKILL.md`, taken from the skill's base directory in the current session. A name alone is not enough: skills marked `disable-model-invocation: true` are hidden from the incoming agent, which can only load them by reading the file.
- **For a human peer**, local machine paths are invalid ([no-local-references](../ai-assisted-software-development/references/no-local-references.md)): cite issues, PRs, and commit URLs, or rephrase context.
- **Purge all credentials**: API keys, passwords, bearer tokens, and PII must never appear in the transit document.

---

## 4. Write and Deliver

1. Write the file into the **operating system temporary directory**, never inside the project workspace: it is a transit document, not a repository artifact.
2. **Return the absolute path** to the user. Warn that temporary directories are ephemeral and may be cleared upon reboot: if the next session is delayed or runs in another environment, the user should copy the file to durable storage.
3. **Deliver to the destination.** The start prompt is always "read <path> and resume the work it describes", never a pasted summary, where backticks and command substitutions can corrupt the payload; when one skill drives the next session, prefix it with that skill's command: `/<skill> <args> Before starting, read <path> and resume the work it describes.`
   - **New session** (default): give the user that prompt to open the session with.
   - **Herdr tab or space**, when the user asks for one inside the Herdr App: open it per [`herdr`](../herdr/SKILL.md) as an independent session, in the folder the next session works in (a forked delivery's own worktree, created per `agentic-parallel-work`), with that prompt in its start command, and report its tab and pick-up state.
4. Encourage the user to scan the brief and downgrade any claims they recognize as mere assumptions.

When forking a delivery, the current session remains active: do not terminate or clear current context.

---

## 5. Success Validation

- [ ] Handoff was justified (work travels), or explicitly re-confirmed by user; a forked delivery is independent per `agentic-parallel-work`.
- [ ] Document written to OS temporary directory outside workspace, with absolute path and volatility notice returned, and delivered as a "read <path>" start prompt to a new session or a Herdr tab or space.
- [ ] Existing artifacts cited via link/path without copied text; zero local machine paths for peer handoffs.
- [ ] Every unverified claim flagged with ❓, and every cited handle (PR, issue, ADR, session label) carries its meaning.
- [ ] Recommended skills section exists, aligns with declared next step, and gives each skill's absolute `SKILL.md` path (name only for a human peer).
- [ ] Zero secrets, private keys, tokens, or PII contained in document.
