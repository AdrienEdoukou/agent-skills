---
name: catch-up
description: Produce a concise, evidence-backed catch-up on the user's main ongoing projects across recent assistant sessions and local work. Use when the user says "Catch Up" or asks what they have been working on, where their projects stand, what remains, or for a portfolio-style progress update. Consolidate related conversations into projects and exclude one-off chats.
---

# Catch Up

Give the user a current portfolio view of their meaningful work, not a conversation recap.

Answer in the language used in the request. Default to English when the request has no clear language.

## Evidence

Use the freshest available evidence, normally in this order:

1. List saved projects and recent tasks. Read only the tasks that appear to represent substantive or ongoing work.
2. Group tasks that share the same product, objective, repository, workspace, or durable deliverable. A project may span several tasks; a task is not automatically a project.
3. Inspect the relevant local project state when accessible. Prefer authoritative plans, status files, receipts, recent deliverables, version control state, tests, and modification times over conversational claims.
4. Use memory as a discovery index and historical baseline when available, then verify drift-prone facts against current tasks or files when practical.
5. Include projects from outside the assistant only when there is concrete local, connected-app, or user-provided evidence. Do not infer progress from an application name alone.

Keep discovery bounded. Read [references/project-selection.md](references/project-selection.md) when project inclusion or status classification is unclear.

## Reporting Rules

- Select the few projects that materially help the user get caught up. Default to 3 to 7 projects, but use fewer when evidence is thin.
- Prefer active, recently advanced, blocked, or awaiting-user-action projects. Omit completed one-off chores and casual research unless they feed an ongoing project.
- Consolidate duplicate or follow-up tasks under one stable project name.
- Separate confirmed current state from older or unverified history.
- Never treat a proposal, plan, simulated test, or partial artifact as completed implementation.
- Do not equate recent activity with progress. State what actually changed.
- Do not modify projects, send messages, resume tasks, or create new work unless the user separately asks.
- If live evidence cannot be accessed, say what sources were available and mark the result as a partial snapshot.

## Default Output

Lead with a compact overall read: what is moving, what is stalled, and what most needs attention.

For each project, report:

- **Project** and a plain-language status: `On track`, `In progress`, `Waiting on you`, `Blocked`, `Ready to resume`, `Completed`, or `Unclear`.
- **Where it stands:** the latest confirmed outcome or milestone.
- **What remains:** the smallest meaningful unfinished scope.
- **Next move:** one concrete action, naming who must act when known.
- **Confidence / freshness:** include only when evidence is old, incomplete, or conflicting.

End with a short priority order, usually the top 1 to 3 projects worth resuming. Avoid generic follow-up questions when the evidence already supports a useful recommendation.

Adapt depth to the request. For a quick catch-up, keep each project to a few lines. For a full review, add dates, evidence links, risks, and recent changes without reverting to a task-by-task transcript.
