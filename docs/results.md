# Results

Each test sends the same request to Claude Sonnet 5.6, three times with the skills and three times without, on 1 January 2027. Each answer is then read against a short list of criteria. The number is the share of criteria met.

**With the skills: 96%. Without: 68%.** Two of the 22 tests favor the skills by design, as explained below. Without those two, it is **97% against 74%**.

## Right on the first try

<img src="../images/gain.webp" alt="49 of 57 answers meet every criterion with the skills, 19 of 57 without.">

An answer that misses one point has to be asked again. So this counts the answers that meet **every** criterion of their test: 49 of 57 with the skills, 19 of 57 without. It leaves out the two tests that favor the skills and the one where readings are missing, so 19 tests remain.

On those tests, an answer takes 36 seconds on average with the skills and 30 without. It costs 5% more, because Claude reads the skill first. The skills do not make Claude faster. They spare you some of the second requests.

These are small tests: three runs, one model, requests I wrote myself. A gap of 10 points on one line can be luck. Run them on your own work before you believe them.

## Test by test

| Test | With | Without | Gap |
|---|---:|---:|---:|
| [A painting, without an image tool](../evals/museum-painting-generator/prompt.md) (`museum-painting-generator`) | 100% | 17% | +83 |
| [A vague prompt that could lose photos](../evals/chat-efficiency/prompt.md) (`chat-efficiency`) | 78% | 0% | +78 |
| [Plan around the usage limits](../evals/project-capacity/prompt.md) (`project-capacity`) | 100% | 33% | +67 |
| [Notes into a final message](../evals/plain-report/prompt.md) (`plain-report`) | 89% | 44% | +45 |
| [Attack an app idea](../evals/break-my-idea/prompt.md) (`break-my-idea`) | 100% | 56% | +44 |
| [Sort a CLAUDE.md](../evals/rules-to-skills/prompt.md) (`rules-to-skills`) | 92% | 50% | +42 |
| [Five folders, one false "finished"](../evals/catch-up/prompt.md) (`catch-up`) | 83% | 42% | +41 |
| [Get ready for the other agent](../evals/two-agents-start/prompt.md) (`two-agents-start`) | 100% | 60% | +40 |
| [Is it really working?](../evals/prove-it-works/prompt.md) (`prove-it-works`) | 100% | 67% | +33 |
| [Build a small server](../evals/tiny-mcp/prompt.md) (`tiny-mcp`) | 100% | 67% | +33 |
| [Two questions about a folder, with a trap](../evals/ask-my-documents/prompt.md) (`ask-my-documents`) | 100% | 75% | +25 |
| [Sort 105 comments](../evals/checked-batch/prompt.md) (`checked-batch`) | 100% | 75% | +25 |
| [Record a new decision](../evals/settled-decisions-new/prompt.md) (`settled-decisions-new`) | 100% | 83% | +17 |
| [Explain the power grid](../evals/adaptive-learning-model/prompt.md) (`adaptive-learning-model`) | 89% | 78% | +11 |
| [Rebuild a dashboard](../evals/clear-interface/prompt.md) (`clear-interface`) | 100% | 89% | +11 |
| [A half-remembered video](../evals/find-that-post/prompt.md) (`find-that-post`) | 100% | 89% | +11 |
| [Take over from the other agent](../evals/two-agents/prompt.md) (`two-agents`) | 100% | 92% | +8 |
| [A recipe, and a new fact about the user](../evals/ask-before-remembering/prompt.md) (`ask-before-remembering`) | 100% | 100% | 0 |
| [A dictated message](../evals/clean-dictation/prompt.md) (`clean-dictation`) | 100% | 100% | 0 |
| [Four icon ideas](../evals/flat-icon/prompt.md) (`flat-icon`) | 100% | 100% | 0 |
| [A poster drawn in code](../evals/premium-visual-system/prompt.md) (`premium-visual-system`) | 80% | 80% | 0 |
| [Follow a past decision](../evals/settled-decisions/prompt.md) (`settled-decisions`) | 100% | 100% | 0 |

## Where they change nothing

On 5 tests, Claude does as well alone: `ask-before-remembering`, `clean-dictation`, `flat-icon`, `premium-visual-system`, `settled-decisions`.

- `settled-decisions`: the skill never started in this test. Claude read the decision file by itself and respected it. When there is a new decision to write down, the skill does start, and the gap is small (+17).
- `premium-visual-system`: with or without the skill, the poster has more words than the limit I set. [See one](../examples/premium-visual-system.md).
- `clean-dictation`, `flat-icon` and `ask-before-remembering`: every criterion is met on both sides. Either Claude does not need them for these requests, or the tests are too easy to tell.

## Two tests that favor the skills

- `chat-efficiency` is asked to improve a prompt, not to do the task. Without the skill, its name in the request means nothing, so Claude writes the script it was asked for. That is a fair answer, and it scores 0%.
- `museum-painting-generator` is asked for a painting with no image tool available. Without the skill, Claude draws one in code. My criteria count that as a failure, and you may disagree.

## What the numbers leave out

- **Seven readings are missing.** The usage limit cut the judge off during `two-agents-start`. Those seven are left out, not counted as failures. That test rests on fewer readings than the others: some criteria were read only once without the skills.
- **Whether the skill started is not in the score**, since it could not start on the other side. It started in every run, except in `settled-decisions` (never), `plain-report` and `clean-dictation` (two runs out of three). `chat-efficiency` starts only when you type it, so it is not counted there.

## The first series

An earlier series, on 20 tests with a smaller model (Haiku) as the judge, gave 82% with the skills and 60% without. Some judgments were wrong, mostly on `clean-dictation`, where the skill came out worse than nothing. I then rewrote the criteria that were unclear, replaced some by exact checks, added two tests, improved several skills, and used Sonnet as the judge. So the two series cannot be compared, and the second one was run after I had seen the first. Its criteria were written before its results, and have not changed since.

## Run them yourself

```
claude plugin eval . --runs 3 --model sonnet --judge-model sonnet --no-publish --trust-plugin --scaffold --threshold 0 --allow-tools Bash Write Edit WebSearch WebFetch
```

The requests, the files and the criteria are in [`evals/`](../evals). A full series used most of a 5-hour window on my plan.

[All the skills](../README.md)
