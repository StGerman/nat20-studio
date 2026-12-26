# AGENTS.md

Codex reads this file when it reviews a PR here. `CLAUDE.md` holds the rules for working here; the storytelling bible is `bible/commandments.md`; the pack format is `scenarios/README.md`; the words, names and address are `STYLE.md` in nat20-table. CI already loads every pack the way the table does, so a pack that cannot load is CI's to catch. This file holds what a reviewer should flag that CI does not.

## Code Review Rules

Report a finding only when the player would meet it at the table, the story would break, or a rule below is broken, and quote the line that does it. Each rule below is P1. Never flag prose style, taste, or a choice the PR or the bible already settles; a story idea is not a defect.

### Licences

- Content is our own text, SRD 5.1 or 5.2 (CC-BY-4.0, attributed), or A5E SRD from a5esrd.com (attributed). Flag text, names, people, places or art taken from a WotC book, D&D Beyond, a Foundry pack or any share-alike or copyleft source, and a named character or invention borrowed from another work (bible, Guardrails 9). A published work's ideas may be used, named and cited, in our own words.
- An outside contribution merges only with `CONTRIBUTING.md`'s box ticked. Flag `tools/mapgen/` code under anything but MIT, or a font without its `OFL.txt` beside it.

### What a scene may give

- A scene gives a creature nothing the engine does not: no extra weapon, item or power. Every creature comes from the pack's `stat_blocks` or the SRD. Flag a new thing on a creature (STYLE.md, 2026-12-04).
- The gods stay unnamed, and nobody comes back from the dead except by a story. A number the Narrator would say (a price, a count, a distance) is one the engine, the ledger or the pack's own text gives. Flag one the Narrator would have to work out or make up, and coin that changes hands without `give`.

### Who sees what

- Text the Narrator reads may hold hidden values; text a player sees (a read-aloud passage, a character header, a title) never holds HP, AC, a DC, a stat block or a scene's secret. Flag a hidden value or a later scene's twist in player-facing text.
- An AI player's card holds only the sections `scenarios/README.md` lists, and nothing of the adventure it is about to play.

### The story holds together

- Flag a contradiction with an established fact of the world (`worlds/`, `lore/`, another pack's scene), with the pass and line on each side; a scene with no way on; an exit or a remembered deed (`remember`, `later`, `on_end`) that nothing reads or that names a scene, person or flag that does not exist.
- Flag a scene that settles something before the human can act, or tells what the human's character feels or says (bible, Story-space 1 and 5); a choice that names its own outcome (Story-space 3); a roll that decides consent or belief (Story-space 20); and a loss that ends the world instead of the quest (Consequence 4).
- Flag a change to `bible/` with no read from Zoya quoted in the PR (decision 0127).

### Both languages and the words

- A line a player reads exists in English and Russian with the same meaning: flag a missing half, or a translation that changes a choice, a name or an outcome. In Russian the table says «ты» to the player, never «вы» (except to the whole party), and calls the DM «Рассказчик».
- Places and peoples keep one spelling in each language, as in `lore/the_wend_valley.md` and `worlds/wend/`. Flag a second spelling, a new person whose name starts with the same letter as another person met in the same place, and a word STYLE.md's table says not to use (such as «купец», «охранник», «выбирать»).

### Files no one edits by hand

- `scenes/<id>.json` beside a text scene is written by `nat20-dev pack places`; `scenarios/adventure.schema.json` is frozen. Flag a hand edit to either, and a format change that does not bump `format_version` when old packs cannot read it.
