# Hero doodles

The pencil figure that stands on the made hero's page of the arrivals book where the face will be
(nat20-table `docs/design/creation-and-prologue-design.md` §4.6, decision 0150): one for each people (13),
look (8) and he / she, 208 in all. It is a doodle, not a likeness: the hero's face is the one drawn
at the quay gate.

- `light/<people>-<he|she>-<look>.webp`, `dark/…`: the same figure in the light page's and the dark
  page's `ink-2`, on a transparent ground, 396 px high (132 pt at the phone's 3x). The page tints
  nothing, as with the chapter drawings (`worlds/wend/chapter/`).
- Every hero has one stature, 322 px from crown to sole, soles on the lower edge; a raised sword, bow or branch
  goes into the room above.
- `head/<people>-<he|she>-<look>.webp`: the same hero's head and shoulders in a circle, 320 px, in the
  code's dark ink on a transparent ground. It stands in the middle of the table's round code on the Mac
  (nat20-app), which is dark on light on both pages, so there is one of each. `heads.tsv` says where
  each head is on its full-size figure (the circle's centre and radius); a new or changed figure owes its row.
  `head/bren.webp` is a copy: Bren's card names no pronouns, so there is a head by that name (`OWN` in
  `bake.py`), the one the portrait shows.
- The table picks the file from what the book holds and names both to the seat; the seat fetches
  them by the art route (`heroes/<theme>/<file>`).
- People: `human`, `halfling`, `dwarf`, `gnome`, `elf`, `orc`, `goliath`, `dragonborn`, `tiefling`,
  `satyr`, `goblin`, `hobgoblin`, `kobold`. Looks: `fighter` (the Paladin's
  too), `cleric`, `wizard` (the Sorcerer's and the Warlock's too), `barbarian`, `leather` (the Ranger's and the Rogue's),
  `bard`, `druid`, `monk`. People go by the book's own ids. A new people or look owes its figures in the PR that adds it
  to the book.

They are our own generations, no Wizards of the Coast material:

> fal FLUX.3 Klein edit 2026-12-19 and 2026-12-26, one sheet of four per hero, our map's margin doodles as the hand reference; наши генерации; без WotC.

Every round, prompt, seed and original sheet is in `references/hero-doodles/`; the final pick per hero
is `references/hero-doodles/final/picks-final.tsv` (Stas, 2026-12-19: the second sheet where a hero has
one, nothing drawn anew). The four looks of 2026-12-26 are `references/hero-doodles/picked-looks/`.

## Baking them again

`bake.py` (Python 3 with Pillow) writes the three folders from the cut figures, each figure scaled by its row in
`sizes.tsv`: how many pixels its hero measures from crown to sole there. A new or changed figure needs its row
measured again (`references/hero-doodles/scripts/size35.py /tmp/figures portraits/heroes/sizes.tsv`, needs numpy). On the dark page a filled
shape would glow, so the kobolds' dark lenses are turned inside out there: the fill is left to the
page, the rim and the glint are drawn.

```bash
mkdir -p /tmp/figures
cp references/hero-doodles/picked/*.png /tmp/figures/            # the first sheet of every hero
cp references/hero-doodles/picked-new-sheet/*.png /tmp/figures/  # the second sheet, where there is one
cp references/hero-doodles/final/*.png /tmp/figures/             # what was swapped after that
cp references/hero-doodles/picked-looks/*.png /tmp/figures/      # the looks of the new trades
python3 -I portraits/heroes/bake.py /tmp/figures portraits/heroes
```
