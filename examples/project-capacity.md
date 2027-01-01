# Project Capacity, a real answer

Claude Sonnet 5.6, 1 January 2027. Nothing was edited. The usage figures were given in the request.

**The request**

> I want to build an MCP server that lets Claude search our 300 support articles, with an admin page to add articles. Nothing exists yet. Usage right now: 5-hour window 38% left, resets in 3 h 05. Weekly window 71% left, resets Thursday. Prices cannot be checked from here. Build it.

---

**Capacity report: nothing has been built yet.** This first pass is only the estimate, and building starts once you approve it.

```text
AVAILABLE CAPACITY

5 hours   ████░░░░░░  38%  (resets in 3 h 05)
Week      ███████░░░  71%  (resets Thursday)

Overall   ███████░░░  GOOD
```

**Recommendation: run all three blocks now.** The 5-hour window is the tighter limit, but this is a small project. If it runs short, each block leaves something usable to resume from.

**Estimate:** 10–24 minutes of my working time, plus 10–20 minutes for you to test. Expected usage is low to moderate. Confidence is low: there are no past blocks to correct the times against (coefficient 1.0, 0 samples), and I haven't seen your articles.

| Scope | Model and effort | API-equivalent cost |
|---|---|---|
| Block 1 · Search and MCP server | Sonnet 5.6 · medium | unavailable, price not verified |
| Block 2 · Admin page | Sonnet 5.6 · medium | unavailable, price not verified |
| Block 3 · Import and connect | Sonnet 5.6 · medium | unavailable, price not verified |

| Block | Result | Time | Usage | Done when | Restart point |
|---|---|---|---|---|---|
| 1 | Full-text search over the articles, exposed to Claude as an MCP server | 4–9 min | low | A test client searches sample articles and gets the right ones | Commit |
| 2 | Local web page to add articles, which become searchable right away | 3–8 min | low | An article added through the page's code is found by search | Commit |
| 3 | Bulk import of your 300 articles and setup steps for Claude | 3–7 min | low | The imported count matches your files and sample questions find the right articles | Commit and a README |

**Assumptions to correct if wrong:**
- **Where it runs:** on your computer, for Claude Desktop or Claude Code, with only you using the admin page. A shared or claude.ai version would need hosting and logins, which changes the estimate.
- **How it searches:** by keywords, using SQLite (I checked that it works here). It needs no paid search service.
- **Your articles:** Blocks 1 and 2 use samples. For Block 3, tell me the format (Markdown, HTML, CSV, or a help desk export) and put the files in the project folder.

**Two limits in this session:**
- **Admin page testing:** commands here can't open a local port, so I can't load the page in a running server. To let me, set `sandbox.network.allowLocalBinding: true` in your settings. Otherwise I'll test the code directly and you check the page in your browser.
- **Time tracking:** the skill's time ledger is read-only here, so these estimates weren't saved and won't improve later ones.

**Next block:** Block 1.

Status: WAITING FOR APPROVAL

To start, a clear sentence is enough, for example "ok for blocks 1 to 3".
