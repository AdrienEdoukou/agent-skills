<img src="../images/project-capacity.webp" alt="A capacity report: 38% of the 5-hour window and 71% of the week left, three blocks with time ranges, waiting for approval.">

# Project Capacity

Know what fits in your usage limits before you start, and what can wait.

Long tasks tend to hit the limit halfway through, with nothing finished and nothing that runs.

## What it does

- Splits the work into blocks that are each complete and safe to leave.
- Says which ones fit now, and which should wait for a reset.
- Records how long each block really took, and corrects the next estimates by that ratio. A [script](../skills/project-capacity/scripts/calibration.py) does the arithmetic, and [tests](../tests/test_calibration.py) check the script.

## How to call it

Ask in your own words:

> How much of this can we finish today?

> Plan this project around my usage limits.

Or type `/edoukou-skills:project-capacity` before your request.

## A real answer

[Read it in full](../examples/project-capacity.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Plan around the usage limits](../evals/project-capacity/prompt.md) | 100% | 33% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- Nothing starts until you approve, even if your first message says to build.
- Claude can't always read your limits. When it can't, give the percentages in your message.
- The record of durations stays on your computer, in `~/.local/state/project-capacity/`.

[The skill itself](../skills/project-capacity/SKILL.md) · [All the skills](../README.md)
