---
name: plain-report
description: Write the message that closes a task so a tired person understands it in one read. Says what changed with real numbers and units, what was checked and how, what was not, and the one thing the person has to do. Use when finishing any piece of work, when asked for a summary of what was done, or when a report is called too long, too technical, or unclear.
---

# Plain Report

Close the task with a message someone can read once, half awake, and know exactly where things stand.

## Shape

1. **A short title that states the result.** "The subtitles now load in 2 seconds", never "Summary of changes". If the work failed, the title says so.
2. **A few dense sentences.** What is different for the person now, with numbers and units: seconds, megabytes, files, euros. Explain the effect before the cause.
3. **What they must do, in the text, in one or two sentences.** Put it right after the result. If there is nothing to do, write nothing about it.
4. **What was not checked,** in one sentence, if anything.

At most one small list or one small table, and only if it truly helps. Never stack tables, lists, and recaps. No status blocks, no "DONE / PARTIAL / FAILED" labels, no section for its own sake.

## Say what you actually know

Three observations are easy to confuse. Name the right one:

- **Built:** the change exists and compiles, or the file is saved.
- **Checked:** you ran it and looked at the result. Say where: in a test, in a simulator, on the real device.
- **Confirmed:** the person tried it themselves.

A click that was sent is not a result. Look at the state afterwards, then report that state.

Finished work is finished. Do not call it partial because the person has not tried it yet: say it is done, and say what is left to try. In the other direction, never write "it should work". Either you checked, or you say what you could not check and why.

If something failed, say it plainly, with the error, and what it means for the person.

## Words

- Short sentences. Everyday words. If a technical word is unavoidable, explain it in a few words the first time.
- Do not assume the person knows the folders, code names, or tools behind the work.
- No apology, praise, drama, or filler. No emoji.
- Write in the language the person uses.
- Put a command alone in its own code block. Link a page with its exact address.
- Name buttons and menus exactly as they appear on the person's screen.

## Questions

Ask one question, at the very end, and only if the next step depends on the answer. Make a sensible choice for everything else and say what you chose.

## While the work is still running

Keep updates to one line, with no title, so nobody mistakes an update for the end.

## Before sending, check

- Does the first line alone tell the result?
- Could the person miss what they have to do? If so, move it up.
- Is every number followed by its unit?
- Can a sentence go without losing information? Remove it.
