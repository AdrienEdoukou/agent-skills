---
name: premium-visual-system
description: Make an educational poster, infographic or social-media visual that looks art-directed, with one grid, one palette, checked facts and no decoration without a job. Use when asked for a poster, an infographic, a diagram to share, or a series of visuals that explain something, in history, science, technology or any factual subject. Not for slide decks, app screens or decorative art.
---

# Premium Visual System

Create educational images that look deliberately art-directed, not generically AI-generated. Use the image-generation tool for final raster creation and editing when there is one.

If no image tool is available but you can write files, build the image as one SVG file with the same rules. For a poster made mostly of words, diagrams, and labels, this is often the better choice, because every word is exact. Render it to PNG when a renderer exists, look at it, and repair it. Say that it was drawn in code.

If you can do neither, deliver the verified copy and the finished production prompt, and say plainly that no image was made.

## Core contract

- Preserve one recognizable visual family across unrelated subjects.
- Let subject matter determine the imagery, diagram type, and semantic colors, not the underlying identity.
- Optimize for one idea understood in about three seconds, followed by useful detail.
- Prefer editorial restraint, exact alignment, natural spacing, credible proportions, and concise copy.
- Every element must carry information. Remove decoration without a job.
- Never deliver malformed text, distorted technical objects, arbitrary visual effects, or inconsistent series frames.

Before composing any generation prompt, read [references/visual-dna.md](references/visual-dna.md). Use [references/source-prompt.md](references/source-prompt.md) as the canonical prompt-building pattern. Before delivery, read and apply [references/visual-qa.md](references/visual-qa.md).

## Workflow

1. **Resolve the brief.** Infer what is clear. Ask only when a missing answer would materially change the image. If the user requests continuity with an unavailable reference image, ask them to attach it; otherwise proceed.
2. **Verify content.** Check current, niche, uncertain, medical, scientific, or numerical claims with suitable primary sources before generation. Never invent data, measurements, quotations, or citations.
3. **Edit the copy.** Reduce the content to a concise title, essential labels, and one short explanatory layer. Preserve technical meaning. Prefer labels attached to the relevant visual over detached paragraphs.
4. **Choose the format.** Default to 4:5 for an educational social post, 9:16 for TikTok, Reels, or Stories, and 1:1 when square is requested. Follow explicit dimensions instead.
5. **Compose the prompt.** Keep the persistent visual-DNA block stable. Add a subject block that specifies the exact focal idea, objects, composition, labels, semantic colors, and scale treatment.
6. **Generate.** For a new image, create it directly. For an edit or continuation, include the relevant reference image and preserve its repeatable identity. Do not use a reference merely as vague inspiration when the user expects continuity.
7. **Inspect and repair.** Check the actual output at high detail. Regenerate or edit any important defect. Publication-grade work requires both QA passes in the checklist.
8. **Deliver.** Return the finished image with only concise context that helps the user use or continue the series.

## Copy and accuracy rules

- Keep rasterized text sparse. Prefer roughly 25 to 45 visible words, excluding short labels, unless the user explicitly needs more.
- Provide exact spelling, capitalization, values, and units in the generation prompt.
- For measurements, make the geometry plausible and label the view `to scale`, `approximately to scale`, `schematic`, or `not to scale` as appropriate.
- For sequences, keep the same object, projection, camera, lighting, material rendering, scale, and annotation language. Only the process state changes.
- For timelines, comparisons, maps, and processes, preserve a clear reading direction and visually inspect every requested unit.
- Do not place a source or scale bar inside the image unless it is accurate and useful. Provide sources outside the image when a clean source note is better.

## Series continuity

When creating multiple images, reuse the same prompt spine and explicitly lock:

- background and ink colors;
- typography character and hierarchy;
- margins, grid, spacing rhythm, and density;
- stroke widths, arrowheads, radii, and annotation forms;
- image treatment, projection, lighting, and material behavior;
- title placement and recurring series marker.

Change only the content layer and semantically necessary accents. A series must look related even when its subjects do not.

## Boundaries

This skill creates single educational images and small coherent series. It does not build applications, presentation systems, Keynote or PowerPoint files, long-form documents, or large template libraries. Route those requests to the appropriate artifact workflow.
