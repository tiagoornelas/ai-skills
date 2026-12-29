---
name: process-review
description: >-
  Audits and redesigns an existing or proposed process, workflow, pipeline, or
  automation request using five strictly ordered steps: question every
  requirement, delete steps, simplify manually, accelerate cycle time, and
  automate last. Read-only until the user authorizes changes. Triggered when
  the user asks to improve a process ("improve process"), apply the algorithm
  to a process, review or streamline a workflow, speed up a pipeline, cut
  bureaucracy or handoffs, or asks to automate a workflow or recurring
  operational task with scripts or AI before the underlying process has been
  questioned.
argument-hint: "[process, workflow, pipeline, or automation proposal]"
---

# Process Review

A read-only teardown for any operational, engineering, or business process, whether existing or proposed. If the request is about whether to build a capability, use [`scope-review`](../scope-review/SKILL.md); codebase structure belongs to [`improve-architecture`](../improve-architecture/SKILL.md), and product feature gaps belong to [`improve-product`](../improve-product/SKILL.md).

---

## 1. Map the Current or Proposed Process

- **Existing process**: inspect available sources first (CI/CD configs, scripts, workflow docs, recent history, tickets). Screens and code show what the process allows, not what people do: when operational data or logs are accessible, query them for who really performs each step, how often, and how long it waits before naming a bottleneck.
- **Proposed process**: map the stated steps and any existing flow it replaces.
- **Record the baseline**: the end-to-end goal (who gets what outcome), each concrete step with its owner, handoffs, approvals, and tools, and the rough cycle time split between **active work time** and **wait time**.
- **Missing facts**: ask before Step 1 only when the flow itself cannot be reconstructed from the prompt and available sources. Otherwise run all five steps with explicit assumptions; never invent metrics.

---

## 2. Run the Five Steps in Strict Order

**Sequence lock:** Feed each step only the output of the previous one. If the user asks directly to speed up or automate a process, pull the teardown back to Step 1 and state why in one sentence.

### Step 1: Question Every Requirement

- List every explicit and implicit constraint on the process.
- Separate **hard constraints** (laws of physics, verified legal or contractual obligations with their exact source) from internal policies, defensive rules left over from past incidents, and habits.
- Tie every non-physical requirement to a **named owner** or a **verified legal or contractual source**, never a department ("Legal", "Security", "QA") or "best practice". Treat unowned or unsourced requirements as assumptions to challenge or drop.
- Challenge requirements from senior leaders or respected frameworks with the same rigor, and narrow surviving blanket rules to the smallest concrete invariant.

### Step 2: Delete Every Possible Step

- Test every step, approval, artifact, handoff, meeting, and tool against the end-to-end goal: state the concrete harm to the customer or outcome if it vanished tomorrow. Steps kept only for internal visibility, defensive sign-off, or habit go on the delete list.
- **Boldness calibration (~10% add-back):** If none of the proposed deletions carries a plausible chance of needing to come back later, the cut was too timid: challenge the remaining steps again.
- For every risky cut, name the observable failure signal that would trigger adding it back, so deletion is safe to test.

### Step 3: Simplify and Optimize What Survived

- **Manual-first rule:** Make the surviving flow clean enough to execute manually before introducing new software, orchestration, or tooling.
- Collapse handoffs to a single owner where possible, remove duplicate data entry and back-and-forth loops, and isolate rare exceptions instead of complicating the common path.
- Flag any surviving step whose total effort or cost vastly exceeds its core decision or transformation as a candidate for first-principles redesign.

### Step 4: Accelerate Cycle Time

- Attack **wait time** (queues, approvals, batch windows, async handoffs) before active work time.
- Run a **10x compression stress test**: ask what breaks first if the simplified flow had to finish in one-tenth of its current time. Name those exposed bottlenecks because they are the structural defects to fix.
- Shorten feedback loops by moving error detection to the earliest step and running independent work in parallel.

### Step 5: Automate Last

- **Cheap, reversible changes inside software the process already uses** (a smart default, an inline alert, a one-click shortcut) are ready now when they serve a step that survived Steps 1 and 2; they need no manual pilot.
- Apply a **readiness gate** to every heavier automation (a bot, an external integration, a pipeline, a new platform): a step qualifies now only if its requirement survived Step 1, it survived Step 2's deletion bar, it is already simple and proven in real manual operation (not newly redesigned on paper in Step 3), and its bottlenecks are clear from Step 4.
- Mark any step failing the gate **Do not automate yet**, naming the exact prerequisite it must pass first (including validating a newly simplified Step 3 flow manually before automating it).
- For qualified steps, recommend the lightest mechanism that fits (a built-in trigger or small script before a custom platform or AI agent) and propose piloting a thin slice or human-in-the-loop run before full rollout.

---

## 3. Present the Result

The five steps are an analysis lens, not the shape of the answer. Write for someone who runs the process and has never seen this skill: visual, in the user's session language and the vocabulary of their business, and at most 350 words, diagram included. Explain the changes that matter most and name the rest in one line, offering the detail. Keep the step numbers and this skill's own terms (readiness gate, add-back signal, boldness calibration, 10x compression) out of it.

1. **Bottom line**: what to change first and what that gains.
2. **Before and after**: the flow today and the proposed one, with the waits marked, drawn with [`visualize`](../visualize/SKILL.md) when handoffs across places change (or a compact step list for a single-place flow).
3. **What changes in practice**: the most valuable changes first, each with its reason and what the people involved do differently. Leave out a group with nothing in it.
   - **Cut**: rules and steps that leave and, for a risky cut, the sign that it should come back.
   - **Simplify**: what gets easier and which waits disappear.
   - **Automate**: what to do now with the lightest mechanism, and what waits and for what.
4. **To confirm**: at most three missing owners, unverified rules, inferred steps, or unmeasured timings, those most likely to change a recommendation.

---

## 4. Human Gate

Dropping policies, changing team handoffs, and building automations are Human Layer decisions under [`ai-assisted-software-development`](../ai-assisted-software-development/SKILL.md). Stop after presenting the result and ask which cuts or experiments the user wants to pursue. On request, continue with [`grill-me`](../grill-me/SKILL.md) to settle disputed rules, [`design-weight`](../design-weight/SKILL.md) and [`software-designing`](../software-designing/SKILL.md) for any surviving software automation, or [`report-work`](../report-work/SKILL.md) to record approved actions.

---

## Success Validation

- [ ] The current or proposed process was mapped end-to-end from available sources, real operational data included when accessible, before Step 1, with inferred steps and unmeasured timings marked as assumptions.
- [ ] Steps 1 through 5 ran in strict order; each step operated only on the previous step's output, and only cheap, reversible changes inside existing software skipped the manual proof.
- [ ] Every non-physical requirement was traced to a named owner or verified legal or contractual source, or flagged as unowned; no anonymous department rule was accepted at face value.
- [ ] Deletions were judged against end-user outcome, calibrated for boldness (~10% add-back bar), and paired with add-back signals for risky cuts; Step 4 attacked wait time before active work.
- [ ] The answer fits in 350 words, reads in the vocabulary of the business, shows the before and after, and carries none of this skill's step numbers or terms.
- [ ] No files, processes, automations, or tasks were modified before explicit user approval.
