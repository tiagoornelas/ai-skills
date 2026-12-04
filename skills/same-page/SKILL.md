---
name: same-page
description: >-
  Puts the user and the agent on the same page: starting from what the user
  already knows, explains only the steps between that and the decision or
  question at hand (a concept, a part of the system or of a change, the
  code, or where a long investigation stands), on a map of the systems, and
  closes on the decision. Used when the user asks for an explanation or to
  be put on the same page; on the agent's own initiative when the user says
  they did not understand or are lost, or asks again about something
  already settled; and by human-review when the user points at a part of a change.
argument-hint: "[what to understand; by default the decision or question at hand]"
---

# Same Page

The user directs; the agent knows the details. This skill moves the user from what they already know to what the decision at hand needs, in the fewest turns, so they can follow the agent's reasoning and decide. Every sentence moves them one step closer to that, or it is cut.

---

## 1. Target

The argument; otherwise the decision pending in the conversation; otherwise the last topic discussed. Explain what the decision or question needs, not the whole module around it. When the user is lost in the whole session, the target is where the investigation stands (Section 4).

## 2. Starting Point

The reader is the [directing architect](../ai-assisted-software-development/references/human-facing-communication.md#1-the-human-directing-architect), in their session language: they know the products they direct, and the decisions and terms they used in this session, unless they are lost; everything else is rebuilt.

- **Say it, do not ask it.** Right after the destination, one line on what you assume they know and do not: "You know the member app; I assume you do not know the billing service or its invoice screen." Never ask what the conversation already answers.
- **Ask once, when it matters.** When the path rests on concepts whose familiarity the conversation does not show, list every one of them in a single question the user answers in one turn, marking which are clear: the harness's question form with multiple selection, or a numbered list. Never spread them over several turns.

## 3. Path

1. **Destination**: one sentence that answers the question, or names the decision and what the user must understand to take it.
2. **Map**: the places involved, anchored in the product the user directs, drawn with [`visualize-architecture`](../visualize-architecture/SKILL.md), as the system is today unless a plan is under discussion, without asking which. Later messages keep its box names, and redraw the part they rely on when the map is no longer on screen or the conversation was summarized.
3. **Steps**: only those between the starting point and the destination, outside in, one or two sentences each, every term situated before it is used, per [Giving context](../ai-assisted-software-development/references/human-facing-communication.md#giving-context). When the target is a part of a change, the steps follow [Explaining a change](../ai-assisted-software-development/references/human-facing-communication.md#explaining-a-change).
4. **Example**: one concrete case traced through the target, as a [`visualize`](../visualize/SKILL.md) swimlane when it is a flow.
5. **What would surprise**: up to three business rules, pitfalls, or reasons the code does not state. When the code does not say why, read its history (`git log -L`, `git blame`, and the pull requests and issues they lead to), cite it, and say what stays unknown. Omit when there are none.

The explanation fits one screen besides the drawings, with no glossary, closing summary, or reading list.

## 4. Trajectory

When the user has lost the thread of a long session, rebuild it after the destination and the assumption line and before the map, one line each:

- the question, as the user asked it, and the decisions they took along the way;
- what was believed, and what changed it, with what the change [overturned](../ai-assisted-software-development/references/human-facing-communication.md#giving-context);
- where it stands now, and the next step.

## 5. Close

Close on the pending decision: inside a delivery, as its [ratification line](../ai-assisted-software-development/references/human-facing-communication.md#presenting-decisions-taken) followed by the stage line; outside one, as a [decision card](../ai-assisted-software-development/references/human-facing-communication.md#every-decision-fully-explained). With none pending, one line names what could be explained further. Never close with "is it clear?".

What the user said they do not know holds per the [reader table](../ai-assisted-software-development/references/human-facing-communication.md#1-the-human-directing-architect). When the user states which products they direct or which domains they do not know, in terms that outlast the session, save it in the harness's persistent memory when it has one, never in a file of the project.

A fictional opening, in a gym app:

```text
You need to decide where the late-fee rule lives. You know the member app; I assume you do not know the billing service or the nightly invoice job.
Map: member app → billing API → invoice job → payment provider
The rule can live in two boxes: in the billing API, checked on every charge, or in the invoice job, applied once a night...
```

---

## 6. Success Validation

- [ ] The message opened with the destination and one line on what the user was assumed to know, and asked about familiarity at most once, every uncertain concept in one turn.
- [ ] Only the steps between the starting point and the destination were explained, outside in, every term situated before use, with one concrete example.
- [ ] The map came from `visualize-architecture`, and later messages kept its box names, redrawing what they relied on when it was off screen.
- [ ] A lost thread was rebuilt as the question and the user's decisions, what changed and what it overturned, and where it stands.
- [ ] Unknown reasons were stated as unknown, never invented, with at most three surprises.
- [ ] It closed on the decision in the form its context requires, never "is it clear?", and what the user said they did not know stayed in force.
