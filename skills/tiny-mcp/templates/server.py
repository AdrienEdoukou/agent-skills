#!/usr/bin/env python3
"""A complete MCP server in one file, with no package to install. Replace count_words with your own tool.

Talks over standard input and output, one JSON message per line. Logs must go to standard error.
"""
import json
import sys

NAME, VERSION = "my-server", "0.1.0"
PROTOCOLS = ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25")


class Refused(ValueError):
    """Raised when a call is wrong. The message is shown to the assistant, so say how to fix it."""


class UnknownMethod(Exception):
    pass


def count_words(text):
    words = text.split()
    return f"{len(words)} words, {len(text)} characters."


# One entry per tool: the function, then what the assistant sees.
TOOLS = {
    "count_words": (count_words, {
        "description": "Count the words of a text. Use when an exact count matters. Do not use to summarize.",
        "inputSchema": {
            "type": "object",
            "properties": {"text": {"type": "string", "maxLength": 20000, "description": "The text to count"}},
            "required": ["text"],
            "additionalProperties": False,
        },
        "annotations": {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False},
    }),
}
TYPES = {"string": str, "integer": int, "number": (int, float), "boolean": bool, "array": list, "object": dict}


def check(schema, given):
    """Enough of JSON Schema for small tools: required, unknown, type, length and range."""
    if not isinstance(given, dict):
        raise Refused("arguments must be an object.")
    fields = schema["properties"]
    for name in schema.get("required", []):
        if name not in given:
            raise Refused(f"Missing argument: {name}.")
    for name, value in given.items():
        if name not in fields:
            raise Refused(f"Unknown argument: {name}. Expected: {', '.join(fields) or 'none'}.")
        rule = fields[name]
        kind = rule.get("type", "string")
        if not isinstance(value, TYPES[kind]) or (kind in ("integer", "number") and isinstance(value, bool)):
            raise Refused(f"{name} must be of type {kind}.")
        if isinstance(value, (str, list)) and len(value) > rule.get("maxLength", rule.get("maxItems", 10**9)):
            raise Refused(f"{name} is too long.")
        if kind in ("integer", "number") and not rule.get("minimum", value) <= value <= rule.get("maximum", value):
            raise Refused(f"{name} is out of range.")
    return given


def answer(method, params):
    if method == "initialize":
        asked = params.get("protocolVersion")
        return {"protocolVersion": asked if asked in PROTOCOLS else PROTOCOLS[-1],
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": NAME, "version": VERSION}}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [{"name": name, **shown} for name, (_, shown) in TOOLS.items()]}
    if method == "tools/call":
        try:
            if params.get("name") not in TOOLS:
                raise Refused(f"Unknown tool: {params.get('name')}.")
            run, shown = TOOLS[params["name"]]
            text, failed = run(**check(shown["inputSchema"], params.get("arguments") or {})), False
        except Refused as problem:
            text, failed = str(problem), True
        return {"content": [{"type": "text", "text": text}], "isError": failed}
    raise UnknownMethod(method)


def main():
    for line in sys.stdin:
        reply = {"jsonrpc": "2.0", "id": None}
        try:
            message = json.loads(line)
            if not isinstance(message, dict):
                raise ValueError
            if "id" not in message:  # a notification expects no answer
                continue
            reply["id"] = message["id"]
            params = message.get("params") or {}
            reply["result"] = answer(message.get("method"), params if isinstance(params, dict) else {})
        except UnknownMethod as problem:
            reply["error"] = {"code": -32601, "message": f"Unknown method: {problem}"}
        except ValueError:
            reply["error"] = {"code": -32700, "message": "Not valid JSON"}
        except Exception as problem:  # never stop on one bad call. The message may hold a secret: log only its place
            place = problem.__traceback__
            while place.tb_next:
                place = place.tb_next
            print(f"{type(problem).__name__} at line {place.tb_lineno} of {place.tb_frame.f_code.co_filename}", file=sys.stderr)
            reply["error"] = {"code": -32603, "message": "Internal error"}
        print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    main()
