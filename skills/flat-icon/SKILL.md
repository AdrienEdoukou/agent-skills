---
name: flat-icon
description: Design an app icon as clean SVG, with flat color, thick geometric shapes and a 1970s spirit, then compare several directions at real size. Use when asked for an app icon, a logo mark, or a menu bar icon, or when an existing icon looks generated. Not for illustrations or photo-realistic icons.
---

# Flat Icon

A good mark is one with nothing left to remove. It should be recognized at 16 pixels, described in one sentence, and drawn from memory.

## Start from the app, not from the style

Write one sentence on what the app does for a person. List three or four objects, movements, or shapes that belong to it. Drop the first idea everyone has: the gear, the magnifier, the lightning bolt, the chat bubble, the orbit.

The icon is an abstraction of the app that someone can still recognize. Look at every new app through the same prism, but never recycle a composition made for another one.

## The language

- **Flat color only.** No gradient, no shadow, no glow, no shine. If a surface needs light, draw the light as a flat shape.
- **Two to four colors,** usually one near-black, one cream, and one or two strong ones. Give exact hex values.
- **Thick geometry:** bands, arches, circles, half circles, blocks. Let shapes run off the edge. Cropping makes a mark bigger than its frame.
- **Strict rules:** equal gaps, shared centers, a small set of angles. The 1970s design manuals of public agencies are the right reference: few shapes, strict rules, strong color.
- **Nothing that can be misread.** Look for accidental faces, body parts, flags, and letters.

## Draw

Write plain SVG by hand on a 1024 by 1024 canvas:

- put the background in a rounded square with a corner radius of about 22.5% of the side, and clip every shape to it;
- use round numbers and simple primitives, so a person can edit the file;
- no filters, no embedded images, no text unless the letter is the idea.

## Explore, then choose

1. Draw at least four directions that differ in idea, not in color.
2. Put them side by side on one sheet, each at 256, 64, 32, and 16 pixels, on a light and a dark background.
3. Look at the sheet. Remove any direction that turns into a blob at 32 pixels.
4. Recommend one, in one or two sentences, and say what weakens the others.
5. Refine only the chosen one: optical centering, gap width, one shade up or down.

If you can render images, render the sheet and inspect it before answering. If you cannot, say so.

## Deliver

One folder per app: the SVG of each direction, a 1024-pixel PNG of the chosen one if a renderer is available, and the comparison sheet. Never overwrite an earlier version. Number the new one.

## Before sending, check

- Can a stranger guess the family of app?
- Does it still read at 16 pixels?
- Can one more shape or color go? Remove it and compare.
- Would it look at home next to a hundred generated icons? If yes, start again from the idea.
