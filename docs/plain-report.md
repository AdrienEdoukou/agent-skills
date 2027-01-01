<img src="../images/plain-report.webp" alt="Technical notes become a short message: the photo page loads in 1.8 seconds instead of 41, one command to run, one thing not tested.">

# Plain Report

End a task with a message someone can read once, half awake, and understand.

I tried the opposite first. For weeks, every answer came with a status in capitals, a table of what was done, and a to-do block. It was so well organized that I couldn't read it. This is what replaced it.

## What it does

- The first line is the result, with its numbers.
- Then what you have to do, then what was not checked. Nothing else.
- Keeps three things apart: it was built, it was checked, and you tried it yourself.

## How to call it

Ask in your own words:

> Write the message that says it's finished.

> Your report is too long, tell me what I need to know.

Or type `/edoukou-skills:plain-report` before your request.

## A real answer

[Read it in full](../examples/plain-report.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Notes into a final message](../evals/plain-report/prompt.md) | 89% | 44% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- It makes the report clear. It doesn't make the work right: see [Prove It Works](prove-it-works.md).

[The skill itself](../skills/plain-report/SKILL.md) · [All the skills](../README.md)
