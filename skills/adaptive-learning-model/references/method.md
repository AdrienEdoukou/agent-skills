# Model Selection and Construction Method

This is the detailed method behind the skill. Read it when a subject is broad, dense, or structurally ambiguous.

## Learning target

Determine what the learner should be able to see or reason about after the answer: sequence, duration, coexistence, scale, hierarchy, geography, causation, influence, process, classification, or operating conditions.

Choose an appropriate resolution. A broad civilization may require eras and representative rulers; one ruler requires a narrower span with enough surrounding history to explain the reign.

## Coverage contract

Resolve the requested unit before selecting a model. A plural class of people, objects, places, works, stages, or events usually asks for its members to remain inspectable. Preserve that unit unless the user explicitly asks for examples, highlights, or a summary.

Use this order when both detail and synthesis are useful:

1. orientation and declared scope;
2. primary model with the requested units visible;
3. contextual profiles of those units;
4. major relationships, mechanisms, or transformations;
5. especially consequential units;
6. compact synthesis.

Later layers compress and interpret the earlier ones; they do not substitute for them. Organizational categories may label, group, or visually encode members, but must not replace them. If the full set is too dense, retain a complete overview and add aligned zoom panels or sections. State exclusions, disputed membership, and the rule used to define completeness.

## Relationship diagnosis

| Dominant relationship | Primary model | Useful complement |
|---|---|---|
| Time, duration, overlap | Timeline or era bands | Profiles, causal chain |
| Territory, regions, flows | Spatial layers or regional table | Timeline, comparison |
| Authority, ownership, roles | Hierarchy or ecosystem | Network, process |
| Categories, schools, types | Taxonomy or family tree | Comparison matrix |
| Mechanism or lifecycle | Process or flow | Inputs and constraints |
| Transformation | Causal chain | Before/after matrix |
| Competition or alternatives | Comparison matrix | Timeline, ecosystem |
| Influence or dependence | Network | Profiles, chronology |
| Orders of magnitude | Scale ladder | Familiar comparisons |

Combine models only when each answers a distinct learning need. Prefer successive small views over one overloaded diagram.

## Model patterns

### Compact modular chronology

When chronology materially explains a subject, use a compact monospaced scale whose geometry remains readable in the conversation viewport. Do not depend on a word-wrap control, require a full-width master band, or use solid `█` characters as the principal fill.

Use these invariants:

1. Choose one explicit scale for the whole panel. Each monospaced character cell represents the same amount of time within that panel.
2. Prefer a graduated reference line made from `│` and light modular `·` characters. Put every date tick directly above its corresponding `│`.
3. Keep a fixed-width label gutter to the left of parallel lanes. Begin every lane at the same timeline origin after that gutter.
4. Map every start and end to the shared scale before drawing the lane. The visible length must come from the dates, never from a decorative length chosen by eye.
5. Use `●` for exact or deliberately rounded endpoints and `─` for the thin span between them. A thin line is as modular as a dotted line when both occupy the same calculated character cells.
6. For an isolated period, attach the dates directly to the endpoints, as in `1929 ●────────● 1933`, but still calculate the number of cells from a declared scale whenever the line implies proportion.
7. Place simultaneous entities on separate aligned lanes. Preserve interruptions, co-rule, contested control, territorial division, and gradual transitions with labeled gaps or segments.
8. Keep panels comfortably narrower than the available viewport. Prefer several aligned zoom panels, a compact table, or a vertical chronology over a line likely to wrap.
9. If rounding changes a visible boundary, label the scale or boundary as approximate. If a short duration cannot be shown honestly, use a single event marker plus its written duration instead of artificially enlarging it.
10. When the requested unit is an individual entity with a duration, give every in-scope entity its own labeled lane. Periods, families, or phases may organize those entities but cannot replace them.
11. Visually inspect date ticks, endpoints, and lane lengths before presenting the model. If exact alignment cannot be verified, fall back to a table or vertical chronology.

Default shared-scale grammar, combining annual graduation with light modular points:

```text
             1929  1930  1931  1932  1933
             │·····│·····│·····│·····│
Mass party   ●───────────────────────●
```

The five tick markers above occupy the same columns as the five dates. The lane endpoints occupy the first and last tick columns. For a denser scale, label only selected ticks while preserving the constant cell-to-time ratio.

Compact isolated-period grammar:

```text
MASS PARTY
1929 ●──────────────────● 1933
```

Use this only when direct endpoint readability matters more than comparison across lanes. If several periods must be compared, return to the shared graduated scale.

Vertical fallback:

```text
1929 ●  Beginning
     │
1930 ○
     │
1931 ○
     │
1932 ○
     │
1933 ●  Ending
```

The vertical form is preferred when a horizontal model would wrap or when annotations at each step matter more than simultaneous overlap.

### Detailed historical period blocks

For a broad or detailed historical lesson, the chronology is an orientation device, not the course itself. Divide the explanation into meaningful periods defined by changes in institutions, power, conflict, material conditions, ideas, or lived experience. Do not divide time into equal slices merely for visual symmetry.

Give every major period a dated heading and a substantial set of compact bullet points. Select the dimensions that matter, but normally make the following inspectable:

- the inherited situation and what was still unresolved;
- institutions, authority, and practical limits on power;
- important people, organizations, and social groups;
- economic and material conditions;
- dominant ideas, assumptions, fears, incentives, and propaganda;
- major events in chronological order, with dates where useful;
- ordinary life and differences between groups, without inventing atmosphere;
- conflicts, exclusions, resistance, and perspectives omitted by elite narratives;
- the decisive turning point or accumulation of pressures;
- immediate results, longer consequences, and the transition to the next period.

