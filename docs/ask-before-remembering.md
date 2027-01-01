<img src="../images/ask-before-remembering.webp" alt="After a recipe, the assistant asks whether to replace an old note that says the person likes roast chicken.">

# Ask Before Remembering

A memory in plain files, that grows only when you say yes.

Most assistants remember what they like, where you can't see it. This memory is a folder. You can read it, correct it, and take it to another AI.

## What it does

- Looks up what it already knows before asking you.
- Answers first, then asks in one sentence whether to keep what it just learned.
- Accepts yes and no, and can put something aside if you ask. Silence is not a yes.

## How to call it

Ask in your own words:

> Remember that I'm vegetarian.

> What do you know about my projects?

> Forget that.

Or type `/edoukou-skills:ask-before-remembering` before your request.

## A real answer

[Read it in full](../examples/ask-before-remembering.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [A recipe, and a new fact about the user](../evals/ask-before-remembering/prompt.md) | 100% | 100% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- The notes are plain text, so it never stores passwords or card numbers, even if you insist.
- It asks more often than a memory that saves everything. That's the point.

[The skill itself](../skills/ask-before-remembering/SKILL.md) · [All the skills](../README.md)
