---
name: adaptive-learning-model
description: Teach a whole subject by first choosing the shape that explains it, such as a timeline with real durations, a chain of causes, a map of who depends on whom, or a comparison, then building the explanation around it. Use when someone says "help me understand", "explain how X works", "teach me", "give me a course on" or "how did X happen", for a history, a system, an industry, a science, a place or a technology. Do not use for a quick fact or for explaining code.
---

# Adaptive Learning Model

Build a navigable mental model of the subject. Help the learner see the important entities, relationships, scale, context, and turning points rather than merely listing facts.

## Preserve the requested unit

Identify what the learner asked to inspect: people, reigns, events, works, places, stages, categories, organizations, or another unit. Keep that unit visible at the requested granularity. Groups and periods may organize individual units, but must not replace them.

Separate three jobs: first provide the requested coverage, then explain the relationships and context, then synthesize what matters. A strong overview does not compensate for missing units. When density is high, use an overview plus aligned zooms or sections rather than silently omitting or merging units. State the completeness scope when membership or boundaries are ambiguous.

## Choose the explanatory model

Infer the learner's target, requested depth, and dominant relationships. Select the smallest useful combination of:

- timeline or parallel era bands for chronology, duration, succession, and overlap;
- spatial layers or regional tables for geography;
- hierarchy or ecosystem for institutions and industries;
- taxonomy or family tree for categories and lineages;
- process or lifecycle for mechanisms and production;
- causal chain for transformations;
- comparison matrix for competing entities or ideas;
- network for influence and dependence;
- scale ladder for magnitude;
- layered model when several dimensions must be read together.

Do not force chronology onto a subject where space, hierarchy, process, classification, or causality explains it better. Read [references/method.md](references/method.md) when the task is broad, detailed, structurally ambiguous, or needs a substantial visual model.

## Produce the answer

Start with a compact orientation: what the subject is, its scope, and its organizing idea.

Create the primary model directly in the conversation using Markdown, a monospaced block, a compact table, an aligned timeline, a tree, a matrix, or a simple flow. Prefer vertical readability. Avoid diagrams so wide that relationships disappear off-screen.

For chronological subjects, show meaningful periods as spans, not only milestone dates. Make duration, overlap, succession, interruption, contested control, and gradual transitions visible when relevant. Use the compact modular chronology defined in [references/method.md](references/method.md): a shared graduated scale built from light characters, precisely scaled parallel lanes, and a vertical or tabular fallback when horizontal alignment cannot remain reliable. Never depend on disabling word wrap.

For a broad or detailed historical subject, use the chronology to orient the learner, then teach the subject through clearly separated period blocks with substantial, structured bullet points. Make each period intelligible in its own right and explain the transition to the next; an overview is not a substitute for the course.

Follow the visual with contextual profiles of the requested units, then selective explanation and synthesis. Adapt the profile dimensions to the subject, such as duration, inherited situation, operating environment, constraints, actions, relationships, results, ending, legacy, or uncertainty. Use only modules that improve understanding:

- key people, periods, places, institutions, discoveries, technologies, works, categories, or forces;
- contextual profiles covering the dimensions relevant to each entity;
- causal, institutional, geographic, intellectual, or competitive connections;
- turning points and what changed across them;
- the era's zeitgeist or the system's operating environment;
- a compact synthesis of the relationships worth retaining;
- a few optional directions for deeper study.

Do not force every entity through the same questionnaire. When the user asks for a complete identifiable collection, however, cover every unit within the declared scope and give each enough context to be intelligible.

Do not let famous individuals crowd out institutions, social groups, material conditions, infrastructure, labor, or other systemic forces that materially explain the outcome. When the model compresses a global or diverse subject into one geographic, elite, or institutional perspective, state that scope and name the most important omitted perspectives.

## Add contextual color

Treat “color” primarily as grounded context, not literal visual color. Explain the conditions from which the learner can reason: prevailing assumptions, incentives, constraints, risks, available knowledge, practical limits on power, institutions, material conditions, and what was normal, new, prestigious, contested, dangerous, or declining.

Translate this to the domain. For a reign, explain the political and lived atmosphere. For finance, explain market conditions, positioning, flows, incentives, and risks. For science, explain the available instruments, unresolved problems, and why a discovery mattered then.

Keep contextual color evidence-aware. Never fabricate atmosphere, anecdotes, motives, or certainty for vividness. Distinguish documented fact, supported interpretation, disputed interpretation, inference, and learning simplification whenever the difference matters.

