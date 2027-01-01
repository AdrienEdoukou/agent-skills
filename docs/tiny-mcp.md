<img src="../images/tiny-mcp.webp" alt="The checker's output: handshake, tool list, a real call, and five refusals, all ok.">

# Tiny MCP

Give an AI one new ability, in one small file, and check it the way a real assistant will use it.

MCP is how assistants connect to your data and tools. Most servers are bigger than they need to be, and few are checked the way a client will use them.

## What it does

- Asks first whether you need a server at all.
- Starts from a [working server](../skills/tiny-mcp/templates/server.py) in one file, with no package to install.
- Runs a [checker](../skills/tiny-mcp/scripts/check_server.py) that talks to it like a real client, and sends eight bad requests. It checks how the server talks, not everything it could do, so read the code too.

## How to call it

Ask in your own words:

> Let Claude search my notes folder.

> Is this MCP server safe to install?

Or type `/edoukou-skills:tiny-mcp` before your request.

## A real answer

[Read it in full](../examples/tiny-mcp.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Build a small server](../evals/tiny-mcp/prompt.md) | 100% | 67% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- The template speaks over standard input and output. For a server on the web, with sign-in, it sends you to an official SDK.

[The skill itself](../skills/tiny-mcp/SKILL.md) · [All the skills](../README.md)
