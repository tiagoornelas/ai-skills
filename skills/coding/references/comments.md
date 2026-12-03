# Comments

> **Central thesis**: code explains itself. A comment is a failure to express intent in code (Robert C. Martin, *Clean Code*): it is not compiled, not tested, and rots the moment the code changes. Write no comment unless it belongs to the short list in Section 2; reshape the code instead.

---

## When to consult

- When authoring or modifying code.
- When reviewing comments in a code diff.

---

## 1. Scope and Precedence

- **The diff only**: the policy applies to code the change writes or touches. Comments elsewhere stay as they are, and set no precedent: comments in the surrounding code never justify a new one. Generated files keep their comments.
- **A repository rule wins only when it requires or forbids**: a rule committed in the repository being edited (a rule file, a linter configuration) that requires comments or docstrings or forbids them overrides this policy; a skill, plugin, or language style guide is not a repository rule. When a repository rule requires a comment this policy would not write, write it and list the conflict at delivery as a decision for the user to ratify. A rule that only permits comments, or permits a language for them, does not win.
- **Language**: write a surviving comment in English unless a repository rule requires another language. Text a model reads at runtime follows the language of the product's prompts. Quoted user input stays in its original language.

## 2. The Only Comments That Survive

- **Legal and license headers.**
- **Behavior forced by something we cannot change**: an external dependency, vendor, platform, or protocol, with a link to the vendor's public issue or specification, never an internal ticket. A surprise in our own code is not on this list: reshape the code.
- **A constraint no test expresses**: a measured threshold, budget, regex, or query shape, in at most three lines on what breaks if it changes.
- **Contracts**: a symbol with a real consumer outside its package: another production package, another repository or service, or an HTTP client; a key, event name, or field another service reads or writes counts too. An import from a test or from the same package makes nothing a contract, and a private name never is one. Write at most one sentence on what it guarantees, its preconditions, side effects, or failure modes that its name and signature do not already say, and none when they say it all; never its implementation.
- **Docstrings read at runtime**: before writing or editing a docstring, check whether something reads it (an API schema generator, command-line help, a tool or schema registered with a model). That text is output, not a comment: keep it, in the language Section 1 sets. Text a model reads is a prompt, without the one-sentence limit: write it with [`prompt-engineering`](../../prompt-engineering/SKILL.md).
- **Tool directives** such as formatter or linter pragmas, under Section 4.

When unsure whether a comment fits the list, delete it.

## 3. Turn Every Other Comment into Code

| The comment explains | Make the code say it |
| :--- | :--- |
| What a block does | Extract a function named for it ([functions.md](functions.md)); extract an explanatory variable ([naming.md](naming.md)). |
| A business rule ("legacy plans get no discount") | A named predicate or function: `if client.is_on_legacy_plan()`. |
| An invariant or assumption | A type that cannot hold the bad state ([domain-models-and-types.md](domain-models-and-types.md)) or an assertion. |
| A warning ("do not remove", "must run before X") | A test that fails when the constraint breaks, or a type, assertion, or check that enforces it. |
| Who triggers a handler | Name the handler for its trigger and register it where the event is declared. |
| A step in a test or script | The assertion message or log string: `assert(ok, 'persisted across restart')`. |
| A decision's story, ticket or ADR IDs, deploy steps | The pull request or the decision record. |
| History, authorship, or dead code | Nothing: git holds it. Delete it. |

A workaround that needs a paragraph to justify it means the code is wrong: fix the root cause ([debugging.md](debugging.md)).

## 4. Suppressions

`eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# noqa`, `# type: ignore`, and similar suppressions are comments that silence a check. Keep one only when its rule is style-only or wrong for this exact line. When the rule catches real bugs or protects correctness or safety, remove the suppression and fix the code. A kept suppression names the exact rule code (`# noqa: E501`, `eslint-disable-next-line no-console`), never the whole check.

## 5. Keeping Surviving Comments Accurate

- Place a contract comment beside its declaration and a forced-behavior comment beside the line it explains.
- A behavior change updates every surviving comment that describes that behavior.

---

## Red Flags

- A comment explaining what our own code does or why it is shaped that way.
- A "do not change" or "important" comment with no test or check behind it.
- Commented-out code, banners, change logs, or docstrings that restate a function's name and parameters or describe a test.
- A suppression on a rule that protects correctness.

---

## How to Apply

- **When writing**: reshape the code until no comment is needed; keep only what Section 2 lists.
- **When reviewing your own or an agent's change**: every comment the diff adds outside Section 2 is a finding to fix by reshaping the code; a misleading or outdated comment is fixed at once.
- **When reviewing someone else's pull request**: report comments only when the repository's rules forbid or require them; otherwise this policy is a personal preference, not a finding. A misleading or outdated comment is a finding in any review: it misleads the next reader.

---

## Relationships

- Self-documenting names: [naming.md](naming.md).
- Extracting functions to state intent: [functions.md](functions.md).
- Obscurity and required reader context: [obvious-code.md](../../software-designing/references/obvious-code.md).
- The contract of an interface: [deep-modules.md](../../software-designing/references/deep-modules.md).
