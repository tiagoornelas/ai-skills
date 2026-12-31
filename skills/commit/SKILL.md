---
name: commit
description: >-
  Prepares standardized Conventional Commits messages in the repository's
  commit language, ensuring concise, traceable commits free of local machine
  references. Triggered before every commit.
---

# Commit

---

## 1. Rules

- **Format**: `<type>(<scope>): <short description>` (`feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `style`, `perf`, `ci`). Scope is optional.
- **Title-only by default**: keep the first line ≤ 72 characters, no trailing period, and no task key in the title.
- **Optional task key**: when linked to a real tracker issue (Jira, GitHub, Linear), place it alone on line 3 between blank lines. Never reference local or git-ignored paths ([no-local-references](../ai-assisted-software-development/references/no-local-references.md)).
- **Body is an exception**: add a body only when requested or when a non-obvious workaround cannot be understood from the title alone — at most one paragraph of 3 lines, with no bullet points or lists.
- **Language**: match the repository's recent commits (`git log -20 --format=%s`); default to English when none exist. Write clear, direct phrasing per [`technical-writing`](../technical-writing/SKILL.md).

---

## 2. Structure

```text
<type>(<scope>): <description>

TASK-123

<optional single paragraph, max 3 lines, only when truly needed>
```

---

## Success Validation

- [ ] Message follows Conventional Commits in the repository's commit language.
- [ ] Title is ≤ 72 characters, has no trailing period, and contains no task key.
- [ ] Body (if present) is at most 3 lines with no bullet lists, and any task key sits alone on line 3.
- [ ] Zero local machine or git-ignored paths appear in the commit message.
