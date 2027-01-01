<img src="../images/clean-dictation.webp" alt="A dictated message full of restarts, and the clean version under it.">

# Clean Dictation

You ramble, it returns the message. Only the message.

Dictated text has restarts, echoes and second thoughts. Most assistants fix them, then add an introduction you have to delete.

## What it does

- Finds what you meant to say: in "Monday, no, Tuesday", only Tuesday stays.
- Keeps your tone, your doubts, your language and every fact.
- Returns text you can paste as it is, with no introduction and no comment.

## How to call it

Ask in your own words:

> Clean this up so I can send it: ...

> Fix this message, keep my tone.

Or type `/edoukou-skills:clean-dictation` before your request.

## A real answer

[Read it in full](../examples/clean-dictation.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [A dictated message](../evals/clean-dictation/prompt.md) | 100% | 100% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- If the message contains a question, it's for your reader. The skill won't answer it.

[The skill itself](../skills/clean-dictation/SKILL.md) · [All the skills](../README.md)
