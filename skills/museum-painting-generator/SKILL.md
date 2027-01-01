---
name: museum-painting-generator
description: Create a convincing original or reinterpreted painting and present it as a close, luminous, photorealistic museum photograph. Use when the user supplies a painting idea, subject, existing artwork, artist, movement, visual style, or interpretive combination and wants a finished image rather than prompt-writing help. Do not use for ordinary gallery interiors where the painting itself is incidental.
---

# Museum Painting Generator

Turn a short creative direction into one coherent painting, then photograph it as a real museum object. Use the built-in image-generation tool unless the user explicitly requests another supported route.

If no image tool is available, write the finished production prompt instead, say plainly that no image was made, and stop.

## Interpret the request

Identify the smallest useful set of inputs from the user's wording:

- **subject:** what the painting depicts;
- **source work:** an artwork being reinterpreted, if any;
- **interpretive lens:** artist, movement, medium, period, mood, or formal language;
- **presentation changes:** framing, room, light, camera distance, aspect ratio, or whether the user wants the painting alone.

Name only artists whose work is old enough to be free to reuse. For a living or recent artist, describe the qualities of the painting instead of the name, and never reproduce an existing work that is still protected.

Accept any combination. If the user gives only an idea, make an original painting. If they give a source work and another artist or style, preserve the source's recognizable subject while rebuilding its composition, scale, color, brushwork, and emotional logic through that lens. The result must feel like one intentional painting, never a collage or a mechanical style overlay.

Resolve minor speech-to-text ambiguity conservatively from art context. Ask only when two plausible interpretations would produce materially different subjects. Do not make the user write a production prompt.

## Default visual identity

Unless the user specifies otherwise, create:

- one large rectangular painting, fully visible and centered;
- a very thin matte-white museum frame or border;
- a smooth white wall in a quiet contemporary gallery;
- a close, nearly frontal camera view with only faint natural perspective;
- the artwork occupying about 85 to 90 percent of the image;
- soft lateral daylight from an unseen window;
- luminous but believable color, open shadows, and gentle highlight rolloff;
- sharp focus across the artwork, subtle film grain, canvas weave, pigment variation, and restrained optical artifacts.

No people, label, plaque, ropes, signature, watermark, ornate frame, distracting furniture, dramatic perspective, or glare obscuring the art unless requested.

Read [references/prompt-pattern.md](references/prompt-pattern.md) before generating. It contains the reusable prompt structure and material rules.

## Generate and refine

1. Write a production prompt from the user's idea. Preserve their requested subject and atmosphere exactly; add only details that improve visual coherence or realism.
2. Make the painting description specific about composition, scale, palette, marks, surface, and emotional temperature. Describe observable visual properties rather than relying only on an artist's name.
3. Generate one strong image by default. Create variants only when requested or when the first result has a fundamental composition failure.
4. Inspect the rendered image itself. A successful result must show the entire painting and border, keep the painting centered, retain the requested subject, present believable paint and canvas, and look like a real photograph of a physical object.
5. Repair or regenerate when flowers, faces, hands, architecture, frames, perspective, repeated motifs, paint texture, or lighting look synthetic. Do not deliver malformed imagery as an acceptable stylistic choice.
6. For a local reference image, view it before using it. In edits, preserve the established painting, framing, camera, and lighting unless the user asks to change them.
7. Save the selected final image to the current workspace when it is a deliverable, using a descriptive non-overwriting filename. Report the saved path and a concise summary of the final prompt direction.

## Quality bar

Prefer quiet optical realism over theatrical staging. Grain, halation, dust, reflection, and lens character must be faint and physically plausible. Keep the white wall and white border distinguishable through material, edge, and shadow rather than exaggerated contrast. The artwork may be expressive; the photograph around it should remain natural.

Avoid generic floral fantasy, cloned motifs, melted brushwork, plastic canvas, fake CGI galleries, HDR halos, excessive sharpness, heavy bokeh, cinematic orange-teal grading, unnecessary objects, pseudo-text, and arbitrary decorative effects.
