<img src="../images/clear-interface.webp" alt="Before: a purple dashboard where every agent looks the same. After: the one waiting for an answer comes first.">

# Clear Interface

Rebuild a screen so you see at once what needs you.

I made an app that dims the screen. Quiet gray text looked elegant until the room got dark. These rules come from fixing that.

## What it does

- Lists everything on the screen, and loses nothing.
- Puts first what people came for, on one grid, with text that stays readable in the dark.
- Makes the dangerous button hard to press by mistake. Then follows each change to what it affects.

## How to call it

Ask in your own words:

> This looks generated, fix it.

> Review my settings page.

Or type `/edoukou-skills:clear-interface` before your request.

## A real answer

[Read it in full](../examples/clear-interface.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Rebuild a dashboard](../evals/clear-interface/prompt.md) | 100% | 89% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- For tools, dashboards and settings. Not for marketing pages.
- It may not see the result if it can't render a page. It says so.

[The skill itself](../skills/clear-interface/SKILL.md) · [All the skills](../README.md)
