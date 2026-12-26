# The Yellow Flag

An evening for four hired blades, about 90 minutes, the first quest of the tier 1 content pack (nat20-table MAP-71): a night on the shutters of a ship full of hungry beasts, under quarantine off Cork Island, and a keeper's girl who wants to be drawn with the pan in her hands.

Everything in this folder is for the Narrator. Players see only what the Narrator tells and, for AI players, their own card.

## Scenes

| Scene | Beat | Target | Beasts |
|---|---|---|---|
| 1. The empty cage (`yf1_the_hold`) | Social: Lora, two jobs and one clerk | 25 min | black bear; Lora is a weretiger |
| 2. The land gate (`yf2_the_yard`) | Exploration: who pays for supper | 25 min | one of: camel and axe beak; elephant and rhinoceros; ankylosaurus and archelon |
| 3. Feeding time (`yf3_feeding_time`) | Fight: the shelf, the trays and the last full bin | 25 min | one of: lion and polar bear; allosaurus; hippopotamus and plesiosaurus |
| 4. By the nose (`yf4_the_quay`) | Social: one lamp and one drawing hand | 15 min | none |

Every scene is a text scene. The engine's die picks which beasts scenes 2 and 3 hold.

## What the world remembers

| Deed | Written by | Read by |
|---|---|---|
| `caged_the_keeper` | scene 1 | scenes 2 to 4, Lora |
| `signed_the_keeper_off` | scene 1 | scenes 2 to 4, the clerk |
| `left_the_hold` | scene 1 | scenes 2 to 4, the clerk |
| `killed_lora` | the engine, at her death | scenes 2 to 4, the girl |
| `opened_the_land_gate` | scene 2 | scenes 3 and 4, the clerk |
| `sold_the_beasts` | scene 2 | scenes 3 and 4, the mate |
| `bought_the_feed` | scene 2 | scenes 3 and 4, the girl |
| `left_the_pens_shut` | scene 2 | scenes 3 and 4, the girl |
| `broached_the_stores` | scene 3 | scene 4, the mate |
| `left_the_bins_full` | scene 3 | scene 4, the girl |
| `held_the_light` | scene 4 | the harbourmaster's boy |
| `left_her_undrawn` | scene 4 | the harbourmaster's boy |

## Check it

```bash
# from a nat20-table checkout; the table then plays this checkout's content
export NAT20_STUDIO=<this checkout>
cargo run --release --locked -p nat20-devkit -- pack places
cargo run --release --locked -p nat20-devkit -- pack load "$NAT20_STUDIO/scenarios/the_yellow_flag"
```

## Licence

Text and scene files: CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/), credit "nat20-table contributors". Monster names and rules are from the SRD 5.2.1 (CC-BY-4.0, Wizards of the Coast LLC); see `NOTICE.md` in the repo root.
