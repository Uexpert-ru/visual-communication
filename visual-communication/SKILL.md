---
name: visual-communication
description: Select, create, adapt, or review data visualizations and explanatory graphics for documents, lectures, books, presentations, and videos. Choose charts, highlighted tables, diagrams, maps, factoids, or illustrations from the audience's task; apply a verified style and inspect the rendered result. For whole materials, run agent mode with plan/pilot approval, assembly and review. Use alongside the destination-format skill. Not for general product UI design or decorative image requests without an information-communication task.
metadata:
  version: "0.10.2-public"
---

# Visual communication

Make the reader understand the intended information accurately in its actual destination. A visual is useful when it improves comparison, explanation, orientation, recall, or a decision. A short sentence or an exact-value table can be the best result.

## Choose the scope

For one graphic, adaptation or minor correction, use the direct workflow below. For a whole document, chapter, longread, deck or other multi-part transformation—or an explicit request for agent mode—read [agent-workflow.md](references/agent-workflow.md). Run that process in the current project chat using the available tools, the same unified principle base and a task-local state directory. Use [agent_state.py](scripts/agent_state.py) to check version-bound approvals and resume stages. A separate development project is optional; do not require moving the user's material there or starting another chat. The helper does not independently authenticate consent or enforce a sandbox.

## Select the active knowledge and style pack

Read [personal-pack.md](references/personal-pack.md) when a user supplies books, styles or a configuration, or when `VISUAL_COMMUNICATION_CONFIG` is set. Use the configured complete unified principle revision and its derived index as the single active base. Otherwise use the bundled 78 principles. Report a broken configuration; do not silently claim the private pack was loaded. Personal style references take precedence over neutral guidance when applicable. Do not load all books or all styles for every task.

## Establish the job

Infer from the request and supplied artifact: audience, question/action, evidence and its limits, destination and final size, whether a speaker is present, editable-output needs, and relevant style reference. Ask only for a material missing fact. Work with the actual dataset or source content; do not infer research findings from a brief, filename, or attractive precedent.

Keep three distinctions visible in your decisions:

- measured evidence, illustrative/composite examples, and hypotheses;
- creation from scratch, reformatting the same information, and adapting the explanation to another audience or setting;
- the organization’s brand, an individual course’s art direction, and a proposed style awaiting confirmation.

For source-backed reasoning, search the single unified principle base using the local helper; read only the relevant entries in [unified-principles.md](references/unified-principles.md). Conditions and verification status belong to each principle. Do not load the entire corpus for every task.

## Coordinate substantial transformations with the owner

For a substantial document transformation, agree the task and material editing boundaries, then present the visual plan in source context before image production. After plan approval, create and embed a small representative pilot (normally 2–3 visuals); obtain approval of the style and quality before producing the full series. An explicit user instruction may combine or waive stages. Reuse existing approvals; do not ask for routine decisions within the agreed plan. Silence is not approval.

Complete internal content and rendered-layout checks before owner review. Material changes to the agreed meaning, style or scope require renewed agreement; routine corrections do not. Distinguish plan approval, pilot approval, internal verification, owner acceptance and authorization to publish or replace the original. Keep source versions and resumable task state. These gates apply to substantial transformations, not an already authorized single graphic or minor fix.

## Turn retrieved principles into a design decision

When a choice needs support, search separately for the reader's task and the medium rather than submitting the entire request as one query. Resolve `scripts/knowledge.py` from this skill's location. Examples: `категории столбики` for comparing amounts, `живой слайд самостоятельный документ` for lecture adaptation, and `карта абсолютные числа плотность` for map encoding. These are query examples, not a second rule catalogue.

Read the full relevant V entry with `get`, including conditions, error examples and verification status. Exact, translated and approximate Russian-prefix matching are lexical retrieval methods. An any-term fallback is a lead to inspect, not evidence that every result applies. Rephrase a broad result before loading more of the corpus.

