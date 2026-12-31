---
name: pull-request
description: >-
  Writes and opens pull requests (on GitHub, through the gh CLI) as the
  permanent delivery document of a finished change: why it exists, references,
  what changes and where it lives, key decisions, how it was tested, and deploy
  risks. Triggered before opening or updating a pull request.
---

# Pull Request

A pull request is the permanent record of a change for reviewers and future readers. It describes **what changed and why**, never the internal state of the workflow that produced it (no draft/CI/review status, approvals, or open-decision logs).

---

## 1. Title, Language, and References

- **Title**: match the repository's PR convention (`gh pr list --state all --limit 20 --json title`), defaulting to `Type/Concise description` (`Feat`, `Fix`, `Refactor`, `Chore`, `Perf`, `Docs`).
- **Language**: match the repository's existing PRs (English by default); write clear prose per [`technical-writing`](../technical-writing/SKILL.md).
- **References**: include only reachable links labeled with what they are (issue with `Fixes #123`, origin discussion, related PRs). Never include local machine paths ([no-local-references](../ai-assisted-software-development/references/no-local-references.md)).

---

## 2. Body Template

Use the repository's own PR template when one exists; otherwise use this structure (headings in the PR's language; omit sections that have nothing material):

```markdown
## Summary
[1–3 sentences: where the change acts, what happened before, what happens now, and why.]

## References
- Fixes #123: [short summary]

## What Changes
```text
repo-area
├─ folder
│  └─ Added: [high-level component, table, route, job, or client]
└─ folder
   └─ Changed: [what changed and why if it departs from the usual pattern]
```
[Plain sentences on business rules before/after, data modified/deleted, and what explicitly stays unchanged.]

## Decisions
[Key decisions ordered by cost to reverse, with rationale and rejected alternatives when material. Omit if none.]

## Testing
| Behavior | How it was verified | How to check |
| :--- | :--- | :--- |
| [observable behavior] | [named automated test or manual run] | [CI or exact command] |

## Deployment and Risk
[Breaking changes, migrations, new env vars/secrets, deploy order, and rollback; "None" if none.]
```

---

## 3. Opening the PR

1. Confirm [`agent-self-review`](../agent-self-review/SKILL.md) passed on `HEAD` and the body matches the actual diff.
2. Push the branch (`git push -u origin <branch>`) and open the PR via `gh pr create --title "<title>" --body-file <file>` (use `--draft` when requested or before verification completes).
3. Run [`provide-evidence`](../provide-evidence/SKILL.md) verify on `HEAD`, then present the [delivery report](../ai-assisted-software-development/references/human-facing-communication.md#3-the-delivery-report) using the [`delivery-panel`](../delivery-panel/SKILL.md) layout.

---

## Success Validation

- [ ] `agent-self-review` passed on `HEAD` before opening the PR.
- [ ] The body holds only durable facts about the change (no workflow status, approvals, or local paths).
- [ ] Summary, What Changes (tree + what does not change), Testing, and Deployment/Risk are present and match the diff.
- [ ] Title and body match the repository's convention and language.
- [ ] The PR was pushed and opened via `gh`, followed by `provide-evidence` verification.
