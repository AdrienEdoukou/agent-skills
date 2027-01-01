---
name: clear-interface
description: Review or rebuild a screen so it stays clear when it matters, in a dim room, in a hurry, or on a small display. Fixes reading contrast, alignment, hierarchy, hidden controls and states, and follows every visual change through to what it affects. Use for app panels, settings, dashboards and tools, when a screen looks generated, cluttered, hard to read, or unfinished. Not for marketing pages.
---

# Clear Interface

An interface is good when someone tired, in a hurry, or in a dark room still finds the right control the first time. Work in this order. Each step depends on the one before.

## 1. List what is there

Write down every label, value, control, state, and action on the screen. Keep them all, with their exact values and behavior. Never invent data to fill a space: remove the space. Find out who uses this screen, where, and what they came to do.

## 2. Put first things first

- The action people came for is visible without scrolling, opening, or hovering.
- Order sections by how often they are used, not by how the code is organized.
- What is not part of the main job moves one click away, and comes back in one click.
- Name things by what they do for the person. Do not name a setting after the app that happens to be open.

## 3. One grid

- One left edge and one right edge for every row. One spacing scale, for example 4, 8, 12, 16, 24, 32.
- The panel takes the room it needs and no more. Compact is good. Cramped is not.
- Group related controls once. A card inside a card is a sign the grouping is wrong.
- Text next to an image aligns with the top of the image when there are several lines.

## 4. Reading comes before style

- Main text is close to full contrast: about 94% white on dark, near black on light. Supporting text stays at 70% or more on dark.
- Quiet gray text looks elegant until the screen is dimmed. Check the screen at low brightness, and check at least 4.5:1 for small text.
- Numbers use fixed-width figures, so they do not jump when they change.
- Two or three text sizes are enough on one screen.
- Use sentence case. Capitals only for very short section labels.

## 5. Color has a job

- Neutral by default. A color marks a state, a category, or the one main action.
- Never use color alone: pair it with a word, a shape, or a position.
- Avoid gradients, glow, blurred glass behind text, and decorative icons. If an element cannot be explained in one sentence, remove it.

## 6. Every state

Design these, not only the full screen: empty, loading, error, disabled, selected, hovered, keyboard focus, very long text, one item, hundreds of items.

- A folded section shows a dot when something inside is not at its default value.
- Each setting shows its current value, and can be put back to default without hunting for it.
- When a feature is unavailable, say so and say why. Do not leave a dead control.

## 7. Make the dangerous thing hard

For an action that deletes, pays, sends, or cannot be undone:

- It is never the brightest or the biggest button, and never the one under the finger by habit. The safe choice comes first.
- Say what will be lost, with the number, right next to the button: "Delete 48,210 rows. No backup found."
- The button names the act: "Delete the table", not "Approve" or "OK".
- One click is not enough. Ask once more, or offer to undo.

## 8. Follow the change through

A visual change is never alone. After changing one thing, check what it touches:

- If thumbnails grow, the text beside them grows, the alignment moves, and the freed space gets used.
- If something floats or gets bigger, every menu, drawer, and last row of a list must still be reachable.
- If a row component is shared, look at the other screens that use it.

## 9. Look at it

Render the screen and look at the picture, not only the code. Check a small window, a large one, a dark room, a keyboard without a mouse, and reduced motion. Fix what you see, then look again.

## Answer

Show the new screen first. Then list what changed and why, in a few lines, starting with the change that helps most. Say what you could not check.

If you were asked only for a review, give the findings in order of harm to the person using it. For each one: where it is, what goes wrong for them, and the exact fix.
