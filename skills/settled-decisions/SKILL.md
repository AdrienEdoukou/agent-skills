---
name: settled-decisions
description: Keep a short record of what has been decided in a project and why, and check it before proposing a change, so an AI does not reopen or silently undo a choice. Use when a choice is made between real options, when the user says "we already decided that", when starting work on a project with history, or when a suggestion contradicts an earlier one.
---

# Settled Decisions

An AI sees the code, not the reason behind it. So it suggests, politely and every week, the exact thing that was tried and rejected in March. One file fixes that.

## The file

Use the decision file the project already has. If there is none, create `docs/decisions.md` and mention it in `AGENTS.md` or `CLAUDE.md` with one line: "Decisions already made are in docs/decisions.md. Do not reopen them without a new reason."

Group the decisions by subject, not by date. Each one takes one to four lines:

```markdown
## Search
- **Word search, not embeddings.** Works offline and needs no model to download. Tried embeddings on 3 January: 400 MB for two more right answers out of 50. (Sam, 2027-01-03)
  Reopen if: the files go beyond a few thousand, or people search in a language the files do not use.
```

Four things make an entry useful: what was chosen, what it beat, why, and **what would change the answer**. Without the last one, a decision becomes a superstition.

## Before you propose something

1. Look for the subject in the file.
2. If it is settled and nothing new has happened, follow it. Do not mention that you would have chosen differently.
3. If you have a new fact, such as a measurement, a changed price, or a new version, say: "This was decided on that date for this reason. Since then, this has changed." Then let the user choose.
4. If the work in front of you contradicts the file, say so before touching either one.

## When to write one

Write an entry when there were at least two real options, when someone would ask "why is it like this?" in six months, or when the user overruled you. Their reason is worth more than yours, so keep their words.

Do not record the obvious, the temporary, or what the code already says clearly.

Only the user settles a decision. When you choose something yourself to keep moving, mark it `(provisional, chosen by the assistant)` and mention it in your report.

## Keep it short

- When a decision changes, rewrite its entry and keep one line about the old one: what it was, and why it ended.
- Delete what no longer applies to anything.
- If the file passes two pages, it is holding explanations. Move those elsewhere and keep the choices.

## When asked to rebuild the history

For a project with no file, read the history of changes, the notes, and the discussions you can reach. List the decisions you find with their source, and mark each reason as **written** or **guessed**. Show the list, and keep only what the user confirms.
