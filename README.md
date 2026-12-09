# Visual Communication · Uexpert

**English** · [Русский](README.ru.md)

**Turn complex information into clear visuals—from choosing the right form to reviewing the finished result.**

A configurable Codex skill for charts, factoids, highlighted tables, diagrams, maps, explanatory illustrations and infographics in documents, lectures, books, presentations and video workflows.

Created by **Artem Kuznetsov · Uexpert (Ю-эксперт)**. [Visit Uexpert →](https://uexpert.ru/)

## What it does

- Chooses a visual form from the reader’s question, evidence, audience and medium. A sentence or table can be the best answer.
- Separates the communication format from its components: an infographic may contain charts, factoids and diagrams.
- Uses an extensible menu of **25 visual families** and **one unified base of 78 principles**, with conditions, source locators and verification limits.
- Routes production to available destination-format tools and checks the actual rendering, labels, values, scales, readability and evidence.
- Applies **Uexpert as the default style**. Explicit user choices and accepted project templates take priority. No promotional watermark is inserted into the user’s artifacts.
- Supports private books, an expanded unified principle base and personal visual styles through a separate local pack.

## Installation and first use

Copy the `visual-communication` folder into your Codex skills directory, usually `~/.codex/skills/`. The skill is discoverable through `SKILL.md`.

Example requests:

> Use $visual-communication to choose a suitable form for this research summary and produce an editable graphic for my presentation.

> Review this chart: check whether its form, scale, annotations and emphasis support the intended conclusion.

The skill is an orchestrator, not a standalone rendering application. Production requires suitable tools for the requested format in your environment; the skill does not install them.

## Illustration prompts

Explanatory scenes and short comics are core visualization options. The skill combines a scene-specific explanation brief, a replaceable visual style profile and destination constraints. See the [reusable illustration prompt template](visual-communication/references/illustration-prompts.md). A longread is reviewed for useful visual opportunities throughout its content; owner-specified reference density is part of the task.

## Private books and styles

Keep personal materials outside the repository. Point `--config` or `VISUAL_COMMUNICATION_CONFIG` to your pack’s JSON configuration. It selects one complete canonical principle revision, its derived search index, optional book-corpus metadata and style references. It replaces the bundled base for that task; two competing principle bases are not applied together.

See [personal-pack.md](visual-communication/references/personal-pack.md) for configuration, adding books and styles, and rebuilding a principle-only index. Adding a PDF does not automatically read it, verify it or merge its principles. NotebookLM is optional.

## Local retrieval

```sh
python3 visual-communication/scripts/knowledge.py search "table" --kind principle --limit 3
python3 visual-communication/scripts/knowledge.py get V032
python3 visual-communication/scripts/knowledge.py --config /path/to/visual-pack.json config-check
```

Requires Python 3 with standard-library SQLite FTS5 support. Retrieval needs no network, cloud key, embeddings service or third-party Python package. It is lexical retrieval, not a vector database. The Markdown principles remain readable without Python. Model inference and artifact-production tools may require their own services.

## Scope and validation

This distribution contains synthesized principles and bibliography locators. It excludes original books, extracted book pages, private source paths, client materials, corporate template files and original logos. The owner-approved Uexpert palette and typography adaptation is included. Supply authorized original assets separately when exact brand matching is required.

The personal source version underwent 14 self-reviewed selection rehearsals and four rendered PDF trials: a factoid, bar chart, table and composite infographic. These do not establish universal decision accuracy. Maps, video and interactive output were not produced in that trial. Book-source verification was selective; Mayer coverage was a fragment.

The configurable public package was checked for bundled retrieval, a temporary expanded 79-principle index, relative paths, environment-based selection, invalid configuration rejection and connection to the real private corpus and styles. These are configuration/retrieval checks, not a comparative quality benchmark.

## Attribution and rights

The principle base synthesizes ideas from Claus O. Wilke, Jen Christiansen, Edward Tufte, Alberto Cairo, Mark Monmonier, Scott McCloud, Richard E. Mayer and Jacques Bertin. Individual entries retain provenance and limitations. The authors and publishers retain rights to their books.

**Python code: [MIT](LICENSES/MIT.txt). Authored instructions, documentation and the principle compilation (including its search representation): [CC BY 4.0](LICENSES/CC-BY-4.0.txt).** These apply to different parts of the repository, not as alternative licenses for every file. See [LICENSE](LICENSE) for scope and attribution. Third-party book rights remain with their owners. [Brand rules](TRADEMARKS.md) do not require a promotional watermark on generated artifacts.

## About Uexpert

Uexpert works on UX research, usability, interface design and professional training. Explore the company’s work and contact options at **[uexpert.ru](https://uexpert.ru/)**. Report skill issues or suggest improvements through this repository’s Issues.

## Agent mode in any project

Use `$visual-communication` in agent mode to transform a complete material in the current Codex project: whole-source analysis, visual plan approval, representative pilot approval, production, assembly, rendered review and owner acceptance. [Workflow](visual-communication/references/agent-workflow.md). The stdlib-only `agent_state.py` helper tracks source/artifact hashes and approval stages; it does not authenticate consent or create a background service. Task files stay with the destination project; the unified principle base is shared.

## Quality update 0.10.1

Illustration QA checks hands, pose, object contact, faces, text and source fidelity, with a bounded local repair loop and before/after review at final size.
