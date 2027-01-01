# The Lodger's Birthday

A new hero's first hour, about 60 minutes, before *The Silent Mill* (nat20-table MAP-58): off the lighter at Cork Island with two drawings of their own face, through Saltmouth's quay gate under the tail of a canvas dragon, to the Halfway inn at Midwend, where the dragon dies for a dead man's birthday and three goblins come for a sack of rye. The hour ends on Wendford green, and the Mill opens there.

Everything in this folder is for the Narrator. Players see only what the Narrator tells and, for AI players, their own card.

## A pack seated by role

The hero takes the place of one of the Undersigned, by trade: a fighter or a ranger comes for Bren, a barbarian, a monk or a rogue for Torva, a cleric, a paladin or a druid for Kit, a wizard, a sorcerer, a warlock or a bard for Ilsa. The one who left owns the dragon and plays the knight (`show_owner`, `role: left`): the table gives them that character's name, look and pronoun, and keeps them out of every fight. The other three are companions: one waits at the quay gate, two at the Halfway (`company` in each scene's header). What each of them knows on each route is on their card, `characters/<id>/character.md`, under `## Route <who left>: until the green` and `## Route <who left>: after`. The format is in `scenarios/README.md`, "A pack seated by role".

## Scenes

| Scene | Beat | Target | Company |
|---|---|---|---|
| 1. Two drawings (`p1_outer_quay`) | The boy with the tube, passage for two | 5 min | the hero alone |
| 2. The quay gate (`p2_quay_gate`) | The watchman's sheet, the tail, the company's paper | 10 min | one companion |
| 3. Noon at the Halfway (`p3_halfway_yard`) | Rehearsal, Hannah's question; a daylight fight if the thief is caught early | 10 min | all three |
| 4. The birthday (`p4_lodgers_birthday`) | The show, the cut, the fight in the yard, the settlement | 15 min | all three |
| 5. The lantern (`p5_crown_and_lantern`) | A good look at the Lodger and his page in the book | 5 min | all three |
| 6. At the wagon (`p6_at_the_wagon`) | The shares, the carters' paper, the hero's own line, a short rest | 10 min | all three |
| 7. The road (`p7_wendford_road`) | Two days told, the footbridge and the ford, the green | 5 min | all three |

Every scene is a text scene. Three goblins, a Goblin Warrior and two Goblin Minions, stand neutral until a fight names them.

## Story XP

Every ending pays when its scene closes, and every way through the hour comes to the 300 XP of level 2 before the fight's own XP; the road's ending adds its 50 on top for a company that left the Halfway. The level is taken at the wagon, or at the Mill's first scene where the yard was lost.

| Scene | Endings | XP |
|---|---|---|
| 2 | `signed_the_tail_paper`, `walked_with_the_tail` | 50 |
| 3 | `told_hannah_never_saw_you`, `told_hannah_she_may_say`, `told_hannah_say_nothing`, `hannah_left_unanswered` | 50 |
| 3 | `yard_lost_by_day`, which closes the hour | 250 |
| 4 | `midwend_returned_both`, `midwend_spared_thief`, `midwend_bought_rye`, `midwend_rye_owed`, `midwend_rye_returned`, `midwend_show_over` | 100 |
| 4 | `midwend_yard_lost`, which closes the hour | 200 |
| 5 | `claimed_the_lodger`, `bought_the_lodger`, `words_said_over_the_lodger`, `lodger_crowned_again` | 50 |
| 6 | `escort_paper_marked`, `joined_at_the_wagon` | 50 |
| 7 | `settled_ednas_rye`, `promised_edna_home`, `reached_the_green` | 50 |

## Money

Coin is what a creature carries and moves only by `give`: the advance from the watchman, the shares from the owner, the escort from the eldest carter, the rye to Edna, the Lodger's page to Hannah. The sums are in `prose/adventure.md` and in Hannah's book on her page.

## What the world remembers

| Deed | Written by | Read by |
|---|---|---|
| `signed_the_tail_paper`, `walked_with_the_tail` | scene 2, or scene 6 for a late mark | scene 6 (the shares and the second offer); *The Silent Mill*, the paper on the green and the pay |
| `told_hannah_never_saw_you`, `told_hannah_she_may_say`, `told_hannah_say_nothing` | scene 3 | Hannah's stop in *The Way Back* (owed) |
| `midwend_yard_lost` | scene 3 or 4 | *The Silent Mill*: the sentence before its opening, and Edna at the well |
| `midwend_returned_both`, `midwend_spared_thief`, `midwend_bought_rye`, `midwend_rye_owed`, `midwend_rye_returned`, `midwend_show_over` | scene 4 | scenes 6 and 7 (Edna and the rye); *The Silent Mill*, Edna at the well. Rye still owed after the Mill is *The Way Back*'s (owed) |
| `claimed_the_lodger`, `bought_the_lodger`, `words_said_over_the_lodger`, `lodger_crowned_again` | scene 5 | scene 6 (Hannah in the doorway); Hannah's stop in *The Way Back* (owed) |
| `escort_paper_marked` | scene 6 | scene 7 reads the paper's own words from the Narrator's notes; *The Silent Mill* only says the escort is paid |
| `settled_ednas_rye`, `promised_edna_home` | scene 7 | *The Silent Mill*, Edna at the well and at the close. Whether she was walked home is no deed (owed) |

## Check it

```bash
# from a nat20-table checkout; the table then plays this checkout's content
export NAT20_STUDIO=<this checkout>
cargo run --release --locked -p nat20-devkit -- pack places
cargo run --release --locked -p nat20-devkit -- pack load "$NAT20_STUDIO/scenarios/the_lodgers_birthday"
```

The load seats the pack once for each of the four routes, with that trade's level 1 template as the hero.

## Licence

Text and scene files: CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/), credit "nat20-table contributors". Written by Astra (first draft) and Claude, read by Zoya and Vera. Monster names and rules are from the SRD 5.2.1 (CC-BY-4.0, Wizards of the Coast LLC); see `NOTICE.md` in the repo root.
