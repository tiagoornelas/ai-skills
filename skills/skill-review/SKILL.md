---
name: skill-review
description: >-
  Reviews how a specific skill performed across one or more sessions—where it
  helped, where it was skipped, misunderstood, or caused friction—and proposes
  minimal edits through prompt-engineering. Runs only when the user invokes
  /skill-review, never editing files without explicit approval.
disable-model-invocation: true
argument-hint: "[skill name] [session(s) or scope]"
---

# Skill Review

Evaluates a skill against real execution in one or more sessions and turns recurring friction into surgical edits. Skip one-off flukes that do not justify changing a global instruction.

---

## 1. Locate Skill and Evidence

1. **Read the target skill in full**: open its `SKILL.md` and any references used during the session(s). When the skill is symlinked, resolve its source repository (`readlink -f`) so edits target the real source.
2. **Collect session evidence**:
   - Use the current conversation when reviewing how the skill behaved here.
   - When the user points to one or more other sessions (by path, link, or transcript), read only those sessions. Never browse unrelated sessions that may hold private work from other projects.

---

## 2. Audit Performance

Compare what the skill asked for against what actually happened across four lenses:

1. **Triggering**: did the skill load when expected? Did its `description` cause missed triggers or false positives?
2. **Compliance and friction**: which instructions were ignored, misread, or forced awkward detours?
3. **Signal vs. noise**: which sections visibly improved output, and which burned tokens without changing behavior?
4. **Prose vs. mechanism**: should any recurring mistake become an automated check (lint, test, hook) instead of another prompt sentence?

---

## 3. Present Findings

Report findings concisely in the user's language, grouped into three blocks:

- **Proposed skill edits**: exact file, what to remove/rewrite/add, and the concrete session evidence behind it. Prefer deleting or tightening over adding prose.
- **Mechanical checks**: recurring failures better enforced by tooling or tests than by prompt wording.
- **No change**: observations that were one-offs or already handled well.

Wait for the user to approve which items to apply.

---

## 4. Apply Approved Edits

Apply only the approved edits in the repository that owns the skill, following [`prompt-engineering`](../prompt-engineering/SKILL.md).

---

## Success Validation

- [ ] Only the target skill and the session(s) the user scoped were read.
- [ ] Every proposed edit cites concrete behavior observed in the session(s), not hypotheticals.
- [ ] Removal and rewriting were favored over adding new rules; tooling-enforceable issues were separated from prose edits.
- [ ] Nothing was modified before the user approved the specific items.
- [ ] Approved edits followed [`prompt-engineering`](../prompt-engineering/SKILL.md) in the skill's source repository.
