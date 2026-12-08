---
name: action-list
description: >-
  Lists everything still to be done to reach a goal as one plain bullet list
  in execution order: one line per action, an emoji at the start saying who
  acts (an agent, the user, a named person), and a simple description in
  product terms, with dependencies said inside each line. Runs only when the
  user explicitly asks for such a list; it creates no tickets and executes
  nothing. Where a single delivery stands is delivery-panel's job, and turning
  work into tracker tasks is report-work's. Triggered when the user asks for a
  to-do list, a simple list of everything left to do for a goal, or a list of
  who does what.
argument-hint: "[goal; nothing = the goal of this conversation]"
---

# Action List

Each line is short enough to scan and complete enough to act on without asking. Other answers keep their usual format: this list is never a default.

## 1. Gather

1. **Goal**: the one the user named, or the one this conversation is working toward.
2. **Actions**: everything still to be done to reach it, from the conversation and from what the session can check (tickets, branches, PRs, the systems involved), across every owner: agents, the user, and other people. Leave out what is done; work already moving keeps its line with ⏳.
3. **Order**: execution order.

## 2. Write

The message holds, in this order: the goal in one line (only when the user did not name it), a one-line legend of the emojis used, the list, and one line naming what is left out on purpose and why (only when something is).

Who acts uses the emojis of [Emojis as Signals](../ai-assisted-software-development/references/human-facing-communication.md#4-emojis-as-signals) (🤖 ⚖️ 👀 💪 ⏳ ⏸️), plus 👤 for a named person outside the session who will act; ⏸️ stays for waiting on time or on a party with no named owner.

Each line:

- **Starts with the emoji of who acts, then a verb**, in one verb form throughout the list: "🤖 Point the mobile app at the new address."
- **Describes the action in product terms**: what changes and where it lives, never internal labels or function names. An identifier the user will type or search for (a domain, a ticket key) stays, as a lookup key.
- **Carries its own dependency**, when it has one, in a few words: "in the same deploy", "after the certificate is active", "last".
- **A 💪 line says in a few words why only the user can**, inside the line ("in your Netlify account, which only you can access"), and is used only for what the session's access was checked and cannot do.
- **When either of two owners can act**, both emojis go first and the line says what decides it: "🤖 or 👤 Create the load balancer (Ana), depending on who gets the permission." Otherwise, one owner per line: two actions by different owners are two lines.

No headings, tables, or phases inside the list; no time estimates. After the list, offer to turn it into tracker tasks with [`report-work`](../report-work/SKILL.md) when the user tracks the work there.

A fictitious list:

```text
🤖 = me, 💪 = you by hand, 👤 = Ana.

- 🤖 Add the new domain to the "Payments" ticket.
- 👤 Create the DNS record for pay.example.com, without proxy.
- 💪 Add pay.example.com to the allowed origins of the Google login, in your Google Cloud account, which only you can access.
- 🤖 Accept pay.example.com in the backend, in the same deploy that reads the real client IP.
- 🤖 Watch the logs for a week, then turn off the old address, last.

Left out on purpose: the staging domain, which can follow the same pattern later.
```

---

## Success Validation

- [ ] The list ran because the user explicitly asked for it.
- [ ] It covers every pending action toward the goal, across all owners, in execution order, and nothing already done.
- [ ] Every line starts with who acts, then a verb in one form, in product terms, with its dependency inside the line, and one owner unless it names the alternative.
- [ ] The legend lists only the emojis used, every 👤 is named, and every 💪 says why only the user can.
- [ ] A closing line names what is left out on purpose, when anything is.
- [ ] Nothing was created, sent, or executed; tracker tasks were only offered.
