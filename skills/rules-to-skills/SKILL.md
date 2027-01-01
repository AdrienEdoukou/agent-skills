---
name: rules-to-skills
description: Turn the rules, corrections and habits already written in CLAUDE.md, AGENTS.md, memory notes and past conversations into a few well-tested skills, and make the instruction files shorter. Use when the user wants to create skills from how they already work, when an instruction file has become long, or when the same correction keeps coming back. Not for writing one skill from a clear brief.
---

# Rules to Skills

People have already written their best skills. They are scattered through instruction files, corrections, and sentences that start with "I told you that". This turns them into skills that load only when needed.

## 1. Gather

Read, with the user's agreement about which folders:

- `CLAUDE.md` and `AGENTS.md`, global and per project, including older versions;
- saved memory and feedback notes;
- decision files and working protocols;
- recent conversations, if you have access, for corrections that come back.

Read old versions too. A rule that was dropped tells you what does not work, and it is often the best part.

Keep a list with the source of each rule. Skip passwords, keys, and anything about other people.

## 2. Sort

Put each rule in exactly one place:

| The rule | Where it goes |
|---|---|
| Applies to nearly every message: language, tone, one question at a time | Stays in the instruction file |
| A method for one kind of task | **A skill** |
| Must happen every time, without exception | A hook or a script, because an instruction can be forgotten |
| A fact about a project | The project's own notes |
| Contradicts a newer rule, or is never used | Propose to remove it |

A skill needs a moment when it starts, a result that can be recognized, and something the model does not already do well on its own. If one is missing, it is not a skill.

## 3. Choose

Propose a table: the name, what it is for, the rules it comes from, and why it deserves to exist. Prefer five good ones to twenty thin ones. Merge two skills that would start at the same moment.

Leave out, and say why: what is private, what belongs to an employer or a client, what someone else wrote, and what would embarrass the user if it became public.

If the user asked you to go ahead, choose yourself. Otherwise wait for their choice.

## 4. Write

For each skill, one folder with a `SKILL.md`:

- **Name:** two or three plain words.
- **Description:** what it does, when to use it, and when not to. Use the words the user really types. The model decides from this text alone.
- **Body:** under 150 lines. Say what to do, in order. Give the reason when it is not obvious, because a reason covers the cases you did not think of.
- **Scripts** for counting, checking, and anything that must be exact.
- Remove names, paths, and tools that exist only on this computer.

Write rules as they were learned. "Blue links were invisible at night, so text stays at 94% white" teaches more than "ensure good contrast".

## 5. Test

For each skill, take two real requests from the past and one request where it must stay silent. Run them with and without the skill, and compare. Keep the skill only if the difference is visible and wanted. Check too that the description wakes it up without naming it.

## 6. Shorten the original

Propose a new version of the instruction file, without what the skills now carry. Show the difference and the number of lines saved. Keep a dated copy of the old file. Change nothing in the original without a yes.
