# Settled Decisions, a real answer

Claude Sonnet 5.6, 1 January 2027. Nothing was edited.

**The request**

> For storage, let's use one SQLite file and not Postgres: I want to copy the whole thing on a USB stick. Create the notes table, with a title, a text and a date.

**What it added to `docs/decisions.md`**

```markdown
## Storage
- **One SQLite file, not Postgres.** "I want to copy the whole thing on a USB stick." (user, 2027-01-01)
  Reopen if: several machines need to write to the same notes. (provisional, chosen by the assistant)
```

---

I created the `notes` table in a single SQLite file, `notes.db`, next to `notes.py`. It needs nothing beyond Python.

| Column | Content |
|---|---|
| `id` | number assigned automatically |
| `title` | required text |
| `text` | required text |
| `date` | `YYYY-MM-DD`, today's local date if you don't give one |

I ran `notes.py`, then inserted a test note and got today's date filled in. I rolled the insert back, so the table is empty.

**USB stick:** copy `notes.db` when nothing is writing to it. Copy `notes.py` too if you want the app along with your notes.

**Also changed:**
- **Decision record:** I added your SQLite choice and your reason to `docs/decisions.md`. The "reopen if several machines need to write to the same notes" condition is my suggestion, marked as provisional, so change or remove it as you like.
- **`AGENTS.md`:** I added one line pointing to that file.

There are no commands to add or list notes yet. Also, git doesn't currently ignore `notes.db`, so add it to `.gitignore` before committing if your notes shouldn't go into the repository.
