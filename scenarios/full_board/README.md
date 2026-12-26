# Full Board

A night for four hired blades, about 95 minutes, the second quest of the tier 1 content pack (nat20-table MAP-72): the debtors' ward of the Lord's Larder, where a doppelganger serves another man's month, a knight reads out ten names, and breakfast is the count.

Everything in this folder is for the Narrator. Players see only what the Narrator tells and, for AI players, their own card.

## Scenes

| Scene | Beat | Target | Who a fight could be with |
|---|---|---|---|
| 1. The clean shirt (`fb1_the_gate`) | Social: three offers and one gate | 25 min | Captain Hask, a guard captain, and two guards |
| 2. The long rope (`fb2_the_ward`) | Social: who stands by the bed at breakfast | 25 min | Orm, a doppelganger |
| 3. Breakfast in bed (`fb3_the_drain`) | Fight: one slab, one washerwoman | 20 min | Una, a wererat, and a swarm of rats |
| 4. Ten names (`fb4_ten_names`) | Social: who answers | 25 min | Sir Vane, a knight |

Every scene is a text scene. A company that turns everybody down goes from scene 1 straight to scene 4.

## What the world remembers

| Deed | Written by | Read by |
|---|---|---|
| `stood_watch` | scene 1 | scenes 2 and 4, Hask |
| `went_in_quiet` | scene 1 | scenes 2 and 4, Orm |
| `brought_amos` | scene 1 | scenes 2 and 4, Nan |
| `slept_in_the_row` | scene 1 | scene 4, Greta |
| `held_the_bed` | scene 2 | scenes 3 and 4, Orm |
| `changed_over` | scene 2 | scenes 3 and 4, Amos |
| `left_bed_open` | scene 2 | scenes 3 and 4, Orm |
| `orm_turned_in` | scene 2 | scenes 3 and 4, Orm |
| `made_terms_with_una` | scene 3 | scene 4, Una |
| `took_the_drain_road` | scene 3 | scene 4, Una |
| `shut_the_drain` | scene 3 | scene 4, Una |
| `killed_una` | the engine, at her death | scene 4, Nan |
| `killed_orm` | the engine, at his death | Greta |
| `killed_amos` | the engine, at his death | Nan |
| `killed_greta` | the engine, at her death | Orm |
| `killed_captain` | the engine, at her death | Sir Vane |
| `killed_knight` | the engine, at his death | Hask |
| `amos_answered` | scene 4 | Nan |
| `orm_answered` | scene 4 | Greta |
| `answered_together` | scene 4 | Hask |
| `bed_unanswered` | scene 4 | Sir Vane |

## Check it

```bash
# from a nat20-table checkout; the table then plays this checkout's content
export NAT20_STUDIO=<this checkout>
cargo run --release --locked -p nat20-devkit -- pack places
cargo run --release --locked -p nat20-devkit -- pack load "$NAT20_STUDIO/scenarios/full_board"
```

## Licence

Text and scene files: CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/), credit "nat20-table contributors". Monster names and rules are from the SRD 5.2.1 (CC-BY-4.0, Wizards of the Coast LLC); see `NOTICE.md` in the repo root.