Connect the selected rule to a concrete choice: representation, baseline, category order, annotation, text load or staging. For a non-obvious choice, retain a short rationale and the decisive V IDs in working/review notes. The audience-facing artifact uses meaningful labels and source attribution; internal V IDs belong there only when requested. A routine edit already determined by an accepted template does not need a ritual search.

Resolve apparent conflicts through conditions and setting. Rich self-paced detail (V051) and reduced live-slide text (V067) serve different situations. Check facts against the actual task data independently of book recommendations; never manufacture a denominator, interval, research finding or missing-data value to satisfy a design rule. Search failure is not proof of absence and does not make NotebookLM a prerequisite.

## Explanatory illustrations are part of visualization

Treat explanatory illustrations, annotated scenes, object/mechanism drawings and short comics as core options alongside charts and diagrams. They may explain a qualitative idea without measured data. For an illustration or an illustrated longread, read [illustration-prompts.md](references/illustration-prompts.md) and compose its semantic brief, replaceable style prompt and production constraints. A picture's palette does not replace an explanation.

For substantial multi-section material, check visual opportunities throughout the text, including stories and examples, and inspect valuable omissions as well as selected forms. If the owner supplies a visual reference/minimum, inventory meaningful illustrations and graphics and meet that scope; do not deliver a small sample as the requested full treatment. Remove obsolete visual directions and duplicate old diagram transcripts from the reading flow while preserving substantive information and a source copy.

## Select the explanation format and its visual encodings

For a new visualization or a material redesign, read [visual-selection.md](references/visual-selection.md). It is an operational menu and construction checks, not another principle base. Select first the communication format (a single element, a composed infographic, a sequence, or an exploratory/monitoring view), then the visual encodings inside it. A graph, factoid and infographic are not mutually exclusive alternatives at the same level: an infographic may contain both of the others.

Search across the relevant families: text/tables; factoids and metric context; quantitative charts; maps and spatial drawings; process, dependency, hierarchy and relationship diagrams; explanatory/annotated illustrations; qualitative evidence; composite layouts; staged, animated and interactive representations. The menu is extensible. Do not equate its examples with every possible visualization or present every option to the owner.

Use the reader's question, evidence structure and medium to shortlist plausible families. Where the choice matters, compare the strongest alternatives, including text or a table, and reject those requiring missing data, unsupported relationships, unreadable detail or unavailable interaction. Preserve a specified suitable form; explain a material mismatch rather than silently changing the task. Select the least complicated form that preserves the necessary meaning and useful detail, not automatically the simplest-looking chart.

Turn the choice into a small task-specific construction brief: intended takeaway/action, actual source and uncertainty, form and encoding, scale/order/labels/legend, required context, medium/sequence/interaction, style and editable output. Infer known details; this is a working specification, not a mandatory questionnaire or an audience-facing technical panel. Use the relevant V principles and production skill, construct the visual, then inspect the real output with the form-specific checks in the reference. If a form outside the menu fits better, verify its conventions from a credible source and extend the same process; do not fall back to bars just because they are easy to produce.

Do not manufacture numbers from qualitative claims, normalize without a real denominator, treat unknown as zero, or imply causal/geographic/temporal structure that is not supported. For a print destination, an interactive chart must have a usable static explanation. A proposal, sketch or storyboard is not a finished rendered artifact. A routine edit in an accepted template need not repeat this whole selection process.

## Route to an available production capability

Use the existing target format's skill and native objects where they support the result. Inspect the currently available tool/skill version before execution; a historical route is not proof of present availability.

