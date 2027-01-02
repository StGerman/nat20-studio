# Scenario packs

An adventure is a scenario pack: a folder the game loads from any path (decision 0031, M6 spec §4). Each folder here is one pack; a pack can just as well live in its own repo or a private folder.

```
<pack>/
  adventure.json   the skeleton: format_version, scenes in order, exits, NPCs, check hints,
                   target times, the prose files it uses (schema: scenarios/adventure.schema.json)
  prose/           Markdown the Narrator reads and plays from (never reads out, **Read aloud** aside); prose/npcs/ has one file per named NPC
  scenes/          the engine's scene files, one per scene (contract-typed, protocol §2.1)
  README.md        credits, licence, scene list
```

Shared setting text goes in `lore/` at the repo root; a pack names the lore it uses in its skeleton.

A pack lists no party: the world's `world.json` names its default table, who sits in seat order and whose seat is the human's, and each character is `characters/<id>/` at the repository root: `build.json` (what the engine builds) and `character.md`, a header everyone may see (`name`, `name_ru`, `names`, `pronouns`, `look`, `look_ru`, and `oath`, `oath_ru` for a character who has sworn something, in their own words) above the character's card (MAP-47, characters design §6).

A personality card is the only character text in an AI player's prompt besides its sheet. It is a `# Name` heading, a sentence on who the character is, and these `##` sections (`CARD_SECTIONS` in nat20-table's `crates/nat20-table/src/pack/adventure.rs`):

- `## Goal`: what the character wants from the adventure.
- `## Temperament`: how it meets people and trouble.
- `## Quirk`: one habit the others notice.
- `## With the party`: its view of each companion at the start.
- `## Voice`: how it talks.
- `## What I play for`: the player's archetype, in the player's own voice (`bible/player-archetypes.md`); it says what they take up and when they would rather watch. A card with no archetype has `## Talk and silence` in its place: four lines, "Speaks when…", "Acts without a word when…", "Stays silent when…", "Turns to the others…" (party talk §4.5).

