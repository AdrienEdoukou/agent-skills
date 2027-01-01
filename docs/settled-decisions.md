<img src="../images/settled-decisions.webp" alt="A decision card: word search, not embeddings, with the reason and when to reopen it.">

# Settled Decisions

Write down what you chose and why, so no AI reopens it next week.

An assistant sees the code, not the reason behind it. So it suggests, politely and every week, the thing you tried and rejected in March.

## What it does

- Keeps one short file: what was chosen, what it beat, why, and what would change the answer.
- Reads it before proposing anything.
- Comes back to a decision only with a new fact.

## How to call it

Ask in your own words:

> We already decided that.

> Let's use SQLite, not Postgres, I want one file.

Or type `/edoukou-skills:settled-decisions` before your request.

## A real answer

[Read it in full](../examples/settled-decisions.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Follow a past decision](../evals/settled-decisions/prompt.md) | 100% | 100% |
| [Record a new decision](../evals/settled-decisions-new/prompt.md) | 100% | 83% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- Only you settle a decision. When the assistant chooses something to keep moving, it marks it as provisional.

[The skill itself](../skills/settled-decisions/SKILL.md) · [All the skills](../README.md)
