<img src="../images/chat-efficiency.webp" alt="A vague prompt about renaming 4,000 photos, scored 55 and 50 out of 100, with one finding and the sentence that fixes it.">

# Chat Efficiency

Score a prompt before you send it, see what would break, and get a better one.

A vague prompt costs you twice: once for the wrong answer, once for the explanation you should have given at the start.

## What it does

- Scores the wording and the technical plan separately, from 0 to 100, always with the same bands.
- Names what would go wrong, and writes the sentence that fixes it.
- Ends with a complete prompt you can paste. If yours is already good, it says so and stops.

## How to call it

Type it, because it never starts by itself:

```
/edoukou-skills:chat-efficiency make me a script that renames all my photos by date
/edoukou-skills:chat-efficiency look at this conversation, what wasted my time?
```

## A real answer

[Read it in full](../examples/chat-efficiency.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [A vague prompt that could lose photos](../evals/chat-efficiency/prompt.md) | 78% | 0% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

This test favors the skill by design. [Here is why](results.md#two-tests-that-favor-the-skills).

## Limits

- It never starts the task. It only runs when you call it.
- The scores are judgments. They measure nothing.

[The skill itself](../skills/chat-efficiency/SKILL.md) · [All the skills](../README.md)
