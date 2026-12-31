---
name: simplify
description: >-
  Simplifies any process, task, feature, task list, or documentation — or
  challenges whether it should be done at all — through three human-in-the-loop
  passes in strict order: question every requirement, cut every possible part,
  and simplify what survives. Read-only. Triggered when the user asks to
  simplify, strip down, or cut excess from a solution, workflow, plan, or doc,
  or wants to question a task's premises before deciding whether to do it.
argument-hint: "[process, task, feature, task list, or doc]"
---

# Simplify

An interactive, read-only teardown for any process, task, feature, task list, or documentation. What goes in is the initial version; what comes out is a simplified definition ready to use — or a decision not to do it. Built for the human in the loop, not as an autonomous step inside another workflow.

Keep every pass short, visual, and objective: **at most two user replies** before delivering the final simplified version. Never drag the user into endless Q&A.

---

## Pass 1: Question the Goal and Every Requirement

Start by questioning **the thing itself** before its details: what is it trying to achieve, will doing it actually achieve that, and what happens if you do not do it at all?

Then separate hard constraints (verified legal, contractual, or technical limits) from assumptions, habits, and conventions — everything in the second group is open to challenge.

1. State the goal, whether this effort actually moves it, and what happens if you skip it completely.
2. Extract and display all explicit and implicit requirements and premises as a short numbered list.
3. Give a direct, opinionated view on whether the thing should exist at all and which requirements to challenge or drop (flag unowned rules, habit, ongoing maintenance or operational cost, and work whose only justification is that it is easy to do rather than moving the goal).
4. Ask the user whether the effort itself and which requirements **survive**.

**Early exit:** If the effort itself or its core premise does not survive, stop here — the outcome is **do not do it**.

---

## Pass 2: Cut Everything Possible

Work only from the requirements that survived Pass 1. This pass is binary (**keep or delete**) — do not polish or redesign anything yet.

1. List the concrete parts, steps, rules, handoffs, or sections visually.
2. Propose an aggressive cut list: when in doubt, cut. If nothing feels slightly uncomfortable to remove (risking adding ~10% back later), you did not cut enough.
3. Give a one-line reason per cut and, for risky cuts, the observable sign that it should come back.
4. Ask the user which items **survive**.

---

## Pass 3: Simplify What Survived (Final Delivery)

Work only from what survived Pass 2. Redesign, merge, or streamline the remaining pieces so they take the least effort, parts, and handoffs.

Deliver the final result directly — no extra confirmation round unless the user asks to adjust it:

1. **Surviving requirements**: short list of what held up.
2. **Simplified version**: the resulting process, task, feature, list, or documentation, ready for the user to take and use (add a compact before/after when it clarifies the gain).
3. **What was cut**: brief summary of what was dropped so nothing is lost.

---

## Success Validation

- [ ] The effort itself (goal, whether it achieves it, and what happens if skipped) and its requirements were challenged before touching the solution, including ongoing cost and ease-of-creation bias.
- [ ] Pass 1 stopped early with "do not do it" when the core premise did not survive.
- [ ] Pass 2 used a binary cut (delete, not polish) aggressively on what survived Pass 1, with the human deciding what survives.
- [ ] Pass 3 simplified only what survived Pass 2 and delivered the final ready-to-use definition directly.
- [ ] The flow stayed concise and finished in at most two user replies without modifying files or systems.
