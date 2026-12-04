---
name: brainstorm
description: >-
  Gathers independent opinions on one open question from several models or
  harnesses (Claude Code, Codex, Cursor, Antigravity, or subagents): the
  same brief goes to each, each writes its own answer without seeing the
  others, and the caller compares them into convergences, divergences, and a
  recommendation. Runs the harness CLIs headless, or in Herdr App tabs the
  user can watch. Triggered when the user asks for a brainstorm, several
  opinions, other models' views, or a comparison of how different models
  would approach a question.
argument-hint: "[question] [harnesses or models to ask]"
---

# Brainstorm

Several models answering the same question alone give a wider spread of ideas than one model, and their agreement is a signal. Models that read each other converge on each other instead of on the facts, so participants never see one another's answers and never debate: this is the "several independent opinions" case of [`agentic-parallel-work`](../agentic-parallel-work/SKILL.md#4-choosing-how-to-run-something).

## 1. When It Pays

An open question with several defensible answers: a design direction, an approach, a name, a research angle. A question the code, the docs, or a command can answer is investigated instead. Each participant costs one full model run: ask three by default, in one round.

## 2. Write One Brief

Create a new folder in the operating system's temporary directory, outside any repository, and write `brief.md` there, the same file for every participant; each participant's answer goes to its own `<folder>/<participant>/answer.md`:

- The question, and what a good answer lets the user decide.
- Every fact a participant needs, since it has none of this conversation: what each handle means, absolute paths of the files to read, constraints, and what is already ruled out. Check each fact against its source or mark it "not verified": every participant inherits a wrong premise.
- The work already in flight on the subject: open pull requests, branches, and issues.
- The problem, never the caller's own leaning: a brief that hints at an answer gets that answer back.
- The answer's shape: recommendation first, then reasons, risks, confidence, and what would change its mind.
- Read-only: participants change no file outside their own answer, and read only `brief.md` and the files it names, never opening other files in this folder.

## 3. Run Them in Parallel

Participants are the harnesses or models the user names; otherwise three of the installed ones. The caller may add its own answer only if it writes it before reading any other.

- **Herdr App active** (per [`herdr`](../herdr/SKILL.md#1-preconditions)): one collected run per participant in its own tab, per [`herdr`](../herdr/SKILL.md#3-open-a-tab-or-space-with-an-agent), each told to read the brief and write its answer to `<folder>/<participant>/answer.md`.
- **Otherwise, headless**: all at once in the background, from the folder the question is about, one [headless run](#headless-run) per participant with `<prompt>` "Read <folder>/brief.md and answer it." and `<out>` `<folder>/<participant>/answer.md`, each participant's folder created before its run, a 10-minute bound, and model and effort flags only when the user names them.
- **No harness CLI**, or the user prefers it: one subagent per participant, briefed with the same file, answering once.

Wait for every run to end before reading any answer. A run that fails or produces nothing is reported with its error; the others still count.

### Headless Run

Any skill that runs a task in another harness without interaction uses this table and these rules:

| Harness (id) | Command | Model flag | Effort flag |
| :--- | :--- | :--- | :--- |
| Claude Code (`claude`) | `claude -p "<prompt>" > <out>` | `--model` | `--effort` |
| Codex (`codex`) | `codex exec --skip-git-repo-check --ephemeral -s read-only -o <out> "<prompt>"` | `-m` | `-c model_reasoning_effort=<level>` |
| Cursor (`cursor`) | `cursor-agent -p --trust --output-format text "<prompt>" > <out>` | `--model` | in the model name: `'<model>[effort=<level>]'` |
| Antigravity (`agy`) | `agy -p "<prompt>" > <out>` | `--model` | in the model name: the `(<Level>)` variant listed by `agy models` |

- **Shell**: run the CLI through `<user's shell> -ic` when it is a shell alias or function.
- **Input and time**: close standard input, and bound the run with the time the calling skill sets, as the command tool's timeout or with `timeout <seconds>` where that command exists.
- **Model and effort**: when the CLI rejects the named model or effort, take the matching entry from its model list (`models` or `--list-models`) and retry once.
- **Failure**: a run that is not installed, blocked by a sandbox, permission prompt, or missing network access, timed out, or empty has failed; report which of these it was.
- **Read-only runs** (a headless brainstorm participant; a Herdr tab participant must still write its answer file): Claude Code adds `--tools "Read,Grep,Glob" --add-dir <folder of the files it reads>`, which limits its tools whatever the user's settings allow; Codex is already read-only; Antigravity adds `--sandbox --mode plan`; Cursor has no read-only flag here. For Antigravity and Cursor the prompt also ends with "Write nothing to disk; your final reply is the answer.", and the side-effect check below catches what slips through.
- **Side effects**: after the run, check that the project's `git status` is unchanged and report any change to the user.

## 4. Synthesize

Read every answer, then write in the user's session language, bottom line first, translating the participants' code vocabulary per [Translate reports](../ai-assisted-software-development/references/human-facing-communication.md#2-naming-rules):

- **Recommendation**, with the reason, and the one condition that would change it.
- **Convergences**: points two or more participants reached on their own. Agreement is a signal, not proof: the models share much of their training.
- **Divergences**: who holds what, and what would settle each one: a fact to check (check it when cheap) or the user's choice (a decision card).
- **Unique ideas** that change the recommendation or open a decision, each with its participant; drop the rest.
- **Participants**: who answered, who failed, and the folder with the answer files.

A claim that drives the recommendation is verified first, or marked as not verified. A second round runs only when the user asks: a new brief built from the open divergences, still without anyone's answers.

---

## Success Validation

- [ ] Every participant got the same brief, with the facts it needed and no hint of the caller's leaning.
- [ ] Participants ran in parallel, alone, each writing to its own `<participant>/answer.md` and briefed to read only `brief.md` and the files it names; none saw or answered another or changed the project.
- [ ] Every answer was read only after all runs ended; failed runs were reported.
- [ ] The synthesis opened with a recommendation, then convergences, divergences with what settles each, and unique ideas, attributed by participant.
- [ ] Claims driving the recommendation were verified or marked as not verified.
- [ ] Herdr tabs were used only when the Herdr App was active, and collected runs were ended after their answers were read.
