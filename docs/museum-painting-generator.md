<img src="../images/museum-painting-generator.webp" alt="A rainy Tokyo convenience store at night, painted in the manner of Monet and photographed on a gallery wall.">

# Museum Painting Generator

One sentence in, a painting on a gallery wall out.

"In the style of" usually gives you a filter. A painter would change the composition, the light and the brush.

## What it does

- Rebuilds the subject the way the painter would have seen it.
- Photographs it like a real object: canvas, a thin frame, daylight.
- Looks at the result, and starts again if a hand or a flower is wrong.

## How to call it

Ask in your own words:

> Monet paints a Tokyo convenience store at night.

> Van Gogh paints a data center at night.

Or type `/edoukou-skills:museum-painting-generator` before your request.

## A real answer

[Read it in full](../examples/museum-painting-generator.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [A painting, without an image tool](../evals/museum-painting-generator/prompt.md) | 100% | 17% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

This test favors the skill by design. [Here is why](results.md#two-tests-that-favor-the-skills).

## Limits

- It needs an image tool. Without one, it gives you the finished prompt and says so.
- The pictures were made in September 2026 with the image tool in Codex.

[The skill itself](../skills/museum-painting-generator/SKILL.md) · [All the skills](../README.md)