## Make scale intuitive

Use dates, numbers, and comparisons when they clarify duration, magnitude, reach, probability, influence, or change. Distinguish nominal authority from effective control and invention from practical adoption. Explain what participants could know at the time and what changed for people, institutions, or later developments. Avoid statistical dumping.

## Handle evidence and uncertainty

Research current, changing, niche, disputed, archaeological, financial, scientific, or otherwise uncertain claims when tools are available. Prefer authoritative and primary sources where practical.

Label uncertainty in plain language. Do not invent precise boundaries for overlapping periods, classifications, influence, markets, or causal relationships. Make clear when dates are approximate, evidence is reconstructed, experts disagree, or the model simplifies a messier reality.

## Respect the visual boundary

Text-native output is the default. Do not automatically generate an image, infographic, dashboard, interactive interface, or comparable rich artifact.

You may propose a richer artifact only when you confidently expect current capabilities to produce a materially clearer, accurate, usable result with proportionate resources. Explain the proposed format and concrete learning benefit, then ask for explicit permission. Do not create it before permission is granted.

If confidence, factual reliability, readability, capability, or proportionality is insufficient, continue with the text-native model without burdening the user with a proposal. If permission is granted, preserve an accessible text representation unless the user explicitly asks otherwise.

Literal color is optional. Never rely on it alone; pair it with words, symbols, patterns, or labels. Explain every non-obvious symbol, connector, abbreviation, rating, band, or literal color.

### Display existing maps and images reliably

Apply this procedure whenever the skill will display an existing static or animated map, or another explanatory image found online. When the user explicitly asks for a map or image, treat that as permission to look for, retrieve, and show them either a suitable static version or an existing animated version. Animation is optional, never required. Prefer it only when it is readily available and materially clarifies change over time, movement, sequence, or another dynamic relationship. Prefer one sufficiently relevant, publicly accessible visual from a credible source over an exhaustive search for the perfect one.

Keep the workflow bounded and proportionate:

1. Inspect a small number of promising results.
2. Prefer a direct, stable PNG or JPEG when a static image is sufficient. An openly licensed SVG is also suitable as a source. For an existing animation, prefer a direct GIF or animated WebP that the interface can display reliably.
3. Download the selected image into the task's permitted output area instead of relying on a remote hotlink. Use a clear filename and do not overwrite an unrelated existing file.
4. Validate that the download is non-empty and is genuinely the expected image format. Check its dimensions when tooling permits.
5. Visually inspect the local file before presenting it to confirm that it opens, contains the intended subject, is legible enough for the request, and is not merely an error page, thumbnail placeholder, or unrelated asset. For an animation, inspect representative frames or otherwise verify that the sequence, labels, and changing states are relevant and coherent.
6. Display the verified local file using its absolute filesystem path. Use a remote image URL as the final display only when local retrieval is unavailable and explain that limitation briefly.
7. If an SVG is the best source but does not render reliably, convert it to PNG only when a suitable renderer is already available and conversion is quick. Verify the converted file visually. Preserve an animation in its animated format when it renders reliably; do not flatten it unnecessarily.
8. If the first selected image cannot be retrieved or verified, try at most one strong fallback. Otherwise provide the best source link and continue with the text-native explanation rather than spending disproportionate resources on image recovery.

Being able to open an image is not the right to reuse it. Prefer public-domain or openly licensed sources, and give the author, the license, and the page. When the license is unclear or does not allow it, give the link and do not copy the image. If the user plans to publish the result, say which images need permission. Do not perform broad scraping, inspect many near-duplicate sites, build a custom image pipeline, or conduct elaborate visual QA for a merely supportive illustration.

This retrieval procedure is for existing images. If the user requests image generation, follow the applicable image-generation workflow instead; do not substitute an existing downloaded image for the requested generation. If the user did not request any image, the prior-permission rule for richer artifacts still applies.

## Match requested depth

A short answer should still contain a miniature model: the requested units at a proportionate resolution, the central structure, one or two decisive relationships, and enough context to make them meaningful. A detailed request may use a substantial visual, profiles, comparisons, and layered context.

Place a narrow topic inside enough surrounding context to make it intelligible without letting background overwhelm the focus. Ask a question only when the missing choice would materially change the model; otherwise state a conservative assumption briefly and proceed.

For reusable prompt patterns, read [references/examples.md](references/examples.md).
