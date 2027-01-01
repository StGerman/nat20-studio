# nat20-studio

The writers' studio of **Fine Print**, an AI-run tabletop role-playing game: the adventures, the world, its people and places, their pictures, the storytelling bible, and the map generator. The game itself (the table, the rules engine's wrapper and the app) lives in [StGerman/nat20-table](https://github.com/StGerman/nat20-table) and [StGerman/nat20-app](https://github.com/StGerman/nat20-app); the table pins the studio commit it was tested with in its `content.lock`.

| Folder | What |
|---|---|
| `scenarios/` | Adventure packs: *The Silent Mill*, *Fair in Wend*, *The Way Back*, *The Yellow Flag*, *Full Board*, *Secondhand Doors* |
| `worlds/` | Shared worlds: map, goods, people, places, decks, portraits, plans |
| `characters/` | The shipped characters, `characters/<id>/` (`build.json`, `character.md`), and `templates/` |
| `portraits/` | The party's and the creatures' faces the table serves; `heroes/`, the made hero's pencil doodles |
| `lore/` | The setting |
| `bible/` | The storytelling bible: Commandments, Examples, the world's compass, the reference narration |
| `tools/mapgen/` | The party map's generator (Node and Playwright) |
| `references/` | Working references the game does not load: every round of the arrivals book's hero doodles, the prologue's scenes until they become a pack, and [65 open dilemmas](references/dilemmas/README.md) to build a quest on |

History: these folders came from nat20-table with their commits (decision 0127 there). A commit's `(StGerman/nat20-table#N)` names the pull request it was merged in.

## Checking a change

CI loads every pack the way the table does, with no model: it builds `nat20-dev` from nat20-table's `main` and runs

```bash
NAT20_STUDIO=<this checkout> cargo run --release --locked -p nat20-devkit -- pack load
```

in a nat20-table checkout. A change of format lands in nat20-table first, reading both the old and the new, then here (design `docs/design/studio-content-root-design.md` §3 there).

## Licences

Licences go by what a file is, wherever it lies:

- **Content** (text, records, pictures, the bible, the map's drawings and inputs, `tools/mapgen/input/` included): [CC BY-NC 4.0](LICENSE), credit "nat20-table contributors".
- **The map generator's code** (its scripts in `tools/mapgen/`, and the root `package.json` that runs them): [MIT](tools/mapgen/LICENSE).
- **Fonts** in `tools/mapgen/fonts/`: the SIL Open Font License 1.1, each with its `OFL.txt` beside it.
- Rules material from the SRD keeps its own terms: see [NOTICE.md](NOTICE.md).
- Copies of this content published earlier in nat20-table keep the terms they were published under there (CC-BY-4.0 for most of it).

Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).