A card may add `## Voice in Russian`: how the character sounds in Russian, in our own Russian words, with a line or two of example speech and the words it never uses. The cards are English and a Russian run (`--lang ru`) otherwise translates the voice word for word ("my dears" becomes a grandmother's «мои дорогие»). Only a Russian run's prompt carries the section, after its language rule; an English prompt never sees it.

Any character may be played by an AI, so the human's character gets a card too. `characters/torva/character.md` is a worked example.

To make a pack, copy an existing one and change it. To load one as the table does, from a nat20-table checkout (CI does the same on every pull request):

```bash
NAT20_STUDIO=<this checkout> cargo run --release --locked -p nat20-devkit -- pack load [<pack folder>]   # no folder: every pack in scenarios/
```

The skeleton's type is `crates/nat20-table/src/pack/adventure.rs`; `scenarios/adventure.schema.json` is the editors' copy, frozen since the TS table left, so a new field is in the type before it is in the schema. A change that old packs can't read bumps `format_version`, and the game keeps reading the old version until those packs are migrated.

## A scene that is text

A scene may be one text file instead of a hand-written scene file (MAP-45, decision 0115, `docs/design/text-scenes-design.md`). The skeleton then lists the scene by its id alone, `{ "id": "s3_mill_yard" }`, and `scenes/<id>.md` holds a short header and the prose the Narrator reads:

```markdown
---
place: mill_yard
title: The mill yard
title_ru: Двор мельницы
matters: "The band holds the yard and its wheel. What the party does with a beaten goblin is theirs alone."
later: [snitt]
on_end:
  - when: surrender
    remember: snitt_yielded
  - when: ran
    remember: yard_goblin_got_away
  - when: won
    remember: yard_to_the_end
---

**Read aloud.** ...

**Who is here**

- Four goblin warriors (`goblin_warrior`): two at the woodpile (`woodpile`), two at the mill door (`mill_door`).
```

- The header holds only what the engine or another scene reads later. `place`, `title` and `matters` are required; `matters` is one or two sentences on what the people here want and what the player can get out of the scene, never an outcome, and a scene in `adventure.json` or `campaign.json` has it in its entry. `here` lists the people who stand at the opening and `later` those who may come or whom a creature may come to be; `on_end` is what the world remembers of the scene's fight: `surrender` (a foe gave up), `ran` (a foe got away), `agreed` (the two sides came to terms) and `won` (to the end: nobody gave up, ran or made a deal), and the first line that holds is the one written; `checks` holds a check a deed or coin hangs on, in the engine's scene-file type. Optional: `title_ru`, `beat`, `target_minutes`, `rest`, `light` (`bright`, `dim` or `darkness`; absent is bright, API-80), `hour` (`morning`, `day`, `evening` or `night`: the light the place is drawn in; absent is day, and where the world's clock runs, the clock says it; CON-159), `endings`, the written endings that give story XP, each `{ id, xp, remember? }` with the deed it writes (API-79; the engine's `end_scene` names one; a hand-written scene file lists them the same way, and its prose says what each is under **The ways out**, MAP-94), `finds`, the magic things lying in the scene, each `{ item, at }` with an item id and a place anchor (MAP-73: the Narrator lays it there when somebody finds it, and the prose says how it is found), and `enter`, the place anchor the party comes in by (the place's first door or edge without it). `company` and `closes` are for a pack seated by role, below.
- **Read aloud** is 80 words at most: where the characters stand, who is there, what is happening now that needs them. The player acts within half a phone screen. How they came here is one clause; the other lines and details go under What the characters can notice or Running it, and play when somebody looks, asks or acts. A second opening for another way in has 80 words of its own.
- **What people want, in place of what they say** (decision 0182). For each person the page in `prose/npcs/` says who they are, how they talk, what they want, know, fear and won't do. For the place, the scene says what can be found. For itself it says `matters`, the ways on, and the secrets with the moment each may come out. The Narrator makes the words. Write a person's words only where another scene or a roll hangs on them (an oath, a password, a promise), and no order of steps, except around a tool call that needs one. A foe has wants too: the scene says what would make them give up, run or come to terms, never that they will not. *The Silent Mill* is written so; older packs keep the lines they have.
- Everything else is sentences: who stands where ("Who is here", with the creature-list entry and the anchor in backticks), how a fight starts and can end, where the scene leads (the next scene's id in backticks). The Narrator places the creatures and names each fight's terms; the engine writes every deed. A person of `here` stands under their own id as the creature's handle, as a scene creature that is a person does, so the seat's person card finds them.
- A scene that can hold one of several kinds of creature lists them in the header's `stands`: up to three variants, each a name and at most two entries of `stat_blocks`, or none for an empty place (API-98):

  ```yaml
  stands:
    long_necks: [camel, axe_beak]
    at_the_wall: [elephant, rhinoceros]
  ```

  The prose has one part per variant, headed `**Who is here: long_necks**`, which ends at the next line that is all bold or a heading. The engine's die picks the variant when the scene loads, and the Narrator is given only that part. Name a variant's creatures nowhere outside its part, or `pack load` refuses the scene. People of `here` and `later` do not count. *The Yellow Flag* has two such scenes.
- A pack may open on a text scene: `pack places` then seats the world's table at the first scene's way in.
- The pack needs `stat_blocks` (format 2), since every creature of the scene comes from that list.
- `nat20-dev pack places` writes `scenes/<id>.json`, the bare scene of the place (its anchors and the way in); never edit it. `pack load` fails on a stale one and on a header that does not read.
- *The Silent Mill* carries `scenes/s3_mill_yard.md` beside its hand-written yard: the text of the proof (MAP-46). The Mill does not list it and plays its JSON yard; the TS table's proof that played a copy of the Mill with that yard left with the TS table (CON-56).

Format 2 adds `stat_blocks`: the creatures the DM may bring in beyond the scene files (API-33, AGT-24), each with an entry id, a stat block, a side, an optional name and what it carries. Only a pack that lists some gives the DM `place_creature` and `start_fight`; the DM names an entry, never a stat block or coin. `pack load` places each entry beside the party in the last scene, so an unknown stat block, side or item is caught before play. A format 1 pack, such as *The Silent Mill*, lists none. Whoever a text scene's `here` lists needs one too: the NPC's `stat_block` in `adventure.json` names their entry, which holds their coin, and the table stands them by it (MAP-71).

## A pack seated by role

A pack may gather the company in front of the player: the hero the player made comes to it alone and meets the others on the way (nat20-table CON-153, CON-154, CON-155; its `docs/design/prologue-party-and-handoff-design.md`). One of the four companions left the company this autumn, the one whose work is nearest the hero's, and the hero takes that seat. Who left is the *route*: `bren`, `torva`, `kit` or `ilsa`. Of the other three, one waited at Saltmouth to find a fourth hand (Kit, or Bren when Kit is the one who left) and two went ahead to the Halfway inn. Four fields say this, and a pack with none of them reads as before.

- **`company`, in every scene's header:** who of the company stands in the scene beside the hero, by role.

  ```yaml
  # one of these three
  company: []                     # the hero alone
  company: [saltmouth]            # and the one who waited at Saltmouth
  company: [saltmouth, halfway]   # and the two who went ahead
  ```

  A pack one of whose headers has `company` is seated by role, and then every scene is a text scene and every header has it. A role that stands in a scene stands in every later one. A companion who joins is in the scene and not yet met: the table keeps them out of the talk until the Narrator introduces them, a fight starts or the scene ends, so the prose says where they are met.
- **`closes`, in a scene's header:** the ids of the scene's own `endings` after which the story still goes on to the pack that follows when the whole party is down, such as a fight written to be lost. Any other end with the party down ends the table's game.

  ```yaml
  endings:
    - {id: yard_won, xp: 100, remember: yard_won}
    - {id: yard_lost, xp: 100, remember: yard_lost}
  closes: [yard_lost]
  ```
- **`then`, in `adventure.json`:** the id of the pack that follows this one at the same table, a folder beside this pack's. When the game ends in play with the hero alive, after the last scene or after an ending under `closes`, the table saves the party and opens that pack with it. Both packs have a `site` on one map, so the deeds cross with the party, and the first scene of the pack that follows stands all four companions as party creatures, since the party comes to it as the company's four seats. The hero comes to it at level 2: each scene's lowest ending, added up, gives 300 XP, and so does each ending under `closes` on top of the scenes before it.
- **`role: left`, on one entry of `npcs`:** the companion who left, met as a person. The entry has `prose` and a `stat_block` and no `person`, `name`, `name_ru` or `names`: the table gives it the name, look and pronoun of whoever left on this route, and refuses a fight that lists them. Its `id` is not a companion's, and no NPC, stat block or scene creature of the pack has a companion's id, since a party creature takes that handle when it joins. A pack seated by role needs `pronouns` on all four companions' cards, since on the route where a companion left the table plays them as a person, and `pack load` refuses the pack while one card has none. Bren's card gets his with the first such pack (*The Lodger's Birthday*); `pronouns` stays optional for a character no such pack plays as a person.

Each companion's card holds two notes for every route but its own, six in all, each under its own heading and running to the card's next heading:

```markdown
## Route torva: until the green

Torva left at Saltmouth this autumn. You have not met the new hand before the quay. ...

## Route torva: after

What stays true once the company has reached Wendford green.
```

In a pack seated by role a companion's prompt carries both notes of the route played. At any other table with a made hero it carries the *after* note alone, and at a table with no made hero neither. A paper the company reads aloud is a block of `>` lines in the scene, and an *until the green* note that sets it off repeats it word for word.

`pack load` checks all of the above with no model and then, once for each route with a level 1 hero of that trade, loads every scene in order with the party and those who join. For a pack with `then` it also reads the pack that follows: when that pack's text names a person of the world between backticks, it must have a line that names, the same way, each deed this pack's endings write and that person remembers (`remembers` in the world's `npcs.json`). A deed with no such line would come back as nothing, so the load fails and says which person and which deed.

A pack committed to this repo carries only our own text or CC-BY text (Rule 7). A private pack built from a published adventure stays outside the repo.
