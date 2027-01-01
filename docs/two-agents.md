<img src="../images/two-agents.webp" alt="A shared journal with an entry by Claude and, before it, the one Codex left when it reached its limit.">

# Two Agents

Let two assistants share a project without stepping on each other.

My first version had three copies of everything, a registry per assistant, and a formal approval for each change. It protected very little and slowed everything. What survived fits in two plain files.

## What it does

- One page of rules that both assistants read, and one shared journal.
- Each entry says what changed, what was checked, what wasn't, and what comes next.
- One can attack what the other built, on its own copy.

## How to call it

Ask in your own words:

> Take over from where Codex stopped.

> I'm almost out of usage, get this ready for Codex.

Or type `/edoukou-skills:two-agents` before your request.

## A real answer

[Read it in full](../examples/two-agents.md). Nothing was edited.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Take over from the other agent](../evals/two-agents/prompt.md) | 100% | 92% |
| [Get ready for the other agent](../evals/two-agents-start/prompt.md) | 100% | 60% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- It doesn't start the other assistant. For that, see [Agent Relay](https://github.com/AdrienEdoukou/agent-relay).

[The skill itself](../skills/two-agents/SKILL.md) · [All the skills](../README.md)
