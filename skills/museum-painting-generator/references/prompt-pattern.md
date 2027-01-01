# Prompt pattern

Use this structure as a decision aid. Omit empty fields and rewrite it around the user's actual request.

```text
Use case: photorealistic-natural
Asset type: fine-art editorial photograph

Creative premise: [original painting idea OR source artwork reinterpreted through a named visual language]

Painting: [subject, composition, dominant forms, spatial organization, palette, brushwork, medium, canvas surface, emotional temperature]. Make it one coherent original artwork. Preserve [recognizable source elements] while changing [formal choices required by the interpretation].

Museum presentation: One large rectangular painting, fully visible and centered, in a thin matte-white frame on a smooth white contemporary-gallery wall. Camera very close and nearly frontal. Painting occupies about 85 to 90 percent of the image. Only a small breathing margin of wall remains.

Light and camera: Quiet natural daylight from an unseen side window, luminous color, open shadows, controlled highlights, faint edge reflection if helpful, sharp focus across the painting, realistic canvas and impasto, subtle analog grain, restrained halation or dust, natural white balance, mild lens character.

Constraints: [user invariants]. No people, plaque, text, signature, watermark, ornate frame, cropped corners, obscuring glare, dramatic angle, or distracting architecture unless requested.

Avoid: collage logic, generic AI fantasy, repeated cloned forms, malformed subject matter, melted paint, plastic texture, fake gallery CGI, HDR halos, extreme bokeh, oversaturation, cinematic color grading, or invented objects.
```

## Translation rules

When combining an existing artwork with another artist or movement, separate the two roles:

- The **source** contributes the subject, motif, or narrative anchor.
- The **interpretive lens** contributes scale, geometry, palette behavior, mark-making, spatial compression, and emotional tone.

Do not merely copy the source and recolor it. Do not mix visibly incompatible fragments. Recompose the work so the interpretation governs the whole canvas.

When the user provides only a style, extract concrete properties such as edge quality, shape simplification, brush size, paint thickness, color relationships, depth, rhythm, and negative space. Use those properties consistently across the image.

## Material cues

Keep physical evidence restrained but legible:

- canvas weave visible only at close inspection;
- irregular pigment density and hand-painted edges;
- impasto catching side light without looking sculpted from plastic;
- a thin real frame with believable joints and contact shadow;
- a matte wall with slight tonal variation;
- no perfectly sterile computer-rendered surfaces.
