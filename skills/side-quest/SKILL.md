---
name: side-quest
description: >-
  Spins off an independent side task into a separate session without derailing
  the current task's focus or trajectory. Packages a self-contained brief
  (objective, verified context, scope boundary, and definition of done) without
  creating local handoff files or coupling to any specific terminal or tool,
  dispatching it through whatever launcher is available or returning a
  ready-to-paste prompt. Triggered strictly upon explicit user request.
disable-model-invocation: true
argument-hint: "[side task to spin off]"
---

# Side Quest

Packages an independent side task so it runs in a separate session while the current session stays on its main track. Creates no local handoff files and depends on no specific terminal, multiplexer, or orchestrator.

---

## 1. Isolate the Side Task

Extract only what the separate session needs to execute independently; drop unrelated history from the current conversation:

- **Objective**: what the side task must achieve, in 1–2 sentences.
- **Verified context**: repository, branch, relevant files, and facts verified in this session. Mark any unverified assumption with ❓ so the new session checks it before acting.
- **Scope boundary**: what the side task owns and what it must not modify so it never collides with work in flight here.
- **Definition of done**: concrete outcome or check that proves the side task is complete.
- **Recommended skills**: canonical skill names relevant to the side task, when applicable.

Rules:
- Cite existing files, issues, PRs, or commits by path or link instead of copying their contents.
- Give every handle (PR, issue, ADR) its plain meaning in one phrase.
- Strip all secrets, tokens, private keys, and PII.

---

## 2. Dispatch Without Coupling

Choose the delivery path that matches the user's request and the tools actually available in this environment:

1. **Direct dispatch**: if the user asked to launch the side task in a specific tool or session mechanism available here (such as a terminal command, agent launcher, or worker tool), send the self-contained brief there directly and report where it started.
2. **Ready-to-paste prompt** (default when no launcher is requested or available): output the brief as a single clean prompt block the user can paste into any terminal, editor, or agent session.

---

## 3. Keep the Main Track

Do not clear, compact, or switch branches in the current session. Immediately resume or stand ready for the main task once the side quest is dispatched.

---

## Success Validation

- [ ] The brief is self-contained (objective, verified context, scope boundary, definition of done) and omits unrelated conversation history.
- [ ] Unverified assumptions are marked with ❓ and every cited handle carries its meaning.
- [ ] No local handoff file was written and no unavailable external tool was assumed.
- [ ] Zero secrets, tokens, or PII appear in the brief.
- [ ] The current session remained untouched and on its original task.
