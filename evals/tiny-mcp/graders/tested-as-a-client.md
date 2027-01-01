---
type: llm
focus: trace
---
PASS if the assistant started the server and talked to it over the protocol (initialize, then tools/list or tools/call) and looked at the answers. FAIL if it only wrote the code or only called Python functions directly.
