---
name: action-list
description: >-
  Lists everything still to be done to reach a goal as one numbered list in
  execution order, under a ruler that shows how far the agent goes alone
  before it depends on someone: one line per action, an emoji saying who acts
  (an agent, the user, a named person), and a simple description in product
  terms, with dependencies said inside each line. Runs only when the user
  explicitly asks for such a list; it creates no tickets and executes nothing.
  Where a single delivery stands is delivery-panel's job, and turning work
  into tracker tasks is report-work's. Triggered when the user asks for a
  to-do list, a simple list of everything left to do for a goal, a list of who
  does what, or a list showing how far the agent can go alone.
argument-hint: "[goal; nothing = the goal of this conversation]"
---

# Action List

Each line is short enough to scan and complete enough to act on without asking. Other answers keep their usual format: this list is never a default.

## 1. Gather

1. **Goal**: the one the user named, or the one this conversation is working toward.
2. **Actions**: everything still to be done to reach it, from the conversation and from what the session can check (tickets, branches, PRs, the systems involved), across every owner: agents, the user, and other people. Leave out what is done; work already moving keeps its line with ⏳.
3. **Order**: execution order. Where dependencies leave the order free, the actions agents can do without anyone else come first.
4. **The stop**: the last action before the first one that needs anyone or anything besides agents: any line not marked 🤖 alone, or a 🤖 line that waits for an authorization, a person, or an event. A ⏳ line counts as the agent's when an agent is moving it.

## 2. Write

Every word of the message, the ruler's labels, the legend, and the divider included, is in the user's session language. It holds, in this order:

1. **The goal** in one line, with the total of actions and the number of the stop.
2. **The ruler**, in a text block: a bar 48 characters wide, filled with `█` up to the stop in proportion to the number of actions and `░` after it. The scale above it numbers the first action, the stop, and the last; when the stop is the first action, its number goes at the stop and the left edge has none, and a one-action list shows a single number. Below it, a bracket under each stretch says who acts there, and `▲` at the stop says what is handed over or awaited. A label wider than its stretch goes on a line below, never stretching the bar. No emojis here: they break the alignment.
3. **A one-line legend** of the emojis used.
4. **The list**, in a text block: `█` opens each line up to the stop and `░` each line after it, then the number, right-aligned. Right after the stop, a `▓` divider says whom the agent depends on from there: the user, or the person or event of the next action.
5. **⚠️ What can start early**, one line, only when something can: the actions after the stop that the user or someone else can start before the agent gets there, each with the action it must follow, if any.
6. **What is left out** on purpose and why, one line, only when something is.

The ruler appears whatever the size of the list. When the agent can do nothing alone, the stop is 0: the bar is all `░`, `▲` sits at its left edge, and the divider opens the list. When it can do everything, the bar is all `█` and there is no `▲` or divider. In both, the scale numbers only the first and last actions, and the goal line says it in words.

Who acts uses the emojis of [Emojis as Signals](../ai-assisted-software-development/references/human-facing-communication.md#4-emojis-as-signals) (🤖 ⚖️ 👀 💪 ⏳ ⏸️), plus 👤 for a named person outside the session who will act; ⏸️ stays for waiting on time or on a party with no named owner.

Each line:

- **Has the emoji of who acts after its number, then a verb**, in one verb form throughout the list: "🤖 Point the mobile app at the new address."
- **Describes the action in product terms**: what changes and where it lives, never internal labels or function names. An identifier the user will type or search for (a domain, a ticket key) stays, as a lookup key.
- **Carries its own dependency**, when it has one, in a few words: "in the same deploy", "after the certificate is active", "last".
- **A 💪 line says in a few words why only the user can**, inside the line ("in your Netlify account, which only you can access"), and is used only for what the session's access was checked and cannot do.
- **When either of two owners can act**, both emojis go first and the line says what decides it: "🤖 or 👤 Create the load balancer (Ana), depending on who gets the permission." Otherwise, one owner per line: two actions by different owners are two lines.

The divider is the only break inside the list: no headings, tables, or phases; no time estimates. Text blocks render no Markdown, so a link goes below the list, keyed by the action's number. At the end, offer to turn it into tracker tasks with [`report-work`](../report-work/SKILL.md) when the user tracks the work there.

A fictitious message:

````markdown
**Goal:** take payments at pay.example.com. There are 8 actions, and **I go alone up to 3**.

```text
 1                 3                             8
 ├─────────────────┼─────────────────────────────┤
 ██████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
 └── I go alone ──┘▲└─ in turns: you, Ana, me ──┘
                   │
                   PR ready for you to review
```

🤖 = me, 👀 = you look, ⚖️ = you authorize, 💪 = only you can do it, 👤 = Ana

```text
█ 1 🤖 Add the new domain to the "Payments" ticket
█ 2 🤖 Accept pay.example.com in the backend, together with the fix that reads the real client IP
█ 3 🤖 Open the PR with both changes, tested
▓▓▓▓▓▓▓▓▓▓▓ FROM HERE ON, I DEPEND ON YOU ▓▓▓▓▓▓▓▓▓▓▓
░ 4 👀 Review the PR
░ 5 👤 Create the DNS record for pay.example.com, without proxy (Ana)
░ 6 💪 Allow pay.example.com in the Google login, in your Google Cloud account, which only you can access
░ 7 ⚖️ Authorize the backend deploy, after 4 and 5
░ 8 🤖 Deploy, watch the logs for a week, then turn off the old address, last
```

⚠️ 5 and 6 can start now, without waiting for me.

Left out on purpose: the staging domain, which can follow the same pattern later.
````

---

## Success Validation

- [ ] The list ran because the user explicitly asked for it.
- [ ] It covers every pending action toward the goal, across all owners, in execution order, and nothing already done.
- [ ] Every line has its number, who acts, then a verb in one form, in product terms, with its dependency inside the line, and one owner unless it names the alternative.
- [ ] The ruler, the goal line, the `█`/`░` markers, and the divider all place the stop at the same action, and no 🤖 after it could be done without anyone else.
- [ ] The legend lists only the emojis used, every 👤 is named, and every 💪 says why only the user can.
- [ ] Closing lines name what can start early and what is left out on purpose, when anything is; nothing was created, sent, or executed; tracker tasks were only offered.
