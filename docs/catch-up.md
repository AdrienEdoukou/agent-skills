<img src="../images/catch-up.webp" alt="Three projects with their status: one marked finished whose tests fail, one blocked, one waiting on you.">

# Catch Up

See where every project stands, and the one next move for each.

You have six things open and no idea where you left them. The README says "finished". The tests don't.

## What it does

- Looks at files, commits and recent sessions, and groups them by project.
- Gives each one a status and a next move, and says who has to make it.
- Trusts evidence over claims. A plan never counts as finished work.

## How to call it

Ask in your own words:

> Catch me up.

> What was I working on, and what's stuck?

Or type `/edoukou-skills:catch-up` before your request.

## A real answer

[Read it in full](../examples/catch-up.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Five folders, one false "finished"](../evals/catch-up/prompt.md) | 83% | 42% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- It sees only the folders and tools it can open. It says so when something is missing.

[The skill itself](../skills/catch-up/SKILL.md) · [All the skills](../README.md)
