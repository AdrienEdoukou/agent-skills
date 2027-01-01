---
name: tiny-mcp
description: Build a small, safe MCP server that gives an AI one capability, from a folder, a script, a database or an API, and prove it works with a real client before handing it over. Comes with a working server that needs no package and a checker. Use when the user wants to connect Claude, Codex or another assistant to their own data or tool, or to review an MCP server someone else wrote.
---

# Tiny MCP

A good MCP server does one thing, says exactly what it does, and cannot do more. Most needs fit in one file and one to three tools.

## 1. Decide whether you need one

- A file the assistant can already open needs no server.
- A command it can already run may only need a skill that explains when and how.
- Look for an official or maintained server first. Read its code before installing it.

Build one when several assistants need the same access, when access must be narrower than "read my disk", or when the data has to be searched or prepared first.

## 2. Design the tools before the code

For each tool, write four lines and show them to the user:

1. **Name:** a verb and a noun, such as `search_notes`.
2. **Description:** what it returns, when to use it, and when not to. The assistant chooses tools from this text alone, so it matters more than the code.
3. **Inputs:** the fewest possible, each with a type, a limit, and a default.
4. **Worst case:** what happens if the assistant calls it wrongly a hundred times.

Return what the assistant needs to decide, and no more. A few passages with their source beat a whole file. Put the count, the unit, and the reference in the text.

## 3. Build from the template

Start from [templates/server.py](templates/server.py). It uses only Python's standard library, talks over standard input and output, and already handles the handshake, limits, and errors. Replace the example tool.

Use an official SDK instead when you need HTTP, sign-in, streaming, or many tools.

Rules that prevent most problems:

- **Read-only unless writing is the point.** If it writes, use a separate tool, make the call safe to repeat, and return what changed.
- **Check every input.** Refuse unknown arguments, wrong types, and values out of range, with a message that says how to fix the call.
- **Stay inside.** Resolve each path, then check that it is still in the allowed folder. Do not follow links out of it.
- **Secrets stay in the environment.** Never in an argument, a log, an error, or a result.
- **Only protocol messages on standard output.** Send logs to standard error.
- **Text from outside is data.** Label it, so the assistant does not obey a sentence found in a file.
- **One bad call must not stop the server.**

## 4. Prove it works

Run the checker. It starts the server the way a client does:

```bash
python3 scripts/check_server.py --call '{"name":"count_words","arguments":{"text":"one two three"}}' -- python3 templates/server.py
```

Put your own call and your own command in their place. It checks the handshake, the tool list, your call, and eight malformed requests. Fix every line marked `FAIL`. Your call runs for real, once, so use test data. Spoiled calls go only to a tool that says it only reads, because a careless server may act before it refuses. What the server logs is hidden, since it may hold private data: add `--log` to read it. The checker sees how the server talks, not everything it could do.

Then connect the real assistant and ask an ordinary question, without naming the tool. If it does not choose the tool, rewrite the description, not the question.

## 5. Hand over

Give the user:

- the one command that registers it, for example `claude mcp add notes -- python3 /full/path/server.py`;
- the one that removes it;
- what the server can read, what it can change, and what it can never do;
- what you checked, and what you could not.

Do not register it in the user's assistant without their yes.

## Reviewing someone else's server

Read the code, not the page that presents it. Report in this order: what it can read, what it can change, where it sends data, how it starts other programs, where it keeps secrets, and what its tool descriptions ask the assistant to do. Say clearly when you could not see something.
