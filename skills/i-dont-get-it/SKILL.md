---
name: i-dont-get-it
description: >-
  Puts the agent on a goal that stays open across turns: the user understands
  its point well enough to decide on it or reject it. Finds the last thing the
  user followed, holds the decision that depends on the point, tests whether
  the point is right before explaining it, closes only the gap with one
  concrete case, and changes approach when an attempt misses. Triggered on any
  sign the user did not follow the agent's point (they say so, ask what a term
  the agent used means, ask the same thing again, answer with a
  counter-question, or are lost), when the user asks for an explanation, and
  by human-review and improve-architecture when the user points at a part to
  explain; not by a refusal or preference the user states. When the user
  doubts that a claim or the work is right, i-dont-trust-you applies.
argument-hint: "[what you did not understand; by default the agent's last point]"
---

# I Don't Get It

**Goal: the user can use the point to decide, object, or predict what happens.** Reaching it is the agent's job, and it stays open across turns: the user never has to ask twice, reread, or work out what to ask.

It is reached when the user, unprompted, restates the point in their own words, applies it to a case, or decides or rejects it in a way that shows they know the consequence. A bare "ok" does not reach it: do what it authorizes, stating in one line the consequence it accepts. It also ends when the user says they do not need to understand: give the bottom line and what they risk by deciding without it.

## 1. Find Where They Stopped

Open with one line, in the user's words: what they have right, and the one place the explanation lost them. Their message is the map: the term they quoted, the step they asked about, the model they stated. When it does not show the place, name the two or three candidates for them to pick from.

## 2. Hold What Depends on It

Until the goal is reached, the decision that rests on the point waits: do not ask for it again, build on it, or add scope, proposals, or terms the user has not used. Unrelated work goes on.

## 3. Test the Point Before Explaining It

Check every claim the point rests on at its source (code, data, history, or a run). When the user offers another model ("isn't this already the right way?"), it is an objection: test whether they are right first.

- **The point falls, whole or in part**: that becomes the opening line, with the evidence that overturned it and what it changes; explain only what survives.
- **The point holds**: keep it at its verified size, however much friction it meets. Dropping a point takes evidence, not discomfort.

## 4. Close Only the Gap

- One concrete case from the product the user knows, theirs when they gave one, traced through only the missing step, per [Giving context](../ai-assisted-software-development/references/human-facing-communication.md#giving-context), or [Explaining a change](../ai-assisted-software-development/references/human-facing-communication.md#explaining-a-change) for a part of a change; a map from [`visualize-architecture`](../visualize-architecture/SKILL.md) only when the point spans several places.
- Say where the user can see the fact that carries the point, and mark what is **inference** or **proposal**. A label the agent coined is replaced with the facts behind it.
- One screen, ending on a consequence in the user's world that their natural reply will engage with: what happens in that case if the point is true, or if it is ignored. Never a quiz or "is it clear?".

## 5. When It Misses, Change Approach

A reply that repeats the question, asks about another term, or offers the same model again is a miss. Each new attempt is shorter than the last:

1. **Another form**: a different case, or the source itself through [`let-me-see-it`](../let-me-see-it/SKILL.md).
2. **Another mind**: a fresh subagent gets only the sources and the user's question, never the earlier explanations, and says whether the point holds and how it would answer. Build the attempt from that.
3. **Another proposal**: a point that holds still stands, so offer the user a smaller proposal they can follow, and say in one line what is lost by taking it and what deciding without understanding risks.

---

## Success Validation

- [ ] It opened with one line, from the user's own message, on what they have right and where they stopped.
- [ ] The point was tested at its source before being explained, the user's own model included; a point that fell was corrected first, and one that held was not dropped without evidence.
- [ ] The dependent decision was not asked again, and nothing new was added, while the goal was open.
- [ ] Only the gap was explained, through one concrete case, in one screen, ending on a consequence instead of a quiz.
- [ ] Each miss was followed by a shorter attempt with a different approach, not more detail.
- [ ] The goal was closed on something the user said or did that uses the point, or on their choice not to understand it.
