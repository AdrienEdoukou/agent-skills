<img src="../images/prove-it-works.webp" alt="Six levels of proof, from reading it again to the user trying it.">

# Prove It Works

Check finished work by using it, and say how far the proof goes.

"The tests pass" and "it works" are two different sentences. AI assistants are quick to say the second when they only know the first.

## What it does

- Uses the result the way its user would, and looks at what happens.
- Tries to break it: empty, huge, strange, twice, interrupted.
- Reports what was seen, what broke, and what nobody has checked yet.

## How to call it

Ask in your own words:

> Is it really working?

> Check this before I send it to the client.

Or type `/edoukou-skills:prove-it-works` before your request.

## A real answer

[Read it in full](../examples/prove-it-works.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Is it really working?](../evals/prove-it-works/prompt.md) | 100% | 67% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- It works on copies and test data. It won't touch a real account to prove a point.
- The last level of proof is you, on your own device.

[The skill itself](../skills/prove-it-works/SKILL.md) · [All the skills](../README.md)
