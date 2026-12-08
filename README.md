# Visual Communication · Ю-эксперт

**Понятные данные — от выбора формы до готовой визуализации.**

Скилл помогает превратить данные и сложные идеи в графики, фактоиды, таблицы, схемы, карты и инфографику для документов, лекций, книг и презентаций. Он выбирает форму под задачу читателя и проверяет готовый результат. В основе — единая база из 78 принципов и меню 25 семейств визуализации.

**Автор — Артём Кузнецов · Ю-эксперт.** Стиль Ю-эксперт включён по умолчанию; можно подключить свои книги, базу принципов и оформление. [Профиль автора и другие проекты →](https://github.com/Uexpert-ru)

A Codex skill for choosing and producing data visualizations and explanatory graphics for documents, lectures, books, presentations and video.

It separates the communication format from the encodings inside it: an infographic can combine a chart, a factoid and a diagram. An extensible menu covers 25 families. The skill uses a single 78-principle knowledge base, audience/data/medium constraints, available production tools and rendered-output review. Text or a table can be the right result.

## Installation

Copy the `visual-communication` directory into your Codex skills directory (usually `~/.codex/skills/`). It is automatically discoverable through `SKILL.md`. Ask Codex to use `$visual-communication` for a visualization task. Production depends on the destination-format tools available in your environment; this skill does not install them.

Optional local retrieval: `python3 visual-communication/scripts/knowledge.py search "таблица" --kind principle --limit 3`. Requires Python 3 with SQLite FTS5; no third-party packages or network access for retrieval. The Markdown principles remain readable without Python.

## Private books and styles

You can connect a personal pack outside the repository using `--config` or `VISUAL_COMMUNICATION_CONFIG`. It supplies one expanded canonical principle base, its derived index and your style references, with optional private book-corpus metadata. See [personal-pack.md](visual-communication/references/personal-pack.md). No book upload, remote account or vector database is required for local retrieval. Adding a PDF does not automatically extract or validate new principles.

## Scope and evidence

The public package includes synthesized principles and bibliography locators, not PDFs, extracted book text, private paths, corporate templates or brand profiles. Books must be obtained separately. This is an instructional skill, not a universal visualization renderer.

The personal source version underwent 14 self-reviewed selection rehearsals and four rendered PDF trials (factoid, bar chart, table, composite infographic). These do not establish universal decision accuracy. Maps, video and interactive output were not produced in that trial. Source verification was selective. The public package has separate structure and local-retrieval checks.

## Attribution and rights

The principles synthesize ideas from Claus O. Wilke, Jen Christiansen, Edward Tufte, Alberto Cairo, Mark Monmonier, Scott McCloud, Richard E. Mayer and Jacques Bertin. Individual entries preserve provenance and limitations. Mayer coverage was a fragment, not the complete book. Book authors and publishers retain rights to their works.

No open-source license has been selected for this repository yet; public visibility alone does not grant a general redistribution license.

## Для ваших задач

Нужно сделать понятнее исследование, учебный материал, отчёт или презентацию? Посмотрите [другие проекты Ю-эксперт](https://github.com/Uexpert-ru). О найденной проблеме или предложении по скиллу можно написать в Issues этого репозитория.
