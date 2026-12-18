# CLAUDE.md

This repository is the writers' studio of Fine Print: packs, worlds, characters, portraits, lore, the storytelling bible and the map generator. The game's rules for working, and the formats these files follow, live in [StGerman/nat20-table](https://github.com/StGerman/nat20-table): its `CLAUDE.md` (Rules 7 and 8 hold here as written, with the title prefix `studio:` and branches `studio/<short-description>`), `WRITING.md`, `STYLE.md` and `scenarios/README.md` here.

- Licences: content CC BY-NC 4.0, `tools/mapgen/` code MIT, fonts OFL 1.1 (`README.md`). Never add WotC book or D&D Beyond material, or anything under a share-alike or copyleft licence. An outside contribution merges only under `CONTRIBUTING.md`'s terms.
- Every pack must load: CI runs nat20-table's `nat20-dev pack load` on this checkout. A format change lands in nat20-table first, reading both formats, then here; then nat20-table moves its `content.lock` to the new commit (design `docs/design/studio-content-root-design.md` there).
- PRs merge by merge commit, never squash, so a commit the table's `content.lock` names stays reachable.
- Zoya (`.claude/agents/zoya.md`) reads a new or changed pack, scene or card before it goes to Stas; Vera (`.claude/agents/vera.md`) reads the text a player sees.
