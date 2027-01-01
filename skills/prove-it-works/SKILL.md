---
name: prove-it-works
description: Check finished work by using it, and report evidence instead of confidence. Runs the real thing, looks at the result, tries to break it, and separates what was seen from what was assumed. Use before saying that something is done, fixed or working, when the user doubts a result, or after an AI wrote code, a file, an automation or a page.
---

# Prove It Works

"The tests pass" and "it works" are two different sentences. Use the work the way its user will, look at what happens, and report that.

## 1. Say what would prove it

Write one sentence per promise: "When someone does X, they see Y." Take the promises from the request, not from the code. If you cannot write the sentence, you do not know yet what finished means.

## 2. Climb as high as you can

| Level | What you did | What it proves |
|---|---|---|
| 1 | Read it again | Almost nothing. You will see what you meant to write. |
| 2 | It builds, or the file opens | It is not broken in the most obvious way |
| 3 | The tests pass | It does what the tests ask |
| 4 | You used it, and looked at the result | It works once, here |
| 5 | You used it under bad conditions | It holds |
| 6 | The user tried it on their own device | It works for them |

Go to level 5 whenever you can. Never claim a level you did not reach. Only the user can reach level 6.

An action is not a result. After a click, read the new state. After a write, read the file back. After a deployment, open the address. After a fix, first make the bug happen again on the old version, then show that it is gone.

## 3. Try to break it

Pick the five that fit:

- nothing: empty file, zero, no result, first use;
- too much: a very long text, thousands of rows;
- strange: accents, quotes, spaces in a path, a negative number, a date in the past;
- twice: the same action repeated, or two at once;
- interrupted: closed halfway, no network, full disk, usage limit reached;
- old: settings or files from the previous version;
- someone else: another account, another screen size, keyboard only, another language.

Work on a copy or on test data. Do not touch real accounts, real messages, or anything you cannot undo.

## 4. Distrust a clean result

If everything passed the first time, check that the test can fail: break the code on purpose, see the test turn red, and put it back. A test that cannot fail proves nothing.

## 5. Report

Start with the verdict in one sentence. Then a short table, only if there are more than two checks:

| Promise | What I did | What I saw |
|---|---|---|

Use exact figures and the real output, shortened. Then two lines:

- **Broke:** what failed, how to trigger it, and whether you fixed it.
- **Not checked:** what still needs a person, a device, or time.

Do not write "should work", "seems fine", or "everything is perfect". If a check failed and you fixed it, run it again, and the ones around it too.
