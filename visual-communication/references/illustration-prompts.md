# Explanatory illustration briefs and series style

Use this reference when a scene, depicted action, object, cutaway, visual analogy or short comic helps the reader understand information. Explanatory illustrations are a first-class output of this skill. They are useful without numerical data. The absence of a dataset rules out unsupported statistical charts, not illustrations, maps of concepts or explanations of mechanisms.

## Separate purpose, style and production

Compose a scene-specific semantic brief, apply the selected style profile, then add destination constraints. A reusable style prompt controls visual language; it cannot select the explanation or supply missing facts. Read the actual relevant source passage first. Do not send the generator the entire longread, books, history or unrelated instructions.

Semantic brief:
- The reading task and one intended understanding.
- The concrete actors/objects and their meaningful actions or spatial relationships.
- Confirmed source facts, hypotheses and illustrative simplifications; what must not be implied.
- Why the illustration helps here, and its location/caption in the text.

Style profile:
- Medium and visual grammar: e.g. editorial line illustration, technical cutaway, isometric explanatory drawing or narrative comic. Choose the form for the explanatory job; a comic is not compulsory for every image.
- Palette and color roles; background, line weight, shading and detail level.
- Human depiction and, for repeated characters, stable visual identity and a small character/reference register.
- Typography if text is essential; approved reference images when supplied.

Production tail:
- Actual width, aspect ratio and minimum legible detail for the destination.
- Exact in-image text if essential; otherwise use editable native captions and labels.
- Evidence constraints, asset provenance, output format and requested transparency.
- Rendered checks for the explanation and its placement in the document.

## Reusable prompt template

```text
Purpose: Explain [specific idea] to [audience] in [destination].
Source facts: [only the relevant facts and their limits].
Scene: [concrete objects/actors, actions and relationships that show the idea].
The reader should see: [what the picture communicates through depiction, beyond reading a paragraph].
Status: [pedagogical illustration / observed evidence / hypothesis; do not blur these].
Style: [selected profile's medium, visual grammar, palette roles, line/detail/background treatment].
Series continuity: [approved references or character/object invariants, when relevant].
Composition and size: [reading path, focal point, required aspect ratio, final display width].
Text: [none, or exact short wording]; native document caption: [caption intent].
Do not imply: [unsupported identity, event, result, legal rule, causality or measurement].
Output: [required format/transparency and destination needs].
```

Pass a filled task-specific prompt to an actually available image workflow. For an explicitly raster illustration, use the relevant image-generation skill/tool. Use deterministic vector/native construction for exact charts, tables and diagrams when appropriate. Do not substitute generic boxes of text for the requested illustration. Do not portray generated characters, documents, interfaces or scenes as real evidence.

## Ю-эксперт illustration direction

Palette comes from the approved brand profile; this illustration direction is an operational adaptation, not a claim that the original brandbook prescribes it. Default proposal for explanatory scenes: clear professional editorial illustration, precise expressive linework, restrained detail, white or light neutral background, purple `#6E2E87` structure and orange `#E7772A` emphasis, supporting warm gray. Show recognizable purposeful actions and objects. Keep the document's tone adult and professional. A technical or spatial explanation may use a precise drawing instead; preserve shared palette and visual consistency.

The style profile is replaceable. User-selected aesthetics, an accepted project template or a private pack's style takes priority. Do not assume approval of an entire illustration genre merely from approval of brand colors. Use the actual owner's feedback on the trial to refine the direction. Do not add a logo or watermark by default.

## Review the selection and the result

For a substantial multi-section text, review opportunities across the whole material before settling on a visual plan. Consider scenes, examples and mechanisms as well as facts, structures and quantities. Check both the chosen visuals and valuable opportunities omitted from the plan. A rationale must address the particular passage; repeating generic principle IDs does not establish a good choice.

When the user supplies a reference or minimum visual density, inventory comparable content illustrations and graphics separately. Exclude navigation icons, portraits, decoration, duplicate renditions and a single picture's component cards from inflated counts. Meet the user's specified minimum and preserve meaningful coverage; do not silently replace a rich reference with a smaller pilot. Density is not permission to invent evidence or repeat filler.

In the rendered result, identify what the image conveys through an action, object, geometry, connection, hierarchy or contrast. If a proposed explanatory illustration only repeats prose inside colored rectangles, reconsider it. Tables and factoids remain valid when exact comparison or a central number is the actual task. A plot is not required for qualitative content.

