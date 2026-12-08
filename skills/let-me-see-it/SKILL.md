---
name: let-me-see-it
description: >-
  Takes the user to the primary source of one claim so they see it with their
  own eyes: the running software, the code at its version, the log line, the
  data row, the message. Creates the access when the user has none, cuts the
  path to the fewest steps (a link or a command the user runs), walks that
  path first so it works, and adds a secondary capture (screenshot, output
  excerpt) beside it. Proving a whole delivery is provide-evidence's job.
  Triggered when the user asks to see something for themselves, asks to be
  shown that a claim is true, or asks where or how to check it ("show me",
  "I want to see it working", "prove it", "where is that in the logs").
argument-hint: "[what to see; nothing = the last claim made]"
---

# Let Me See It

The user trusts what they see at the source, not what an agent says about it. The job is the shortest path from the user to that source, proven to work before the user takes it. A screenshot or an excerpt is a second view of the same thing, never a replacement for it.

## 1. Pin Down What to See

- **The claim**, split into what the user can see and what is inferred from it. "The job failed because of a payments timeout" is two things: the timeout and the failure are seen in the log; the cause is an inference, named as one. A claim about a change ("the row was updated") needs the before and the after, or the history that records the change, not only the current state.
- **The primary source**: where the thing lives, not a copy of it.

  | The claim is about | Primary source |
  | :--- | :--- |
  | Software working | The running app, at the screen and state that shows it |
  | What code does | The code running: the app, a test, or a call that shows the behavior; the line of code is secondary |
  | What code says | The file at the exact commit, at the line |
  | A log or an event | The log viewer, filtered to the entries |
  | Data | The record in the tool the user already queries |
  | A build, test, or deploy | The run's page in CI or the hosting console |
  | A message, ticket, or document | The item itself, at the exact message or section |

- **The version**: the commit, deploy, or time the claim is about, and how the user can tell they are looking at it (a version marker on the page, the commit in the URL, a timestamp). When the source shows no version, name the closest sign the user can check.

## 2. Make the Path Short

Do every step you can, so only what needs the user's own hands, eyes, or credentials is left:

- **A link that lands on the thing**: a permalink to the line at the commit, a log query with filters and time range in the URL, the app's deep link to the screen, the CI job instead of the run list. For a local source, the editor command or local path that opens the file at the line. When the harness runs on the user's machine, open it for them (`open <url>` on macOS).
- **A command instead of a procedure**: one line the user pastes, or runs in this session with `! <command>`, that prints exactly the proof.
- **The state prepared**: the right version deployed, the test data in place, the environment awake right before the hand-over, and the reload that defeats a stale cache named.
- **Markdown over plain text**: when choosing or creating a text file to show the user, use Markdown (`.md`) rather than `.txt`; leave existing `.txt` sources as they are.

When the user has no access, create it: start the app locally, deploy a preview or test environment, create a test account or fixture data, open a port-forward. The working rules bind: reading production is allowed once you name the systems it touches; ask before pushing, deploying, writing to production or shared resources (saving a query in a shared tool counts; an unsaved query link does not), or spending money. A credential reaches the user from where it is kept (a vault, an admin page), never in the message or a file. Name what you created, and remove the tunnels and processes once the user says they have seen it, or when they move on.

## 3. Walk It First

Before handing it over, take the path yourself at the stated version: open the link, run the command, reach the screen. When a step fails, fix the path, not the instructions. A step you cannot take (a tool you cannot reach, a login that must be the user's) is walked by the closest path you have, such as the same query through your own tool, and the hand-over says which steps were not walked and why.

## 4. Add the Secondary Capture

Capture the same thing from the walk: a screenshot through [`browser-test`](../browser-test/SKILL.md), the output lines of the command, the log entries. Label it secondary, with its source and version, show it inline when the harness can, and mask personal data and secrets. Skip it when it would repeat the primary verbatim. When the primary source stays out of the user's reach, say why: the capture is then the only view.

## 5. Hand It Over

One screen, in the user's language, fixed words included. An example layout:

```text
<what you will see, in one sentence; the inference named apart, when there is one>

1. 💪 <a link to click or a command to run, with what it does>
2. 💪 <a step only the user can do, in the order they take it>

What you should see:
- 👀 <an observable result, at a place on the screen, in the output, or in the record>
- 👀 <how to tell it is the right version>

⚠️ <a trap that would show something else: stale cache, cold start, replica lag, time zone>
⚠️ Not walked: <step, and why>
Created for this: <what, where, and when it is removed>
Secondary: <the capture, with its source and version>
```

One step is the target, but never by hiding a step the user needs. Every 👀 item is something the user can check by looking.

---

## Success Validation

- [ ] The claim was split into what is seen and what is inferred, with its primary source and its version, and a change was shown as before and after.
- [ ] Every step an agent could take was taken; the steps left need the user's hands, eyes, or credentials.
- [ ] Access was created within the working rules, named, and removed after use; no credential appeared in a message or a file.
- [ ] The path was walked at the stated version, or the hand-over names each step not walked and why.
- [ ] A secondary capture of the walk came beside the path, labeled, masked, and not a verbatim repeat.
- [ ] The hand-over gave the fewest steps and observable 👀 expectations, in the user's language.
