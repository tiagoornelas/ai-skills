# User Settings

> **Central thesis**: a personal preference (which model reviews a text, which harness runs a step) belongs to the user, not to a skill. The skill names the setting and its default; the user's settings file only holds the values that differ.

---

## When to consult

- A skill step names a setting as `` `<skill>.<key>` (default `<value>`) ``.
- That setting sends the step to another harness.

---

## 1. Reading a Setting

- **File**: `~/.config/ai-skills/settings.toml`, the same for every harness and project. Read it when the step that names the setting runs.
- **Format**: one dotted key per line, `<skill>.<key> = "<value>"`; lines starting with `#` are comments. Table headers (`[unslop]`) are not used.
- **Default**: when the file or the key is missing, the step uses the default its skill names.
- **Unusable value**: a line you cannot read, a table header, or a value the skill does not accept leaves that setting on its default; tell the user in one line which line you skipped and why.

## 2. Running a Step in Another Harness

When a setting names another harness for a step:

1. **Do it yourself** when the environment variable `AI_SKILLS_DELEGATED` is set or the prompt said not to hand the task on (you are the delegated run), or when you already are the configured harness and model.
2. **Run** it as a [headless run](../../brainstorm/SKILL.md#headless-run) of the harness whose id the setting names, from a new folder in the system's temporary directory, with a 3-minute bound. The input goes in a file there; the prompt names the skill and step to follow and that file, and asks for the result alone. Add the model flag with the configured model unless it is `default`, which keeps the harness's own model.
3. **Check** the output: take only the result, leaving out any shell or harness messages, and restore any fact the run changed, keeping the rest of its edits.
4. **Fallback**: when the run failed, do the step yourself and tell the user in one line which failure it was, so they can fix its cause.