Inspect series consistency, the key relation/action, source fidelity, labels and native captions, final-size legibility, and placement alongside the passage. Correct broken semantic relationships, not just clipped text. Remove obsolete directions such as 'notice the broken link' when the corresponding image is absent; replace old captions with accurate captions for the actual new visual. Preserve the substantive teaching prose and unique information when adapting the representation. Keep an exact source copy for comparison, rather than dumping old diagram transcripts underneath every new image.

## Inspect and repair an illustration

Inspect the actual asset at 100% (zoom into a suspicious detail) and at its final page/column/screen size. Keep anatomy, semantic/source, style and destination-layout checks distinct; a passed layout check does not imply the other checks passed.

- **Whole-body structure before hand detail:** inspect one character at a time. Inventory every visible hand and arm, including small shapes behind the torso, at the waist, under a folder, beside the chin or on the far side of an object. Assign each to that character's anatomical left or right (not the viewer's left/right), accounting for body rotation. Trace each shoulder → upper arm → elbow → forearm → wrist → hand. Check that the visible fragments can form one coherent body; never treat an isolated hand as valid just because it looks well drawn. For an ordinary human scene, an extra arm/hand, two same-sided hands or incompatible limb ownership is a blocking defect. A hidden shoulder is not automatically an error: reconstruct the plausible occluded connection and mark unresolved topology as uncertain, not passed.
- **Proportions and reach:** compare upper-arm and forearm lengths, elbow levels, shoulder positions and reach to each object. Account for perspective, foreshortening and stylization; do not impose an exact pixel ratio. A near-doubled arm length without a plausible projection, a detached wrist or an impossible reach is a blocking defect even if the fingers look natural.
- **Hands and fingers:** only after the body structure passes, check coherent joints, palm/thumb orientation, plausible visible finger count and separation, and believable foreshortening. Occluded fingers need not be visible; do not force five visible fingers into every pose. Distinguish intentional style simplification from fused, duplicated or impossible anatomy.
- **Pose and contact:** trace balance, sitting/standing support and meaningful gestures. Inspect grip and occlusion where hands touch a phone, pen, cup, document or another person; objects must not float, penetrate the hand or hide a broken joint. Preserve the important gesture rather than cropping it away.
- **Faces and text:** check facial features, gaze and expression against the intended action; inspect unintended identity/expression changes. Verify every required word and symbol against the brief; remove accidental pseudo-text through a targeted edit or use native labels where appropriate.
- **Meaning and continuity:** compare who does what, to which object, with the actual source passage and caption. Check that the edit preserves uncertainty, character/object identity, palette, composition and explanatory relationship; attractive anatomy cannot rescue a changed meaning.

Before marking anatomy verified, retain a short per-character check in the task notes: character/location; anatomical left-arm chain; right-arm chain; number of visible hands; occlusion explanation; proportion/reach finding; pass / fail / uncertain. Include a small annotated crop when connections are ambiguous. This is a task-local review aid, not a second principle base. Unresolved extra-limb, handedness or proportion findings block a verified status.

For a material defect, save an immutable original and record its location, visible symptom, intended correction and invariants. Use an edit of that asset, not a new whole-scene generation, when local repair can preserve the approved explanation. Keep versioned PNG masters, edit prompt and attempt history in the task directory; never silently replace an approved or delivered file.

When repairing anatomy, specify the whole affected arm chain and its ownership, not only the fingers. Recheck all limbs of the character after the edit: a prettier hand may leave an extra arm or create a new same-sided hand.

Use a bounded repair loop: normally at most two targeted edit attempts for one defect, within the agreed resource budget. After each attempt compare before/after at matching scale, inspect the repaired region and the whole frame for regressions, then check a rendered placement with source/caption at the actual destination size. Retain the better verified version; a completed generation is only a candidate. If the defect persists or the edit changes essential content, stop that loop, mark needs correction and propose a simpler local pose or another proportionate route within the owner's authority. Do not start endless retries or silently expand to a full series regeneration.

Record per-image status (draft / needs correction / verified / inserted), version/hash, observed defect, attempts, checks and residual limitations. Verified means the stated checks were actually performed on that version; inserted records placement, not acceptance. Recheck a changed version. Report a candidate with unresolved defects honestly, and keep internal verification separate from owner acceptance and authorization to publish or replace the original.

### Validate the reviewer, not only the output

A known-defect example can test checklist coverage after an owner has identified the error; label it as a guided regression, not independent detection. Preserve the owner's correction and any earlier missed diagnosis in task history. For a claim of independent detection, use an unlabelled example without revealing the expected defect; report observed misses as well as hits. One repaired detail does not validate the reviewer across all anatomy categories or the whole series. Withdraw or qualify a prior readiness claim when owner feedback demonstrates missed blocking defects.
