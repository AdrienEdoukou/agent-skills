# Prompt Patterns and Output Shapes

Use these as adaptable patterns, not fixed templates.

## Five-line model

> Use the adaptive-learning-model skill to explain plate tectonics in five lines. Give me the central mechanism, major boundary types, and the context needed to understand why earthquakes and volcanoes cluster.

Expected shape: one compact process chain, three categories, and one causal synthesis.

## Historical timeline

> Use the adaptive-learning-model skill to explain the transition from the Roman Republic to the early Empire. Show major spans and overlaps, then profile the decisive figures, their effective power, achievements, limitations, and the political and cultural atmosphere around them.

Expected shape: a compact graduated scale with precisely aligned period spans, followed by distinct dated period blocks with substantial bullet-point coverage, decisive figures, explicit turning points, and evidence-aware contextual color. Rome is an example, not a privileged default.

## Complete entity chronology

> Use the adaptive-learning-model skill to explain the rulers of this state. Show every ruler in the declared scope as an individual reign, including overlaps and disputed control. Then give each ruler a compact contextual profile before extracting the major transformations and the rulers most worth remembering.

Expected shape: one precisely scaled labeled lane per ruler rather than dynasty-only bands; complete scoped coverage; compact individual context; transformations and final synthesis after the detailed model. Use a shared graduated scale with a fixed label gutter. If density is high, use aligned zoom panels, a table, or a vertical chronology instead of merging rulers or allowing the panel to wrap.

## Detailed historical course

> Use the adaptive-learning-model skill to give me a detailed course on the rise of Nazism. Distinguish the major periods clearly and give me enough dated bullet points to understand the institutions, groups, economic conditions, ideas, events, lived experience, turning points, and transitions within each period.

Expected shape: one compact chronology for orientation, then substantial dated blocks for each meaningful period. The visual does not replace the course, and the final synthesis does not replace period-level coverage.

## Technological history

> Use the adaptive-learning-model skill to teach me the history of aviation. Connect inventions, engineering constraints, institutions, war, regulation, commercial adoption, and cultural impact rather than listing famous pilots.

Expected shape: technological eras plus causal layers distinguishing invention, viability, scaling, and adoption.

## Geography

> Use the adaptive-learning-model skill to help me understand France geographically. Choose a text-based spatial model and connect terrain, rivers, climate, cities, transport, agriculture, political centralization, and regional identities.

Expected shape: regional or layered organization, not a forced master timeline. Chronology appears only where it explains the present structure.

## Industry ecosystem

> Use the adaptive-learning-model skill to explain how major music labels work today. Show ownership, label groups, artists, distribution, publishing, streaming platforms, revenue flows, bargaining power, and the operating environment.

Expected shape: ecosystem, flow, and comparison views with formal ownership separated from practical influence.

## Finance with contextual color

> Use the adaptive-learning-model skill to explain this FX trade. Show the participants, flows, incentives, market regime, risks, constraints, and what the desk's action likely means. Separate observed facts from interpretation and inference.

Expected shape: a flow or causal model with market context. Do not manufacture motives or certainty.

## Rich visual proposal

When a richer artifact would materially outperform text and can be produced reliably with proportionate resources, propose it before acting:

> I can present this as an interactive layered timeline that would make the overlaps and filters substantially easier to inspect. It would require creating a separate artifact. Would you like me to create it, or should I keep the answer text-native here?

Do not generate the artifact until the user explicitly agrees.

## Existing map requested by the user

> Use the adaptive-learning-model skill to teach me about French wine regions. Find one clear existing map, display a local copy in the conversation if practical, and explain the regions underneath it. Keep the image search economical; the map only needs to support the explanation.

Expected behavior: inspect a small number of candidates, choose one sufficiently relevant source, prefer a direct raster image or locally saved copy, use a quick SVG-to-PNG conversion only if needed, and stop after one credible fallback rather than turning the request into an image-research project.