- Native Google Docs/Sheets/Slides: the matching Google Drive skill. Local DOCX/PDF/PPTX/XLSX: documents, pdf, presentations, spreadsheets as applicable.
- In-conversation explanation: visualize, when the user benefits from inspecting it in the conversation. For a static labeled structure, Mermaid may suffice. Inline interactive rendering does not automatically produce a reusable file.
- Figma: the applicable Figma skill before its tool. Do not create a Figma destination unless requested or otherwise authorized.
- Exact charts/tables/diagrams: native shapes/charts or reproducible vector/plotting output. Generated raster imagery can illustrate a concept or provide texture, but must not fabricate data, research results, real evidence or precise labels.
- Illustrations: imagegen when raster assets materially help, after loading its current skill; keep quantitative marks and exact labels controlled. Respect project-specific generator requirements.
- Video: choose the visual and stage sequence first; then use an actually available video-production workflow. Do not claim a storyboard or static frame is a rendered video.

Respect any applicable project-specific production workflow and approved template.

## Apply a style without changing evidence

Use Ю-эксперт by default, unless overridden by an explicit user choice, the active pack’s `default_style`, or an accepted project template. This default never adds a promotional watermark or implies corporate authorship of the user’s artifact.

Read [styles.md](references/styles.md) for neutral styling and user-supplied brand references. An attached/accepted reference has priority over a draft suggestion. Unsupported brand tokens remain unverified; use a clearly identified neutral draft if needed and request the missing reference for branded completion. Do not label an invented palette as official.

Use type, spacing, hierarchy, line weight, annotation and image treatment—not only a palette. Keep category mappings stable throughout the artifact. A brand palette cannot force unreadable text or a misleading quantitative scale.

For generated or edited illustrations, apply the anatomy, object-contact and bounded local-repair checks in [illustration-prompts.md](references/illustration-prompts.md#inspect-and-repair-an-illustration). Layout QA alone does not establish illustration quality.

## Inspect and deliver

1. Recheck values and claims against the source, including denominators, dates, missingness, exclusions, units and transformations. Preserve the limits of small or qualitative samples.
2. Test whether the rendered form actually makes the intended relationship perceptible. For a path, trace the transitions and stops; a grid of numbered cards may list events while hiding the route. Use an appropriate connected path, journey view or sequence when following movement is the task. Do not prescribe a route when the real task is comparison or exact lookup. Then inspect the actual rendering at destination size: title/caption placement, labels, clipping, chart geometry, panel comparison, meaningful emphasis, color-independent interpretation and legibility. A successful export is not visual QA.
3. For live teaching/video, check the intended sequence and what the audience must read while listening. For scrolling views, keep decoding information near the relevant marks. For print, check the actual page/column scale and grayscale if relevant.
4. Deliver the requested artifact, with editable/reproducible source where needed, a concise interpretation, source locator/alt text as appropriate, and material limitations. Do not bury the result under implementation detail.

Adapt verification to risk and format; do not add mandatory multi-round reviews to a simple correct graphic. If evidence, a production capability, or a brand reference is missing, complete the independent work, label the limitation precisely and ask for the needed input. Preparation, rendered QA, owner acceptance and publication are different states.

When a source font is unavailable, apply the font-substitution guidance in [styles.md](references/styles.md), record the replacement and inspect the rendered layout. A checked substitution alone does not require another approval or draft status.

## Use one unified principle base

The bundled base has78 Vxxx principles derived from all292 input positions. A configured personal pack may provide an expanded revision of that same unified base. The former27 cards and265 candidates are provenance/history, not separate rule tiers. Read [offline-knowledge.md](references/offline-knowledge.md) for local principle search. This public package contains no book pages; inspect originals supplied separately by the user. The canonical document is [unified-principles.md](references/unified-principles.md); the JSON and SQLite are generated representations of that same base.

Principle retrieval requires no NotebookLM, browser session, cloud key or embeddings service. Apply each principle with its conditions, error examples and verification status. Keep author statements, operating adaptations and unresolved evidence distinct within the entry. Traceability of all input IDs does not establish exhaustive book coverage or correct grouping of every claim. Inspect original figures when visual structure matters and verify material statistical applications.

NotebookLM can help curate updates using the unified source and original books. Changes must be incorporated into this one document and its generated index. Preserve old material only as provenance/version history; do not recreate27-card and265-candidate production tiers. The hosting model and chosen artifact-production tools may still need their own services.
