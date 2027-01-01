# The prologue: from Cork Island to Wendford green

The new hero's first hour, before *The Silent Mill*: the outer quay, the quay gate at Saltmouth, the Halfway inn at Midwend with the Lodger's birthday, the wagon, and the road to Wendford told. Written by Astra (two passes, 2026-12-24 and 12-25), read by Zoya and Vera, with Stas's answers folded in. The rules it follows are nat20-table `docs/design/creation-and-prologue-design.md` §6 and decision 0149.

The playable pack made from them is `scenarios/the_lodgers_birthday/` (MAP-58): it holds the scenes in the pack format, seated by role, with the sums, the people's pages and the companions' route notes, and it is the text the game loads. These files stay as Astra's source text, with the lines only later stories read (Hannah's return, Jessa's next time, Edna at the well). They are a working reference: the game does not load `references/`. They are written in the text-scene format (`scenarios/README.md`, "A scene that is text") so that they can move into a pack as they are.

## Files

| File | What |
|---|---|
| `scenes/p1_outer_quay.md` | Cork Island, the boy with the tube, passage for two |
| `scenes/p2_quay_gate.md` | The watchman's sheet, the dragon short of a tail, the paper: `signed_the_tail_paper` or `walked_with_the_tail` |
| `scenes/p3_halfway_yard.md` | Noon at the Halfway, rehearsal, Hannah's question; a daylight fight if the thief is caught early |
| `scenes/p4_lodgers_birthday.md` | Dusk, the show, the cut, the fight in the yard, the settlement |
| `scenes/p5_crown_and_lantern.md` | The lantern, a good look at the Lodger, his page in the book |
| `scenes/p6_at_the_wagon.md` | The escort paper, the hero's place above the marks, short rest |
| `scenes/p7_wendford_road.md` | Two days told, the footbridge and the ford, Wendford green |
| `npcs/` | Hannah, Edna, Jessa and the Lodger |
| `lines.ru-en.md` | Chosen lines in Russian and English |
| `sample-tilda-first-hour.en.md` | One player's hour (Tilda, a human cleric), for the feel |

## Endings and story XP

Every ending pays its XP when the scene closes; a scene closed without a deed (silence at Hannah's bar) still pays.

| Scene | Endings | XP |
|---|---|---|
| p2 | `signed_the_tail_paper`, `walked_with_the_tail` | 50 |
| p3 | `told_hannah_never_saw_you`, `told_hannah_she_may_say`, `told_hannah_say_nothing`, `hannah_left_unanswered` (no deed), `yard_lost_by_day` (writes `midwend_yard_lost`) | 50 |
| p4 | `midwend_returned_both`, `midwend_spared_thief`, `midwend_bought_rye`, `midwend_rye_owed`, `midwend_rye_returned`, `midwend_show_over`, `midwend_yard_lost` | 100 |
| p5 | `claimed_the_lodger`, `bought_the_lodger`, `words_said_over_the_lodger`, `lodger_crowned_again` | 50 |
| p6 | `escort_paper_marked`, `joined_at_the_wagon` (writes `signed_the_tail_paper`) | 50 |

That is 300 XP from the story, level 2, before the fight's own XP. A lost yard ends the prologue early, at 100 or 200 XP: what that hero gets on the way to Wendford is not designed yet (owed to Lev).

## What a playable pack still needs

Written before the pack. Done in `scenarios/the_lodgers_birthday/`: the pack itself, its people's stat blocks, the owner of the show, the route notes. Still owed: the readers of the deeds (MAP-93 and *The Way Back*), the people's `remembers` lines, Hannah's compass cell, an indoor place for the bar and the kitchen.

- **Places with plans.** Done: `cork_outer_quay`, `wendmouth_quay_gate` and `halfway_yard` are in `worlds/wend/places/` with their three plans (MAP-56); `river_road` exists. The pack's scenes still owe their `anchors_used`: the dragon's three anchors (`dragon_head`, `dragon_middle`, `dragon_tail`) are listed only in a scene where the Narrator has stood the dragon up, never in the yard's first scene, because a first reader who meets "the dragon's head" on the map before the text has shown her a dragon cannot tell a cloth one from a live one (Vera, 2026-12-27). The bar and the kitchen are indoors and have no place yet: a talk there shows at `inn_door`, and the Narrator says it is indoors.
- **People.** Done in `worlds/wend/npcs.json`, each with a look, name forms and notes, none with a `place`: Hannah, Edna, Jessa, the watchman (`quay_watchman`), the boatman; the boy (`harbourmasters_boy`) was there. Their wants, voices and what each does with a deed stay in `npcs/` here until the pack's prose holds them. Still owed with the pack: their `remembers` lines (a line that names a deed no pack writes fails the deed check), Hannah's compass cell, and the owner of the show, whose entry waits for the accepted design of the growing party. The Lodger is not a person of the world: he is a body on a bed, never a creature, and his page stays here until the pack's prose holds it.
- **The pack.** An `adventure.json` (format 2) listing these seven scenes, with stat blocks for one Goblin Warrior and two Goblin Minions, the ledger holders (Hannah's book, the Lodger's page, Jessa's line), and `nat20-dev pack places` output.
- **Readers of the deeds.** Edna's lines at the well in the Mill's Scene 1 (her page lists them); a prologue note per route on each companion's card; the Midwend stop in *The Way Back*, where Hannah reads what the hero told her, how the yard was settled and what became of the Lodger (his four deeds). A hero who never signed anything after the prologue: nothing reads that yet.
- **One deed per ending.** An ending remembers one deed, so a late signer's `joined_at_the_wagon` writes `signed_the_tail_paper` (Stas's D1) and not `escort_paper_marked`. A reader of the escort marker also takes `signed_the_tail_paper` with `walked_with_the_tail` beside it, the only way a hero holds both (Edna's page does).
- **In nat20-table.** The Narrator has no tool yet to close a scene on a named ending (the engine's `end_scene{ending}` exists; MAP-58 owes the tool). `pack/deeds.rs` does not yet count `endings[].remember` as a deed's writer, so the first `remembers` on these deeds fails the deed check until it does. Each person under `here` needs a `stat_blocks` entry to be placed. The Lodger is not under `here`: he is a body on a bed, not a creature.
