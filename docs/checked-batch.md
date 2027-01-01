<img src="../images/checked-batch.webp" alt="Six comments. Three answers copied the words of the next line, so they are refused and asked again.">

# Checked Batch

Put hundreds of lines through an AI, and check that each answer is on the right one.

Long lists fail quietly. Line 48 was skipped, and everything after it moved up by one. Every answer looks perfect.

## What it does

- Each answer copies back the first words of its line, as many as it takes to tell the lines apart. No match, no answer.
- A [script](../skills/checked-batch/scripts/checked_batch.py) does the checking, so nothing depends on the model counting well.
- Only the refused lines are asked again. Nothing is written while one is missing.

## How to call it

Ask in your own words:

> Sort these 300 comments.

> Translate this list, one line each.

Or type `/edoukou-skills:checked-batch` before your request.

## A real answer

[Read it in full](../examples/checked-batch.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Sort 105 comments](../evals/checked-batch/prompt.md) | 100% | 75% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- The check is strong evidence, not proof, and it says nothing about whether an answer is good. That's why the skill also reads a sample.
- Items need words separated by spaces.

[The skill itself](../skills/checked-batch/SKILL.md) · [All the skills](../README.md)
