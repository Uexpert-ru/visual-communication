# Agent mode: transform a complete material in Codex

Use for a whole document, chapter, longread, deck or comparable multi-part material. Codex in the current project chat is the executor. This reference is the portable process; a separate development project is not needed to run it. Do not assume another chat's history, tools or permissions are inherited. Do not start a new chat or delegate unless authorized.

## Start and resume

Read current project instructions and identify the actual source, audience, destination, editing boundaries, style, references/minimum coverage, and existing approvals. Infer known settings. Keep the original unchanged unless replacement is explicitly authorized. Use one task directory in the current project's writable files; keep outputs and state there. Load the selected private pack if configured; never duplicate the unified principle base per task. Check actual production tools before promising the workflow. No separate API account, server, background service or NotebookLM is required by this workflow; individual tools retain their own availability and permissions.

Use `scripts/agent_state.py` (resolved relative to this installed skill) for version-bound local state. Run `--help` for the CLI. This helper checks the local workflow, not whether a real person gave consent: only record an approval after an explicit user message approving the identified artifact. Evidence must quote or locate that message; a proposed approval, default selection, silence or approval of this skill's development is not approval of a visual plan. Do not edit state by hand to bypass a gate. The helper is not a security sandbox and does not intercept unrelated tool calls.

For remote-only sources, save an authorized snapshot and retain its URL/revision alongside it. `init` records the snapshot hash. For an existing source file, initialize directly. A changed source invalidates approvals; create a new state revision using a fresh task directory or reinitialize only after preserving the old one. Never silently overwrite state. On resume, run status, inspect actual artifacts and approvals, and continue the allowed stage. Legacy task notes remain provenance, not automatic approvals.

## Analyze the whole source before producing fragments

Read the full relevant content, including qualifications and examples. Build a map of communication tasks and visual opportunities across all sections. Choose scenes, object illustrations and comics alongside diagrams, charts, maps, tables, factoids and composites. Use the existing selection reference and relevant entries from the one principle base. Do not limit a qualitative text to text boxes. Check useful omissions and redundant visuals. Respect a supplied reference's meaningful coverage and density; count whole explanatory figures, not their component cards or navigation icons.

Produce a readable plan in source order: stable visual ID, exact anchor/short source passage, intended understanding, proposed form, depicted action/relationship, needed text edits, source limits and why this form helps. Include places intentionally left textual and a short whole-material overview. Style facts from a verified brand/template and a proposed artistic adaptation are distinct. Store the plan locally and submit it for review before generating images.

## Owner gates and production

1. **Brief:** confirm only material unresolved constraints; the user's task can already establish the brief. Do not force a questionnaire.
2. **Plan review:** submit the exact plan revision with `submit-plan`. Show it in context and wait for explicit approval. Record that approval with the displayed hash and evidence. Only then enter pilot production. Resubmitting a plan invalidates downstream approvals.
3. **Pilot review:** make normally 2–3 representative visuals, embed them with source context, and inspect them at destination size. Use the illustration brief/style/destination layers. Create a pilot manifest JSON listing the exact image/document-snapshot files under `files` (paths relative to the manifest). Submit it with `submit-pilot`, then show it and wait. A live cloud link alone cannot fingerprint changing content; save a review snapshot and retain the cloud URL/revision. Approval binds the manifest and the actual bytes of its files. Editing them invalidates approval.
4. **Full production:** after approval, work through the agreed registry independently. Use a register mapping ID → source → brief → artifact → insertion → check. Keep stable IDs, consistent character/style references, exact diagram labels, editable text/captions and unknown outcomes. For each illustration, track draft / needs correction / verified / inserted separately from owner acceptance. Apply the illustration reference’s anatomy and local-repair checks before marking verified; insertion alone is not verification. Complete the whole material. Significant deviations return to the relevant review; routine corrections inside agreed boundaries do not need repeated approval.
5. **Internal review:** call `advance --to internal_review` after production. Compare source and output: author logic, facts, qualifications, examples, links, removed stale figure transcripts, unresolved source facts and unknown outcomes. Inspect every visual in the rendered destination, not just asset files or export success. Fix broken relationships, placement and legibility. Retain source masters and delivery files.
6. **Owner review:** submit a final manifest with `submit-final` only after internal checks. Deliver the actual artifact with a concise change/limitation report, request review, revise as needed. Record acceptance only after the owner accepts the delivered revision. Publication, sending to others and replacing originals remain separately authorized actions.

Explicit user instructions may waive/combine gates for a specified scope. The helper offers `waive` for a stated gate, with evidence and the current artifact hash; use only for an actual explicit waiver. Waiving a pilot still requires a source-stable, approved plan. A waiver does not claim that a pilot was produced or reviewed. User requests to change styles or discuss architecture do not implicitly waive plan review.

## Recovery and completion

Save partial outputs and errors, repeat only failed steps, and check for existing cloud objects before retrying creation/insertion. Use a bounded retry/resource budget appropriate to the task. Do not promise autonomous work after the chat stops. Report missing tools, partial coverage and unverified exports precisely. Preparation, creation, internal verification, owner acceptance and publication are distinct. Continue independently authorized work while an approval is pending, but do not perform dependent production.

Typical invocation in any project:

```text
Use $visual-communication in agent mode. Transform [source] for [audience]
into [destination], using [style]. Preserve [editing boundaries].
Show the visual plan, then a pilot, for approval before full production.
```
