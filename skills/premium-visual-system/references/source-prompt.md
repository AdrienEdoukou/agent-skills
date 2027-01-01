# Canonical source prompt

Use this as a construction pattern, not as text to paste blindly. Preserve the `PERSISTENT VISUAL DNA` block across a series and rewrite the `SUBJECT LAYER` precisely for each image.

```text
Create a publication-grade educational image for [DESTINATION AND ASPECT RATIO].

COMMUNICATION GOAL
The viewer should understand within about three seconds that: [ONE-SENTENCE TAKEAWAY].
Audience: [AUDIENCE].

PERSISTENT VISUAL DNA
A warm neutral paper field, near-black neo-grotesk typography, disciplined editorial grid, large margins, controlled negative space, exact alignment, restrained mineral-red accent, neutral gray structural marks, clean technical illustration, credible proportions, and calm museum-quality information design. Strong hierarchy, minimal decoration, no default cards, no arbitrary gradients, no glow, no neon, no glass effects, no cinematic haze, no stock-image composition, and no fake futuristic interface. Every element has an informational purpose.

SUBJECT LAYER
Subject: [SUBJECT].
Primary visual: [EXACT OBJECTS OR MECHANISM].
Composition: [HERO FACT / PROCESS / COMPARISON / SYSTEM / TIMELINE / FIELD GUIDE].
Reading order: [CLEAR SEQUENCE].
Meaningful accent usage: [WHAT THE ACCENT ENCODES].
Scale treatment: [TO SCALE / APPROXIMATELY TO SCALE / SCHEMATIC / NOT TO SCALE].

EXACT COPY
Title: "[TITLE]"
Labels: "[LABEL 1]"; "[LABEL 2]"; "[LABEL 3]"
Supporting line: "[OPTIONAL SHORT LINE]"
Render every word exactly as written. Do not add invented text, numbers, symbols, citations, logos, or interface elements.

RENDERING
[TECHNICAL ILLUSTRATION / NEUTRAL STUDIO REALISM / DOCUMENTATION MICROGRAPH / CONTROLLED MIXED MEDIA]. Keep edges sharp, materials plausible, perspective coherent, and contrast restrained. Use minimal depth-of-field. If this belongs to a series, preserve the same typography, grid, margins, density, annotation style, lighting, projection, and recurring series marker as the references.

FINAL EXCLUSIONS
[REQUEST-SPECIFIC MUST-AVOID ITEMS]. No malformed type, duplicated labels, clipped text, distorted anatomy or machinery, inconsistent shadows, unexplained ornament, or image-generation residue.
```

## Prompt decisions

- Describe the communication goal before visual detail.
- Name exact objects and relationships. Do not ask for a vague "beautiful infographic."
- State one composition family and one reading order.
- Quote all required text. Remove copy that the image does not need.
- Describe what semantic color encodes; never ask for "colorful."
- State the scale mode explicitly for technical subjects.
- For a series, repeat invariants verbatim and change only the subject layer.
- Do not name living artists or request literal imitation of a brand. Translate references into observable design properties.

## Reference-image continuation

When a user supplies an earlier image, inspect it before prompting. Extract only repeatable properties:

- aspect ratio and safe area;
- background, ink, and accent behavior;
- type hierarchy and title position;
- grid, margins, density, and recurring markers;
- illustration or photographic treatment;
- camera, projection, lighting, and material behavior;
- annotation geometry.

Add those properties to the persistent block. Preserve identity without copying incidental subject matter or defects.

## Series lock

For later images in a series, include this instruction:

```text
This is another image in the same editorial series. Treat the supplied reference as a strict visual-system reference. Preserve its canvas ratio, safe margins, background and ink colors, title location, type character, spacing rhythm, stroke language, annotation style, visual density, projection, lighting, and recurring marker. Change only the subject-specific content described below.
```
