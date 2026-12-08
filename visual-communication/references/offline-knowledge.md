# Local principle retrieval

Requires Python 3 with standard-library SQLite FTS5 support. No network, NotebookLM, cloud key or embeddings service is needed. Resolve the script relative to this skill.

- `python3 scripts/knowledge.py search "таблица" --kind principle --limit 3`
- `python3 scripts/knowledge.py get V032`
- `python3 scripts/knowledge.py status`

The Markdown document is the one canonical 78-principle base; SQLite is its derived search representation. Retrieval is lexical, with an English glossary and approximate Russian prefix fallback. It is not semantic/vector search. Inspect conditions and verification status; a search miss does not prove absence.

This public distribution contains no extracted book pages, original PDFs, private source paths or corporate profiles. `--kind page` therefore returns no results. Source identifiers and page locators inside principles refer to books the user must obtain separately. Original figures and material statistical claims require checking against those originals. All 292 input positions are traceable in rule provenance; this is not proof of exhaustive book coverage or correctness of every synthesis.

For updates, edit the single Markdown base and regenerate its SQLite representation; do not create a second active rule base. The personal corpus-building command is omitted from this public distribution.