Use enough bullet points to make periods genuinely distinguishable. Keep facts connected inside each block rather than producing a disconnected inventory. After the period blocks, explain cross-period mechanisms and synthesize only what has already been covered.

### Parallel timeline

Use aligned lanes when developments coexist or influence one another. Limit lanes to those needed for the comparison.

### Hierarchy or ecosystem

Separate formal authority from practical influence. Use arrows only when their meaning is stated, such as funds, control, dependency, distribution, or influence.

### Spatial model

When an actual map is unnecessary, organize by region, boundary, corridor, center and periphery, or upstream/downstream flow. Do not imply exact geometry through ASCII art.

When the user requests an existing map, optimize for learning value per unit of effort. A clear static overview from a credible source is sufficient. An existing animated map is welcome but optional when it materially clarifies territorial evolution, movement, sequence, or another dynamic relationship. Do not search extensively merely to obtain animation. Prefer a local copy of a direct PNG or JPEG for static display, or a direct GIF or animated WebP for animation. SVG preserves vector detail, but renderer support can vary; convert it to PNG only as a quick fallback when suitable conversion tooling is already available. Validate and visually inspect the local file; for animation, inspect representative frames. Stop after one failed visual and one credible fallback, then continue with the text model and source link.

### Taxonomy

State the classification rule. Distinguish scientific, legal, commercial, historical, and informal categories.

### Process

Show inputs, transformations, outputs, feedback, bottlenecks, and failure points. Distinguish an idealized process from common real-world variation.

### Comparison matrix

Choose dimensions that explain meaningful differences. Do not fill cells merely for symmetry.

### Network

Keep only decisive nodes and named relationship types. Explain dense clusters in prose rather than drawing an unreadable web.

### Scale ladder

Use intuitive reference points while preserving units and uncertainty. Avoid comparisons that create a larger misconception than the number they explain.

## Contextual profiles

Select dimensions according to the domain:

- dates and effective duration;
- achievements, functions, or contributions;
- what the entity is chiefly known for;
- formal power, practical influence, and limits;
- political, institutional, economic, social, or material conditions;
- relevant scientific, technological, artistic, or commercial developments;
- geographic reach;
- lasting consequences;
- failures, controversies, displacement, or decline;
- contextual color needed to understand what these facts meant at the time.

For people, do not confuse reputation with demonstrated impact. For rulers, distinguish title from effective control. For inventions, distinguish conception, demonstration, viability, scaling, regulation, and adoption. For firms, distinguish ownership, distribution, brand, market power, and cultural influence.

Profile every requested in-scope unit when completeness is part of the request or naturally implied by an identifiable collection. Keep profiles compact and vary their dimensions when relevance differs. Contextual color belongs at unit level as well as system level: show the inherited situation, prevailing assumptions, practical constraints, actions, relationships, results, ending, and legacy that make that particular unit intelligible.

## Connections and turning points

Connect entities with explicit relationship language: enabled, constrained, financed, inherited, competed with, reacted against, displaced, regulated, transmitted, or depended on.

A turning point should answer:

1. What was the previous equilibrium?
2. What pressure or event disrupted it?
3. What became possible or impossible afterward?
4. Which effects were immediate, and which emerged later?

The zeitgeist or operating environment should explain what actors regarded as plausible and what constraints they faced. Do not retrofit later knowledge into their decisions.

## Evidence and uncertainty

Use unobtrusive labels when useful:

- `Established:` directly supported and broadly accepted.
- `Approximate:` boundary or quantity is reconstructed or rounded.
- `Interpretation:` explanatory reading supported by evidence.
- `Disputed:` credible alternatives materially affect the model.
- `Inference:` conclusion drawn from stated evidence.
- `Simplified:` a deliberately compressed representation.

Do not label every sentence. Apply labels where uncertainty could change the learner's conclusion.

For current or unstable topics, verify facts at answer time. Place citations close to supported claims. Separate description from interpretation when the difference matters.

## Quality check

Before answering, verify:

- The visual form matches the dominant relationship.
- The requested unit and granularity are preserved.
- Coverage precedes interpretation, and synthesis does not replace missing units.
- Categories organize their members rather than standing in for them.
- Dates, spans, overlap, hierarchy, or causality can be inspected rather than inferred from a list.
- A chronology uses a shared constant scale, light graduated characters, a fixed label gutter, and endpoints calculated from dates rather than chosen by eye.
- The panel fits the viewport without relying on a word-wrap setting; a table or vertical chronology replaces any unreliable horizontal layout.
- Broad historical lessons distinguish meaningful periods and give each one substantial structured coverage before cross-period synthesis.
- Contextual color is grounded in evidence.
- Key entities are connected, not isolated.
- Individuals are balanced with institutions, groups, material forces, infrastructure, and externalities where relevant.
- Scale and effective influence are intelligible.
- Uncertainty is visible without overwhelming the explanation.
- Any materially narrow geographic, social, or institutional perspective is disclosed.
- Literal color and notation are accessible and explained.
- An existing static or animated online image being displayed was handled with a bounded search, downloaded locally when possible, validated, visually inspected, embedded through its absolute local path, and given concise attribution; representative frames were checked for animation and no more than one fallback was attempted.
- The answer fits the requested depth.
- The completeness scope, exclusions, and disputed membership are stated when material.
- No richer artifact was created without explicit permission.
