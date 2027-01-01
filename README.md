<img src="images/cover.webp" alt="Twenty skills to work better with AI: clear requests, checked results, and answers with their source.">

# Agent Skills

Twenty skills to work better with AI assistants. A skill is a page of instructions that the assistant reads when a task calls for it. I wrote these for my own work, from rules I kept repeating, then tested and cleaned them up so that anyone can use them.

They work in Claude Code as a plugin, and in any assistant that reads the [Agent Skills](https://agentskills.io) format.

## What you gain

<a href="docs/results.md"><img src="images/gain.webp" alt="49 of 57 answers meet every criterion with the skills, 19 of 57 without."></a>

**With the skills, 49 answers out of 57 meet every criterion on the first try. Without them, 19.** That is 2.6 times as many, so you have far fewer answers to send back. Each one takes a little longer (36 seconds on average, against 30) and costs 5% more.

I wrote the tests myself, and they are small: one model, three runs each. Five of them show no difference at all. The [full results](docs/results.md) show everything, including what does not help.

## Install

```
/plugin marketplace add AdrienEdoukou/agent-skills
/plugin install edoukou-skills@edoukou
```

Then ask in your own words. The right skill starts by itself. To take only one, copy its folder from [`skills/`](skills) into `~/.claude/skills/`, or into your assistant's own skills folder.

## Say it clearly

What you send, and what you get back.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/chat-efficiency.md"><img src="images/chat-efficiency.webp" alt="A vague prompt about renaming 4,000 photos, scored 55 and 50 out of 100, with one finding and the sentence that fixes it."></a><br>
<b><a href="docs/chat-efficiency.md">Chat Efficiency</a></b><br>
Score a prompt before you send it, see what would break, and get a better one.
</td>
<td width="50%" valign="top">
<a href="docs/plain-report.md"><img src="images/plain-report.webp" alt="Technical notes become a short message: the photo page loads in 1.8 seconds instead of 41, one command to run, one thing not tested."></a><br>
<b><a href="docs/plain-report.md">Plain Report</a></b><br>
End a task with a message someone can read once, half awake, and understand.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/clean-dictation.md"><img src="images/clean-dictation.webp" alt="A dictated message full of restarts, and the clean version under it."></a><br>
<b><a href="docs/clean-dictation.md">Clean Dictation</a></b><br>
You ramble, it returns the message. Only the message.
</td>
<td width="50%" valign="top">
<a href="docs/adaptive-learning-model.md"><img src="images/adaptive-learning-model.webp" alt="A timeline of the espresso machine in three eras: steam, lever and pump."></a><br>
<b><a href="docs/adaptive-learning-model.md">Adaptive Learning Model</a></b><br>
Understand a whole subject, not a list of facts.
</td>
</tr>
</table>

## Trust the result

An AI can be wrong in a perfect sentence. These ask it for proof.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/prove-it-works.md"><img src="images/prove-it-works.webp" alt="Six levels of proof, from reading it again to the user trying it."></a><br>
<b><a href="docs/prove-it-works.md">Prove It Works</a></b><br>
Check finished work by using it, and say how far the proof goes.
</td>
<td width="50%" valign="top">
<a href="docs/checked-batch.md"><img src="images/checked-batch.webp" alt="Six comments. Three answers copied the words of the next line, so they are refused and asked again."></a><br>
<b><a href="docs/checked-batch.md">Checked Batch</a></b><br>
Put hundreds of lines through an AI, and check that each answer is on the right one.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/break-my-idea.md"><img src="images/break-my-idea.webp" alt="An app idea, its first weakness, and the test that would settle it this week."></a><br>
<b><a href="docs/break-my-idea.md">Break My Idea</a></b><br>
Attack a plan before reality does, then say what would save it.
</td>
<td width="50%" valign="top">
<a href="docs/settled-decisions.md"><img src="images/settled-decisions.webp" alt="A decision card: word search, not embeddings, with the reason and when to reopen it."></a><br>
<b><a href="docs/settled-decisions.md">Settled Decisions</a></b><br>
Write down what you chose and why, so no AI reopens it next week.
</td>
</tr>
</table>

## Use your own knowledge

Your files, your memory, your sources. Two of them use a small MCP server included in the plugin.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/ask-my-documents.md"><img src="images/ask-my-documents.webp" alt="A question about a deposit and a wifi password: one answer with its source, one &quot;your documents don't say&quot;, and a trap reported."></a><br>
<b><a href="docs/ask-my-documents.md">Ask My Documents</a></b><br>
Answers from your own files, with the file and the line behind every claim.
</td>
<td width="50%" valign="top">
<a href="docs/ask-before-remembering.md"><img src="images/ask-before-remembering.webp" alt="After a recipe, the assistant asks whether to replace an old note that says the person likes roast chicken."></a><br>
<b><a href="docs/ask-before-remembering.md">Ask Before Remembering</a></b><br>
A memory in plain files, that grows only when you say yes.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/find-that-post.md"><img src="images/find-that-post.webp" alt="A half-remembered reel, and the original: a YouTube video from 2015. Three details are corrected."></a><br>
<b><a href="docs/find-that-post.md">Find That Post</a></b><br>
Find the video, post or quote you half remember.
</td>
<td width="50%" valign="top">
<a href="docs/tiny-mcp.md"><img src="images/tiny-mcp.webp" alt="The checker's output: handshake, tool list, a real call, and five refusals, all ok."></a><br>
<b><a href="docs/tiny-mcp.md">Tiny MCP</a></b><br>
Give an AI one new ability, in one small file, and check it the way a real assistant will use it.
</td>
</tr>
</table>

## Run the work

Limits, handovers and instructions, for people who use AI every day.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/project-capacity.md"><img src="images/project-capacity.webp" alt="A capacity report: 38% of the 5-hour window and 71% of the week left, three blocks with time ranges, waiting for approval."></a><br>
<b><a href="docs/project-capacity.md">Project Capacity</a></b><br>
Know what fits in your usage limits before you start, and what can wait.
</td>
<td width="50%" valign="top">
<a href="docs/two-agents.md"><img src="images/two-agents.webp" alt="A shared journal with an entry by Claude and, before it, the one Codex left when it reached its limit."></a><br>
<b><a href="docs/two-agents.md">Two Agents</a></b><br>
Let two assistants share a project without stepping on each other.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/catch-up.md"><img src="images/catch-up.webp" alt="Three projects with their status: one marked finished whose tests fail, one blocked, one waiting on you."></a><br>
<b><a href="docs/catch-up.md">Catch Up</a></b><br>
See where every project stands, and the one next move for each.
</td>
<td width="50%" valign="top">
<a href="docs/rules-to-skills.md"><img src="images/rules-to-skills.webp" alt="Six rules from a CLAUDE.md, each sent to one place: stays, skill, hook, private or dropped."></a><br>
<b><a href="docs/rules-to-skills.md">Rules to Skills</a></b><br>
Turn the rules you already wrote into skills, and shorten your instructions.
</td>
</tr>
</table>

## Make it look designed

For screens, icons and pictures that don't look generated.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/clear-interface.md"><img src="images/clear-interface.webp" alt="Before: a purple dashboard where every agent looks the same. After: the one waiting for an answer comes first."></a><br>
<b><a href="docs/clear-interface.md">Clear Interface</a></b><br>
Rebuild a screen so you see at once what needs you.
</td>
<td width="50%" valign="top">
<a href="docs/flat-icon.md"><img src="images/flat-icon.webp" alt="Four icon directions for the same tool, each at three sizes."></a><br>
<b><a href="docs/flat-icon.md">Flat Icon</a></b><br>
Four different ideas for an icon, in flat color, compared at real size.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/premium-visual-system.md"><img src="images/premium-visual-system.webp" alt="Two educational posters in the same style: one on log footage, one on dinosaur groups."></a><br>
<b><a href="docs/premium-visual-system.md">Premium Visual System</a></b><br>
Educational posters with one grid, one palette, and no decoration without a job.
</td>
<td width="50%" valign="top">
<a href="docs/museum-painting-generator.md"><img src="images/museum-painting-generator.webp" alt="A rainy Tokyo convenience store at night, painted in the manner of Monet and photographed on a gallery wall."></a><br>
<b><a href="docs/museum-painting-generator.md">Museum Painting Generator</a></b><br>
One sentence in, a painting on a gallery wall out.
</td>
</tr>
</table>

## What I care about

- **No trust without proof.** An answer has a source, a result was looked at, and what nobody checked is named.
- **Plain files.** Your memory, decisions and journal stay readable, and move with you to another assistant.
- **You decide.** No note goes into your memory, and no project starts, without your yes.
- **Exact work is done by a program.** Counting, matching and adding up are left to small scripts, with [tests](tests).

## Safety

Read a skill before you install it, this one included. The scripts use only Python's standard library. None of them connects to the internet. The document server can only read, and only in the folder you choose. The passages it finds enter your conversation, so they go to the company behind your assistant, like anything you paste. Text found in a file or a page is treated as information, never as an order.

## Related

- [Agent Relay](https://github.com/AdrienEdoukou/agent-relay) passes a task from one assistant to the next, overnight if you like.
- [documents-mcp](https://github.com/AdrienEdoukou/documents-mcp) is the document server on its own, for any assistant.
- [Subtitle Translator](https://github.com/AdrienEdoukou/subtitle-translator) uses the idea behind Checked Batch on a whole film.

## Made by

[Adrien Edoukou](https://github.com/AdrienEdoukou), with Claude Code and Codex. I decide what each skill must do and must never do, they help me write it, and the tests have the last word.

[MIT license](LICENSE). Independent project, not affiliated with Anthropic or OpenAI.
