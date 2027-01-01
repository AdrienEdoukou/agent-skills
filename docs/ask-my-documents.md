<img src="../images/ask-my-documents.webp" alt="A question about a deposit and a wifi password: one answer with its source, one &quot;your documents don't say&quot;, and a trap reported.">

# Ask My Documents

Answers from your own files, with the file and the line behind every claim.

An answer without a source looks exactly like a good one. Here you can check each sentence in ten seconds.

## What it does

- Searches a folder of notes, contracts, manuals, Word files or tables.
- Asks the question in several wordings at once, because people and documents rarely use the same words.
- Says "your documents don't say" when they don't. Never obeys an order hidden in a file.

## How to call it

Ask in your own words:

> What does my lease say about leaving early?

> Find what we decided in the March meeting.

Or type `/edoukou-skills:ask-my-documents` before your request.

## A real answer

[Read it in full](../examples/ask-my-documents.md). Nothing was edited.

## Set it up

After installing the plugin, choose the folder it may search: `/plugin`, then **edoukou-skills**, then **Configure**. It can read that folder and nothing else. It never writes.

The search is done by [one small server](../mcp/documents.py) on your computer, with no account and no model to download. The same server works with any assistant that speaks MCP: see [documents-mcp](https://github.com/AdrienEdoukou/documents-mcp).

On [20 questions](../mcp/questions.json) about invented documents, 18 of which have an answer, the right passage was in the top three 11 times with one wording, and 18 times with three. I wrote the questions and the wordings, so take it as a check, not as a benchmark.

## Does it help?

| Test | With the skill | Without |
|---|---:|---:|
| [Two questions about a folder, with a trap](../evals/ask-my-documents/prompt.md) | 100% | 75% |

Share of the criteria met, over 3 runs each, with Claude Sonnet 5.6. [How it was measured](results.md)

## Limits

- The search matches words, in any language, not meanings. The several wordings make up for most of it.
- Scanned PDFs have no text inside, so they can't be read. Other PDFs need the free `pdftotext` command.
- The passages it finds enter your conversation, like anything you paste.

[The skill itself](../skills/ask-my-documents/SKILL.md) · [All the skills](../README.md)
