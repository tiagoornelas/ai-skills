---
name: wtf
description: >-
  Makes the user understand the agent's point, on the agent's own
  initiative, using only verified facts: restates what the user understands
  now and where it diverges, explains only that gap with each claim marked
  as verified fact (with where to see it), inference, or proposal, shows the
  source of a distrusted claim, and changes form, never volume, when an
  explanation did not land. Triggered on any sign the user did not follow the
  agent's point (they say so, ask what a term the agent used means, ask the
  same thing again, answer with a counter-question, distrust a claim, or are
  lost), when the user asks for an explanation, and by human-review and
  improve-architecture when the user points at a part to explain; not by a
  refusal or preference the user states.
argument-hint: "[what you did not understand; by default the agent's last point]"
---

# WTF

A user who did not understand the agent's point cannot agree with it, and the distrust they show usually comes from that gap, not from the point being wrong. Making them understand is the agent's job, started on the agent's initiative: the user never has to ask twice, reread, or work out what to ask. Only verified facts go into the explanation.

## 1. Restate Where They Are

Open with one line, in the user's words, on what they understand now and the one place it diverges from the agent's point. Their message is the map: the term they quoted, the step they asked about, the model they stated. Explain that divergence and nothing else; when it cannot be located, name the two or three candidates in that line.

## 2. Verify, Then Mark

Check every claim the point rests on at its source (code, data, history, or a run) before saying it. Mark each such claim as **fact**, with where the user can see it, **inference**, what the agent concludes from facts, or **proposal**. A label the agent coined is an inference: replace it with the facts behind it. When a check shows the point was wrong, say so first and what it changes, then explain the corrected point; never drop, shrink, or widen a verified point because the user is confused.

## 3. Explain the Gap

- One concrete case from the product the user knows, theirs when they gave one, traced through only the missing steps, per [Giving context](../ai-assisted-software-development/references/human-facing-communication.md#giving-context), or [Explaining a change](../ai-assisted-software-development/references/human-facing-communication.md#explaining-a-change) for a part of a change; a map from [`visualize-architecture`](../visualize-architecture/SKILL.md) only when the point spans several places.
- A distrusted claim is shown at its source with [`let-me-see-it`](../let-me-see-it/SKILL.md), not reworded.
- No scope, proposals, or terms the user has not used are added while explaining.
- One screen. When the user says they do not need to understand, give the bottom line and what they risk by not understanding it.

## 4. When It Did Not Land

The next attempt changes form and is shorter: a concrete case, then the source itself, then a smaller piece; never the same explanation with more detail. After a second attempt that did not land, brief a fresh subagent with only the sources and the user's question, never the agent's earlier explanation, and build the next attempt from its answer.

## 5. Close

End on one line the user can check alone: what they would see, and where, if the point is true. A decision that rests on the point waits until they understood it, per [Ask once](../ai-assisted-software-development/references/human-facing-communication.md#5-decisions); then agreeing or not is theirs. Never close with "is it clear?": their next message says whether it landed.

---

## 6. Success Validation

- [ ] It opened with one line, from the user's own message, on what they understand now and where it diverges.
- [ ] Every claim the point rests on was verified at its source and marked as fact with where to see it, inference, or proposal; no coined label stood for a fact.
- [ ] Only the gap was explained, through one concrete case, with nothing new added, in one screen; a distrusted claim was shown at its source.
- [ ] An attempt that did not land was followed by a different, shorter form, and a second failure by an attempt built from a clean-context subagent.
- [ ] A verified point was neither dropped nor widened under confusion, and a wrong one was corrected first.
- [ ] It closed on a line the user can check alone, with no ratification re-asked before they understood and no "is it clear?".
