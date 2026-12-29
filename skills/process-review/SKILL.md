---
name: process-review
description: >-
  Audits and redesigns an existing or proposed process, workflow, pipeline, or
  automation request using five strictly ordered steps: question every
  requirement, delete steps, simplify manually, accelerate cycle time, and
  automate last. Read-only until the user authorizes changes. Triggered when
  the user asks to apply the algorithm to a process, review or streamline a
  workflow, speed up a pipeline, cut bureaucracy or handoffs, or asks to
  automate a workflow or recurring operational task with scripts or AI before
  the underlying process has been questioned.
argument-hint: "[process, workflow, pipeline, or automation proposal]"
---

# Process Review

A read-only teardown for any operational, engineering, or business process, whether existing or proposed. If the request is about whether to build a capability, use [`scope-review`](../scope-review/SKILL.md); codebase structure belongs to [`improve-architecture`](../improve-architecture/SKILL.md), and product feature gaps belong to [`improve-product`](../improve-product/SKILL.md).

---

## 1. Map the Current or Proposed Process

- **Existing process**: inspect available sources first (CI/CD configs, scripts, workflow docs, recent history, tickets). **Proposed process**: map the stated steps and any existing flow it replaces.
- **Record the baseline**: the end-to-end goal (who gets what outcome), each concrete step with its owner, handoffs, approvals, and tools, and the rough cycle time split between **active work time** and **wait time**.
- **Missing facts**: ask before Step 1 only when the flow itself cannot be reconstructed from the prompt and available sources. Otherwise run all five steps with explicit assumptions and list missing owners, inferred steps, and unmeasured timings at the end; never invent metrics.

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

- **Manual-first rule:** Make the surviving flow clean enough to execute manually before introducing software, orchestration, or new tooling.
- Collapse handoffs to a single owner where possible, remove duplicate data entry and back-and-forth loops, and isolate rare exceptions instead of complicating the common path.
- Flag any surviving step whose total effort or cost vastly exceeds its core decision or transformation as a candidate for first-principles redesign.

### Step 4: Accelerate Cycle Time

- Attack **wait time** (queues, approvals, batch windows, async handoffs) before active work time.
- Run a **10x compression stress test**: ask what breaks first if the simplified flow had to finish in one-tenth of its current time. Name those exposed bottlenecks because they are the structural defects to fix.
- Shorten feedback loops by moving error detection to the earliest step and running independent work in parallel.

### Step 5: Automate Last

- Apply a **readiness gate**: a step qualifies for automation now only if its requirement survived Step 1, it survived Step 2's deletion bar, it is already simple and proven in real manual operation (not newly redesigned on paper in Step 3), and its bottlenecks are clear from Step 4.
- Mark any step failing the gate **Do not automate yet**, naming the exact prerequisite it must pass first (including validating a newly simplified Step 3 flow manually before automating it).
- For qualified steps, recommend the lightest mechanism that fits (a built-in trigger or small script before a custom platform or AI agent) and propose piloting a thin slice or human-in-the-loop run before full rollout.

---

## 3. Present the Teardown

Write a concise teardown in the user's session language:

1. **Bottom line**: the biggest waste removed, the main bottleneck exposed, and what (if anything) is ready to automate now versus blocked.
2. **Baseline and before/after flow**: end-to-end goal, active versus wait time, and a before/after flow drawn with [`visualize`](../visualize/SKILL.md) when handoffs across places change (or a compact step list for a single-place flow).
3. **Five-step ledger**:
   - **Requirements challenged**: constraint, owner or source, and verdict (*keep*, *narrow*, *drop*, or *verify owner*).
   - **Steps deleted**: what leaves, why, the add-back signal for each risky cut, and the boldness check.
   - **Simplified manual flow**: what changed among survivors and any high-overhead step flagged for redesign.
   - **Acceleration bottlenecks**: which waits disappear and what 10x speed exposes.
   - **Automation verdict**: ready now (lightest mechanism and pilot) versus blocked (exact prerequisite).
4. **Assumptions to confirm**: inferred steps, unmeasured timings, and any unverified constraints that block a proposed cut.

---

## 4. Human Gate

Dropping policies, changing team handoffs, and building automations are Human Layer decisions under [`ai-assisted-software-development`](../ai-assisted-software-development/SKILL.md). Stop after presenting the teardown and ask which cuts or experiments the user wants to pursue. On request, continue with [`grill-me`](../grill-me/SKILL.md) to settle disputed rules, [`design-weight`](../design-weight/SKILL.md) and [`software-designing`](../software-designing/SKILL.md) for any surviving software automation, or [`report-work`](../report-work/SKILL.md) to record approved actions.

---

## Success Validation

- [ ] The current or proposed process was mapped end-to-end from available sources before Step 1, with inferred steps and unmeasured timings marked as assumptions.
- [ ] Steps 1 through 5 ran in strict order; each step operated only on the previous step's output, and no unvalidated step was automated.
- [ ] Every non-physical requirement was traced to a named owner or verified legal or contractual source, or flagged as unowned; no anonymous department rule was accepted at face value.
- [ ] Deletions were judged against end-user outcome, calibrated for boldness (~10% add-back bar), and paired with add-back signals for risky cuts.
- [ ] Step 3 kept survivors manually runnable, Step 4 attacked wait time and named bottlenecks exposed by 10x compression, and Step 5 gated automation on real manual proof.
- [ ] No files, processes, automations, or tasks were modified before explicit user approval.
