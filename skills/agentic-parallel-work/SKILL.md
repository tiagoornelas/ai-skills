---
name: agentic-parallel-work
description: >-
  Defines how every code delivery runs, sequential or in parallel: the
  delivery as the unit of work (one session, one writer, one branch name
  across one worktree per repository), the seven stages every delivery moves
  through and where the writer stops, branch naming and base selection, when
  to open another session or tab versus a subagent versus staying sequential,
  how a delivery stacks on one not merged yet, how many deliveries to build
  at once, how many independent review rounds to run, and why no agent talks
  to another, with the studies and market practice behind each rule. Must be
  loaded before starting any code delivery, even a single sequential change
  (creating its branch or worktree), and before splitting work, opening
  another session, tab, or subagent, running anything in parallel, or
  deciding who writes on an existing delivery's branch.
---

# Agentic Parallel Work

Agents parallelize **deliveries**, never pieces of one delivery. Every agent that coordinates with another through messages adds tokens, loses decisions the other never sees, and hides the work from the user; the studies and the measured cases behind this rule are in [studies-and-practices.md](references/studies-and-practices.md).

## 1. The Delivery Is the Unit

- **A delivery** is one function the user can verify, cut as a vertical slice: it crosses every layer and repository it needs (frontend, backend, a third service). Never split a delivery by layer or by repository.
- **One delivery = one session (tab) = one writer.** The writer owns investigation, implementation, self-review, and the conversation with the user, even across repositories.
- **One worktree per repository, all with the same branch name.** Names, base branches, and worktree commands follow [branch-and-worktrees.md](references/branch-and-worktrees.md).
- **Too big for one session** means the delivery is too big, not that it needs more tabs: cut smaller vertical slices and run them one after another.
- **Stateless**: no registry or status file beside the work. Each fact lives in what it describes and the task state is derived on demand, per [where a task's facts live](../ai-assisted-software-development/SKILL.md#6-where-a-tasks-facts-live).

## 2. The Stages

Every delivery moves through the same seven stages, whoever acts in them, so the human always knows where a delivery stands:

| Stage | What happens | Who | Leaves when |
| :--- | :--- | :--- | :--- |
| **1. Understand** | The objective and acceptance criteria, in the issue or the conversation. | 🤖 | Both are written. |
| **2. Design** | [`software-designing`](../software-designing/SKILL.md) before any code, its adversarial review included when the design holds a Human Layer decision; each decision recorded for ratification at stage 5. | 🤖 | The design passed its review. |
| **3. Build** | Code and tests, with [`agent-self-review`](../agent-self-review/SKILL.md) until a clean branch-mode verdict. | 🤖 | The branch is self-review clean. |
| **4. PR and proof** | Push, open the draft PRs with [`pull-request`](../pull-request/SKILL.md), and verify the head with [`provide-evidence`](../provide-evidence/SKILL.md). | 🤖 | All six proofs are ✅ for the head, then the [delivery report](../ai-assisted-software-development/references/human-facing-communication.md#3-the-delivery-report) is sent. |
| **5. Ratify** | The human ratifies or changes the decisions. A change returns the delivery to stage 3, and it comes back as a new delivery report. | ⚖️ | Every decision is ratified. |
| **6. Merge** | Mark the draft PRs ready and merge them in order, on the human's authorization. | ⚖️ | The PRs are merged. |
| **7. Close** | When proof (f) left a check only the merged version can run, run it there (its logs or a real use) and report whether the problem stopped; update the issue and create each ratified follow-up task with [`report-work`](../report-work/SKILL.md); announce it, when the project has a skill for that; clean up worktrees and branches with [`git-cleanup`](../git-cleanup/SKILL.md); end the session, through [`herdr`](../herdr/SKILL.md) in the Herdr App. | 🤖 | Done. |

- **At the start of a delivery**, copy the seven stages into the harness's task list, or into the first message when it has none. A stage skipped stays listed as `skip: <reason>`; Design is skipped only when the delivery holds no decision to ratify, its reason being the one-line [weight ruler](../ai-assisted-software-development/references/change-card.md#the-weight-ruler): `skip: Design weight ●───○───○───○ local · nothing to ratify`.
- **The writer ends its turn only** at stage 5 with the delivery report, before an action where the agent [always stops](../ai-assisted-software-development/SKILL.md#where-the-agent-always-stops), or blocked: two review rounds still leave a ❌, or it waits on something only the human can do (💪) or nobody can do now (⏸️), saying what; or while a background subagent of the delivery runs, which resumes the writer when it ends.
- **Every message where the writer stops carries** one [PR line](../ai-assisted-software-development/references/change-card.md#4-pr-line) per open PR **and ends with the stage line** (in the human's language):

  ```text
  • web-app#212 — download PDF button · 4 files (+95 -12) (draft)
    ✅ commits ─ ✅ PR ─ ✅ CI ─ ✅ agent ─ ⏳ evidence
  Stage 4/7 · PR and proof · next: 🤖 independent reviewer
  ```
- The delivery report's "ratify and merge" authorizes stages 6 and 7 together.

## 3. Who Talks to Whom

```text
user ── writer A ── worktrees ── PR(s)        writer B ── worktrees ── PR(s)
           ├─ subagent: reads, answers once, ends
           └─ independent reviewer: report, max 2 rounds
        no arrow between A and B
```

- **The writer talks only to the user.** No agent messages another agent as a work flow, and no agent relays one agent's messages to another. The one exception is a request the user asks to pass to another session: it goes in the user's words, the sender waits for no reply, and the receiver answers the user.
- **A subagent answers once and ends**: read-only research, exploration, a hypothesis to check, an isolated review. It never edits the writer's files and never coordinates with other subagents. Brief it per [subagent-delegation.md](../ai-assisted-software-development/references/subagent-delegation.md).
- **What crosses deliveries is a contract**: the delivery that owns it decides it and presents it for ratification, the dependent delivery stacks on it, and it never travels as a message between agents.

## 4. Choosing How to Run Something

| The work | How to run it |
| :--- | :--- |
| Steps that depend on each other, or parts sharing a contract or decisions | Sequentially, in the same session |
| Reading, searching, exploring, or a second opinion that would bloat the writer's context | A subagent |
| Another delivery that can merge without waiting for one in flight | Another session or tab, with its own worktrees |
| Another delivery that builds on one not merged yet | Another session or tab, stacked on that delivery's branch per [branch-and-worktrees.md](references/branch-and-worktrees.md#2-base-branch) |
| A heavy local job: a full test suite, type check, build, dependency install, browser or end-to-end run, or a commit whose hook runs one | Alone on the machine, at the smallest scope that settles the fact, per [Limits](#5-limits) |
| Several independent opinions on one question | [`brainstorm`](../brainstorm/SKILL.md): independent runs, each writing its own answer; the caller compares them; no debate between them |

A large, isolated part of a delivery (a whole frontend built against a mock) may become a second delivery stacked on the first; the contract between them is a decision to ratify in the first, and a change to it restacks the second.

## 5. Limits

- **In flight**: 2 to 4 deliveries being built at once; start with 2. A delivery waiting for the user's ratification is no longer in flight, and nothing limits how many wait: each arrives complete, proven, and with its decisions ordered by cost to reverse, so the user reviews them in any batch.
- **The user's machine is shared**: the user keeps working on it while every session and subagent shares its cores and memory, so each local run costs in proportion to what it must settle:
  - **The smallest run that settles it**: the tests, specs, and checks the change touches; for types, the checker's incremental mode or the editor's diagnostics. A full suite CI runs on the commit is proven by that run once it finishes: wait for it, never repeat it locally; run a suite by hand only for a commit no CI covers. A result already obtained on the same commit is reused; only a run that fails intermittently is repeated, on its smallest scope (one test or file), a number of times fixed before starting.
  - **One build per commit**: build once and point every run on that commit at that build, through the project's scripts that run against an existing build when it has them.
  - **One heavy job at a time**: a full suite, type check, build, dependency install, browser or end-to-end run, or a commit whose hook runs one. A test runner left to its defaults takes a worker per core. Run heavy jobs one after another, across repositories and subagents, never one in the background while another starts; a command the harness moved to the background counts until it exits. The server a run drives is part of that run, and an idle server or watcher is not a heavy job.
  - **Conditions are reproduced in the code, never on the machine**: slowness, contention, timeouts, faults, volume, and ordering are reproduced at a seam, per [debugging.md](../coding/references/debugging.md#1-find-the-root-cause). Never generate CPU or memory load, fill the disk, flood a service, or alter the network or clock of the user's machine; when only the real condition shows the fault, ask the user where to run it.
  - **Nothing left running**: stop the servers, browsers, containers, watchers, and background jobs you started once whoever needs them is done: you, or the user when you started it for them to see.
- **Two deliveries never touch the same contract or file at once**: the second stacks on the first, or both become one sequential delivery.
- **Independent review**: at most 2 rounds per delivery. Only 🔴 findings and 🟡 findings that change behavior block; other 🟡 and every 🟢 go to a follow-up list for the user, recorded in the issue when there is one, never into a new round. After round 2, open blocking findings go to the user as pending, never as approval.

## References

| Reference | Load when… |
| :--- | :--- |
| [branch-and-worktrees.md](references/branch-and-worktrees.md) | Creating a branch or worktree, choosing a base, or linking PRs of one delivery across repositories. |
| [studies-and-practices.md](references/studies-and-practices.md) | Justifying a split, judging whether a flow is harmful, or explaining these rules to the user. |

---

## Success Validation

- [ ] The work in flight is a vertical-slice delivery with one writer; nothing was split by layer or repository.
- [ ] The seven stages were listed when the delivery started, the writer stopped only where Section 2 allows, and every stop carried its PR lines and ended with the stage line.
- [ ] Every worktree of the delivery uses the same branch name, named and based per [branch-and-worktrees.md](references/branch-and-worktrees.md), and the calling checkout was never switched.
- [ ] No agent messaged another except to pass on a request the user asked to pass, none relayed between agents, every subagent answered once and ended, and no registry or status file was kept beside the work.
- [ ] No more than 4 deliveries were being built at once, and a delivery that builds on an unmerged one was stacked on its branch.
- [ ] Independent review stopped at 2 rounds, blocked only on 🔴 and behavior-changing 🟡, and the rest went to the follow-up list.
