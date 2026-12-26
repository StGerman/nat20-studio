# Hero doodles: every round, kept as references

The arrivals book closes on a page with the made hero's name. At its head goes a thumb-high pencil doodle of that hero:
one for each people, trade and pronoun, 13 x 4 x 2 = 104 figures, and 104 more for the looks of the eight new trades
(rounds 33 to 35). This folder keeps everything that was drawn on the way there, on 2026-12-18, 2026-12-19 and 2026-12-26, as
references for whoever draws next.
**The game loads none of it**, and the set is not final: where two rows of a hero exist, Stas has not chosen between them.

| Folder | What |
|---|---|
| `picked/` | The current pick, cut into figures: `NN-<people>-<he\|she>-<trade>.png`, transparent, one ink, full size. `picks.tsv` names the sheet each hero was cut from |
| `picked-new-sheet/` | A second sheet for 16 of the older heroes, drawn with the later barbarian (no rags); the same naming |
| `final/` | The final pick (Stas, 2026-12-19): `picks-final.tsv` says, hero by hero, whether the figure comes from `picked/` or from `picked-new-sheet/` (the second sheet wherever there is one), and holds the figures swapped after that: the dwarf woman from take 3, since take 1 drew her no nose. The game's copies, baked for the page, are `portraits/heroes/` |
| `picked-looks/` | The looks of the eight new trades, a moment before they act (`leather` and `monk` from round 34, `bard` and `druid` from round 35), cut into figures with the same naming; `picks.tsv` names the round and the take each figure was cut from |
| `contact-sheets/` | What was shown for review: numbered sample sheets, the hero-by-trade matrices (`hero-matrix-v25-1..3.jpg` is the latest), side-by-side comparisons, mock closing pages |
| `rounds/<round>/` | Every generated sheet of that round, a JPEG 1280 px wide, with the exact prompt that drew it beside it (`…-prompt.txt`). `seeds.tsv` gives each sheet's seed. In `v19x` the model rewrote the prompt itself, and its own words are kept too (`…-expanded-prompt.txt`). One sheet holds one hero in the four trades, two by two |
| `originals/<round>/` | The same sheets as the model returned them, PNG 2048 px, in Git LFS (2.3 GB), up to round 32. A clone does not download them: `git lfs pull --include "references/hero-doodles/originals" --exclude ""` does |
| `prompts/` | `hero-doodles-prompts-v32.md` is the current words for all 26 heroes. Also: the whole prompts of a round in one file, the words per people, Zoya's read of the v23 words, and Stas's review of the jokes (`jokes-review-pasted-…`, in Russian) with Zoya's read of it |
| `scripts/` | The scripts that built the prompts, called the model, cut the figures and laid out the sheets, kept as a record: their paths are the project's own. `round5.py` is the source of the words (`VER=v9` … `VER=v32`), `looks33.py` of round 33's, `looks34.py` of round 34's, `looks35.py` of round 35's; `size35.py` measures how tall each hero is drawn, for the bake |
| `LOG.md` | The working log, round by round: what was asked, what changed in the words, what the model did, what it cost |

## The rounds in one line each

- `early` (v1 to v8): the kobold sample in charcoal, pencil and ink; the kobold woman in a kerchief, the hand that was picked; gnome, satyr, elf, dwarf; dark glasses; three models side by side. FLUX.3 Klein won and drew everything after.
- `v9`: the first batch, all 13 peoples, he and she. `rejected`: its sheets that were not shown.
- `v10`: the grips (a fist round the hilt, the axe held by the haft). `v11` to `v13`: a joke per people and per trade.
- `v14`, `v15`: no jokes but three (the orc's daisies, the gnome's cap, the human's pack); well kept; a woman reads as a woman at a glance.
- `v16`: each people's own build. `v17` to `v19`, `v19x`: whether the model adds details of its own (it does not).
- `v20`: Stas's own cards, a hero as a person with a one-line story and a habitual posture, drawn word for word. `v21`, `v22`: those postures inside the earlier frame, which keeps one hero on all four figures.
- `v23`: the batch on those words, 26 heroes, three takes each. `v24`: the elves, long-haired and stately.
- `v25`: goblins, the satyr woman, the tiefling woman, the dragonborn woman, the kobold man; the barbarian bare to the waist, never in rags (`not-asked/`: older heroes redrawn for that barbarian; `swap-test/`: editing a drawn sheet, which does not work).
- `v26`: solid shields. `v27`: the goblin man with the Mill goblin's painted face as a reference. `v28` to `v31`: the goblin man with the goblin woman's face, dressed in hides, bones, teeth and feathers, a short mohawk. `v32`: the kobold man's axe arm.
- `v33`: the four looks of the eight new trades, on the words, the seeds and the drawn faces of the heroes already picked.
- `v34`: the same four looks a heartbeat before they act: the bow drawn, a low fighting stance, a stamped beat, a lunge.
- `v35`: the bard and the druid on both feet, the moment before the movement; all 208 figures baked at one size.

## What the model taught, in short

It draws only what is named. One sheet per hero, never one call per figure, or the four come out as four different people.
A posture reads when it is a silhouette (a straight back, a tilted head); one that bends the figure reads as sadness.
A face cut from one of our own sheets works as a face reference; a whole drawn sheet as a style reference gets copied.
About one take in three slides to another hand, so each hero is drawn three times. The log has the rest.

## Not here

The cut figures of the earlier rounds are in the project's files, not in git; `scripts/cut9.py` cuts a sheet again.

Licence: content, CC BY-NC 4.0, as the root `README.md` says, the scripts included. Drawn with FLUX.3 Klein through fal,
with two of the map's own pencil doodles as examples of the hand.
