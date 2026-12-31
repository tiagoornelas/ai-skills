# Human-Facing Communication

Supplements `global/AGENTS.md` with the concrete formats for presenting decisions, authorizations, and the final delivery report.

---

## 1. Presenting Decisions Taken (Ratification)

When presenting Human Layer decisions taken during a delivery, order them by **cost to reverse** (hardest first) and include for each:
- **What was decided** (in product terms, not bare handles)
- **Why** (reason, evidence, and main alternative not taken)
- **Cost to reverse** (and confidence level if evidence was thin)

## 2. Authorizations

Before any action whose effect leaves the branch (merge, deploy, publish, production/shared writes, external messages, paid resources, rewriting shared history, deleting data), ask a single yes/no question stating:
- Exact target and scope
- Read-only or what it writes
- What stays untouched

## 3. The Delivery Report

When handing a finished delivery to the user, present one concise screen using the [`delivery-panel`](../../delivery-panel/SKILL.md) layout:
1. **Header**: one sentence on what changes, for whom, and where, plus issue link (if any) and verdict.
2. **DEPENDS ON YOU**: every decision to ratify (ordered by cost to reverse) and anything the user must see with their own eyes.
3. **CHANGE**: the [change card](change-card.md) tree, plain sentences on rules/data/unchanged areas, and the design weight ruler.
4. **VERIFICATION**: both pillars on `HEAD` — Quality (`agent-self-review`) and Evidence (`provide-evidence`).
5. **PRS**: one [PR line](change-card.md#4-pr-line) per PR (`commits ─ PR ─ CI ─ quality ─ evidence`).
6. **Closing question**: ask the user to ratify the decisions and authorize the merge (or name what to change).
