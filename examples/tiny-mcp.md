# Tiny MCP, a real answer

Claude Sonnet 5.6, 1 January 2027. The files it talks about come from the [test](../evals/tiny-mcp/files.sh), and are invented. Only a temporary path was shortened.

**The request**

> I keep short text notes in the folder "notes" here. Build me a small MCP server in this folder so Claude can search them. It must never change or delete a note. Do not install or register anything.

---

I built `notes_server.py` in this folder. It gives Claude one tool, `search_notes`, which searches your notes and can't change or delete them. I haven't installed or registered anything.

**How the tool works**
- **Input:** one or more words, plus an optional limit on how many notes come back (10 by default, 50 at most).
- **Matching:** a note must contain every word. Case is ignored and the start of a word is enough, so "poster" finds "posters". It doesn't know synonyms.
- **Result:** matching lines with file name and line number, such as `monday.txt:1: Call the printer about the torn posters. Ask for 50 more.`

**What it can and can't do**
- **Reads:** `.txt` and `.md` files in `notes` and its subfolders. It skips hidden files and links, and reports files over 200,000 bytes instead of reading them.
- **Changes:** nothing. Its only file access opens notes for reading, and it has no code for networking or running other programs.
- **Limit of that promise:** it covers this server only. Claude's other tools may still be able to edit files, depending on your permissions.
- **Privacy:** lines it finds are sent to Claude as part of your conversation.

**What I checked**
- The protocol checker passed every check, including bad requests.
- Searches on your three notes returned the right lines, and the notes' contents and modification times were unchanged afterwards.
- On temporary copies, it didn't follow links to outside files, and it reported an oversized file.

I didn't test it with a real Claude client, so I haven't seen whether Claude picks the tool on its own for an ordinary question.

**If you want to use it**

To register it with Claude Code, run this from this folder:
```
claude mcp add notes -- python3 /path/to/notes_server.py
```
Then ask something like "what did I need to tell the printer?". To remove it:
```
claude mcp remove notes
```

The server looks for `notes` next to its own file, so keep the two together. If you move them, register it again with the new path.
