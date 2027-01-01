# Secondhand Doors

A night for four hired blades, about 90 minutes, straight after *The Silent Mill* (nat20-table MAP-105): a handcart of doors, a peat stair, supper in a hollow, and a stone with teeth on top of a hill.

Everything in this folder is for the Narrator. If you mean to play it, stop here. Players see only what the Narrator tells and, for AI players, their own card.

## Scenes

| Scene | Beat | Target | Who a fight could be with |
|---|---|---|---|
| 1. The blue door (`sd1_the_blue_door`) | Social: whose debt is it | 15 min | Mott, a goblin boss, and four goblins |
| 2. The peat stair (`sd2_the_peat_stair`) | Fight: who has the iron | 20 min | Four goblin warriors, two wolves with the Mill's own band |
| 3. Supper (`sd3_the_hollow`) | Social: who they go up the hill for | 20 min | Nobody |
| 4. The dry hour (`sd4_the_dry_hour`) | Fight: what comes out of the drain | 20 min | A grick |
| 5. First light (`sd5_the_gate`) | Narrative: where the water goes | 20 min | Mott and his four, over one thing |

Every scene is a text scene. A company that stays at the mill ends the quest in scene 1, and the world goes on without it.

## What the world remembers

| Deed | Written by | Read by |
|---|---|---|
| `took_the_tally` | scene 1 | scenes 2, 3 and 5, Mott |
| `kept_the_bar`, `lost_the_bar` | scene 2 | scenes 3, 4 and 5, Mott |
| `answered_the_king`, `went_with_pim`, `sat_by_the_stove` | scene 3 | scenes 4 and 5, Pim, Ebba |
| `saved_the_doors`, `let_the_doors_run`, `left_the_drain` | scene 4 | scene 5, Della |
| `got_pim_out`, `pim_drowned` | scene 4 | scene 5, Ebba, Pim, Della, Gritch |
| `gate_to_the_mill`, `gate_to_the_hollow` | scenes 1 and 5 | Mott, Pim, Ebba, Wenna, Osric |
| `gate_on_the_middle_tooth` | scene 5 | Mott, Pim, Ebba, Wenna, Osric |

It reads how *The Silent Mill* ended.

## Check it

```bash
# from a nat20-table checkout; the table then plays this checkout's content
export NAT20_STUDIO=<this checkout>
cargo run --release --locked -p nat20-devkit -- pack places
cargo run --release --locked -p nat20-devkit -- pack load "$NAT20_STUDIO/scenarios/secondhand_doors"
```

## Licence

Text and scene files: CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/), credit "nat20-table contributors". Monster names and rules are from the SRD 5.2.1 (CC-BY-4.0, Wizards of the Coast LLC); see `NOTICE.md` in the repo root.
