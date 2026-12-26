# Hero doodles v1: one drawing per species and trade

Stas, 2026-12-18 23:36Z, on the arrivals book's closing page (the quill over the hero's name): «Тут я думаю что нам надо
сгенерировать дудлы на каждое сочетание раса + класс. Понимаю что много подумай как оптимизировать и сколько это будет стоить».
13 species x 4 trades = 52 drawings. Nothing here is picked yet, and no design line names these drawings yet.

## Round 1, the sample (2026-12-19): the kobold in the four trades
Stas picked "Проба на кобольде" on the card. FLUX 3 edit on a white sheet (`blackforestlabs/flux-3/edit-image`), the map
doodles' recipe. Prices from fal's page: $0.048 at 1k, $0.10 at 2k. Spent $0.49 (4 x 1k + 3 x 2k).

| Way | Files | Calls | Cost |
| --- | --- | --- | --- |
| 1. One call per trade, charcoal | `kobold-<trade>-v1-raw.png` | 4 at 1k | $0.19 |
| 2. One sheet of four, charcoal | `kobold-sheet-charcoal-v1-raw.png`, cut: `kobold-charcoal-v1-<trade>.png` | 1 at 2k | $0.10 |
| 3. One sheet of four, the map's grey pencil | `kobold-sheet-pencil-v1-raw.png`, cut: `kobold-pencil-v1-<trade>.png` | 1 at 2k | $0.10 |
| 4. One sheet of four, flat black ink | `kobold-sheet-ink-v1-raw.png`, cut: `kobold-ink-v1-<trade>.png` | 1 at 2k | $0.10 |

Prompts: `kobold-<job>-v1-prompt.txt`. Scripts: `sample.py` (the calls), `cut.py` (a sheet into four cleaned figures),
`mock.py` (the closing page with a figure where the quill stands). Sheets for the eye: `sample-sheet-kobold-v1.jpg`,
`mock-closing-page-kobold-wizard-v1.jpg` (charcoal, pencil, ink, in the dark page's ink).

What the sample showed:
- FLUX holds four whole figures on one sheet, none touching, and they are the same kobold four times. Separate calls give
  four different kobolds (horns, build, size on the sheet). The sheet is half the price per figure.
- Every hand came out more finished than "a few dozen strokes". The ground hatch is back although the prompt forbids it
  (FLUX's known habit, see chapter-ornaments-v1).
- The pencil sheet leaked a little brown into wood and leather.
- Charcoal and pencil are tonal, so in the dark page's light ink they read as a photographic negative (a dark coat glows).
  Flat black ink has no tone to invert and sits with the quill's weight.
- Gear is the trade templates' first arms (`characters/templates/<trade>.json`); the cleric's sign is "a plain round tin
  disc" (lesson of own-hero-face-v1).

## Rounds 2 to 4 (2026-12-19): the map's hand, and a kobold woman
Stas on round 1, 23:57Z: «Мне нравится 3 но это не похоже по стилю на дудлы карты. Работай еще и скорее всего нам
понадобится разделение по полу, давай еще варинты кобольда девушки». `round2.py` (VER=v2|v3|v4), sheets at 2k, $0.10 each.

| Round | Files | What changed | Result | Cost |
| --- | --- | --- | --- | --- |
| v2 | `kobold-he-sheet-{refs,plain}-v2-raw.png` | a cruder hand in words; `refs` adds the map's own pencil doodles (ring, bed, sheepdog) as style references after a blank sheet | refs: the map's thin light line and small figures, but the kobold turned rat-like; plain: a good lizard, still heavy and with brown in it | $0.20 |
| v3 | `kobold-{he,she-kerchief,she-beads,she-plain}-sheet-refs-v3-raw.png` | "a small crocodile's snout, no ears, no fur" | lizards again, but the sheepdog's fur got onto them, two sheets grew ears, the kerchief landed on the neck | $0.40 |
| v4 | `kobold-{he,she-kerchief,she-beads}-sheet-refs-v4-raw.png`, cut: `kobold-<who>-v4-<trade>.png` | the sheepdog out of the references; "smooth bare skin, no hatching on it"; "a headscarf like a bonnet, horns through the cloth" | clean thin pencil line, the same kobold four times, the headscarf and the beads both read | $0.30 |

Sheets for the eye: `sample-sheet-kobold-v4.jpg` (0 the map's doodles at the same scale, 5 he, 6 she with a headscarf,
7 she with beads and a long neck), `mock-closing-page-kobold-wizard-v4.jpg` (6, 7, 5 on the dark page: a line drawing
does not turn into a negative). Spent so far: $1.39.

Lessons for the batch: the references carry the hand and also their subjects' texture, so no furry reference; say what
the skin is; a mark for "she" must be a thing worn or the build, never a mammal's body on a lizard; the unmarked sheet
is the one for "he" and for "they".

## Rounds 5 and 6 (2026-12-19): satyr, gnome, elf, and dark glasses
Stas on the v4 sheet, 00:08Z: «Как дудл самый смешной номер 6, беру его. Давай добавим правило про то что дудл как
минимум должен быть забавным. Сделай пожалуйста в этом же стиле еще сатира, гнома, эльфа. М и Ж. И давай как
эксперимент добавим еще темные очки персонажу, как минимум кобольдам и гномам, но я бы дальше подумал и над остальными
героями». So: **sheet 6 (the kobold woman in a headscarf) is the pick for the hand and the tone, and a doodle must at
least be funny.** `round5.py` (VER=v5|v6; job `<species>-<he|she>[+glasses]`), the v4 recipe, sheets at 2k, $0.10 each.
Zoya has not read these prompts: one sheet a slot is still a sample, and her read comes before the batch of all thirteen.

Each species gets one thing that is funny in earnest, and "she" stays a thing worn or the build: gnome (a cap as long as
the rest of them; he a moustache wider than the face, she two stiff braids and an apron), satyr (a smug face and a straw;
he a goat beard, she a bow on each horn and a plait), elf (ears past the shoulders, chin up, eyes closed; she hair that
trails on the ground). Tall folk get gear that is too short or too small where small folk drown in theirs.

| Round | Files | Result | Cost |
| --- | --- | --- | --- |
| v5 | `{satyr,gnome,elf}-{he,she}-sheet-refs-v5-raw.png`, `{kobold,gnome}-{he,she}-glasses-sheet-refs-v5-raw.png` | elf and gnome read at once; the satyr came out as a goat standing up (a goat's head) with brown in the kilt; both gnome sheets with glasses and the kobold woman's came out heavy and shaded, and her fourth figure lost the glasses and the headscarf | $1.00 |
| v6 | `satyr-{he,she}-sheet-refs-v6-raw.png`, `{kobold-she,gnome-he,gnome-she}-glasses-sheet-refs-v6-raw.png` | "a person's head with a human face, never a goat's muzzle" and "five or six strokes for shag"; "the two lenses are the only dark thing on the sheet … every one of the four, the last one too": satyrs with a person's face, glasses on all four | $0.50 |

Sheet for the eye: `sample-sheet-v5.jpg` (`sheet5.py`): 6 the pick, 8 and 9 kobold he and she with glasses, 10 and 11
gnome he and she, 12 and 13 gnome with glasses, 14 and 15 satyr, 16 and 17 elf. `mock-closing-page-v5.jpg` (`mock5.py`):
9, 12, 15, 17 as the wizard on the dark closing page. The v5 sheets that v6 replaced are in `rejected/`.
Cut figures: `<species>-<who>[-glasses]-<ver>-<trade>.png`. Spent so far: $2.89.

What it showed:
- The hand's weight still moves from sheet to sheet (12 and 13 are heavier than 6, 11 is lighter and more childlike).
  A batch needs either 2 or 3 draws a slot and a pick, or the picked sheet 6 as a third reference.
- Dark glasses read at once and are funny on all four. **On the dark page a filled lens turns into a light disc**, since
  the page paints the pencil in light ink; the glasses need their fill kept dark by the app (or drawn as rims) there.
- A satyr needs its face named a person's, or FLUX draws a goat.

## Round 7 (2026-12-19): the dwarf, not drawn yet
Stas, 00:16Z: «Ок давай еще Дварфа очки или без и М + Ж». Prompts written (`dwarf-{he,she}[-glasses]-sheet-refs-v7-prompt.txt`;
nearly square, he a beard tucked into the belt, she a plait tucked in the same way). All four calls were refused: fal
answered 403 "User is locked. Reason: Exhausted balance". Nothing spent. Run again once the balance is topped up:
`VER=v7 python3 -I round5.py <out dir> dwarf-he dwarf-she dwarf-he+glasses dwarf-she+glasses`.

Stas, 00:17Z to 00:20Z (written in the CON-60 thread, beside a screenshot of the title page's quill): «не хватает чуть
чуть контраста что-ли или штриховки»; «Посмотри на перо оно прям сильно лучше выглядит чем эльф или сатир на темном
фоне как минимум»; «и чуть больше вайба post-dark фэнтази кобольдиха в косынке была валиколепна а вот уже гномы слишком
нежные и чуть кукольные»; «и еще форма очков может быть чуть другой не круглой а на стиле это должен быть прям аксессуар».
So from v7 `round5.py` asks for a dark, heavy line with rough hatching and strong darks, a grim worn mood with nothing
cute or doll-like, angular (he) and cat-eye (she) glasses worn as a style accessory, and gives sheet 6 as a third
reference. Still not drawn (balance): the v7 prompt files are these new words. `mock-closing-page-contrast-v7.jpg`
(`mock7.py`, no cost) shows the old figures on the dark page with the pencil pushed to the quill's weight by code.

## Rounds 7 and 8 drawn (2026-12-19 morning): the new hand on three models
Stas, 08:19Z: «и баланс сейчас ~20USD можешь попробовать новые бесплатные модели» (his screenshot of fal's free
generations: FLUX.3 Klein, Nano Banana 3). `round5.py` takes `MODEL=flux3|klein|nb3`.

| Round | Model | Files | Result | Cost |
| --- | --- | --- | --- | --- |
| v7 | FLUX 3, sheet 6 as a third reference | `rejected/dwarf-*-v7-kobolds-raw.png` | all four "dwarf" sheets are kobolds in a dwarf's cap and beard: a reference sheet gives its subject, not only its hand | $0.40, wasted |
| v8 | FLUX 3, no sheet 6 | `dwarf-{he,she}[-glasses]-sheet-refs-v8-raw.png` | grim and right in mood, but a finished tonal illustration, not a doodle; brown in one sheet; on the dark page it turns into a negative | $0.40 |
| v8 | FLUX.3 Klein (`blackforestlabs/flux-3/klein/edit-image`, `image_size` 2048, prompt expansion off) | `{dwarf,gnome,kobold,satyr,elf}-…-sheet-refs-v8-klein-raw.png`, 11 sheets | a quick dark pencil sketch with hatching, the same hand on every sheet, tired grumpy faces, angular and cat-eye glasses read as a thing worn with style; holds beside the quill on the dark page with nothing pushed by code. The kobold's headscarf became a hood and wrap, the satyr's bows are faint | 11 x $0.014 = $0.15 |
| v8 | Nano Banana 3 (`google/nano-banana-3/edit`, 2K) | `dwarf-he-…-nb3-raw.png`, `dwarf-she-glasses-…-nb3-raw.png` | clean bold cartoon, sticker-like, the cutest of the three; figure size differs between the two sheets | $0.078 + $0.098 (the response's own `usage.cost`) |

Sheets for the eye: `sample-sheet-v8.jpg` (`sheet8.py`; 6 the pick, 18 to 28 Klein, 29 and 30 FLUX 3, 31 and 32 Nano
Banana 3), `mock-closing-page-v8.jpg` (`mock8.py`; the quill, then 21, 23, 25, 28, 30, 32 as the wizard, as drawn).
Spent this morning $1.13 by the price pages; in all $4.02. Actual charges: fal has `GET api.fal.ai/v1/models/billing-events`
(cost per request), but this key answers 403; it needs a key with the BILLING preset.

## Round 9 (2026-12-19 afternoon): the whole batch on Klein, 13 peoples, he and she
Stas, 13:45Z: «Учти что у клейна на варваре иногда топор висит в воздухе а не в рук у гоероя. Очки оставляем только у
"кобольдихи"». 13:47Z: «и делай их милыми и чуть суровыми но не грустными пожалуйста». So in `round5.py` from v9: the
barbarian's axe is said to lie on the shoulder with a fist closed round the haft (`AXE`); the dark glasses are part of
the kobold woman's own words and of nobody else's; `STYLE` asks for endearing and a little stern figures and bans
sadness by name (the v8 sadness came from this thread's own words: "after the worst has already happened… underfed,
grim… tired hard faces").

Zoya read the prompts before the batch (art skill §8); her changes are in the script. Her one open point is Stas's:
the kobold woman's sunglasses are an anachronism her entry does not name (World 6 binds a person's look to the entry).
1A: a bible line that a margin doodle is a people's sign, not a person's picture (her pick); 1B: glasses only on a
kobold hero whose entry names them. The words each sheet asks for: `batch-v9-species.md` (rewritten from the script
after the batch).

Drawn: 88 sheets at 2K on FLUX.3 Klein, 88 x $0.014 = $1.23 by the price page.

| Call | Sheets | What came of it |
| --- | --- | --- |
| take 1, all 26 slots | 26 | the axe is in the hand on every sheet. Sad or old: human he and she, elf she, goblin he (this thread's own words again: "a long tired face, bags under the eyes", "drooping moustache", "dozing"). Dwarf he's fighter has a ghost of a second sword |
| takes 2 and 3, all 26 slots, with human, elf and goblin reworded | 52 | most hold. Sad: human she t2, elf he t2, dwarf he t3, dwarf she t3, halfling he t2. Another hand altogether (thin cartoon): goliath she t3, orc she t3, tiefling she t3, orc he t1. Kobold she t2 and t3: the kerchief is a hood or a bandana with no horns through it |
| take 4: human he, she; elf he, she; goblin he, new words | 5 | the human stands straight and stern; the elf dozes calmly; the goblin is young and sly |
| takes 5 and 6: dwarf he, kobold she; take 5: dwarf she ("stern, chin up, never sorrowful"; "horns through two holes in the cloth") | 5 | dwarf he t6 and dwarf she t5 stern; kobold she t5 and t6 wear the kerchief with both horns through |

Colour: Klein painted the tiefling's corks brown on two sheets (he t3, she t2) in spite of "no colour"; the contact
sheets and the cuts are made grey by code. Lenses: on the dark page the kobold woman's filled lenses still turn into
light discs (`mock-closing-page-v9.jpg`), as said in round 5: the app keeps that fill dark, or the lenses are drawn as
rims.

For the eye: `sample-sheet-v9-1.jpg` to `-4.jpg` (`sheet9.py`), 71 sheets numbered 33 to 103, one row a people, his
takes then hers, the thread's own pick first with a star and a red frame; `v9/numbers.tsv` maps a number to its file
(`v9/<people>-<he|she>-sheet-refs-v9-klein-t<take>-raw.png`, with its prompt and response beside it).
`mock-closing-page-v9.jpg` (`mock9.py`): the quill, then 101, 43, 40, 64, 83, 33 as drawn, nothing pushed.
The 17 sheets not shown are in `rejected/` (sad, another hand, the hood, the ghost sword, and the first takes of the
reworded peoples). Nothing is cut into the 104 figures yet: that follows Stas's picks (`cut.py`, grey first).
Spent on doodles in all: $5.25 by the price pages.

## After round 9 (2026-12-19, 14:26Z to 14:40Z): the cut, the grip, the jokes
- Stas, 14:26Z, card: the kobold woman keeps her glasses, "Да, набросок это знак народа" (the doodle is a people's sign).
  Bible line in Zoya's wording: nat20-studio #7 (World 6 exception + example). Her 2A is in the prompt: the glasses are
  "of cheap scratched plastic".
- Stas, 14:27Z: «нареж пожалуйста все рисунки на отдельных персонажей по одному персонажу на рисунок, не только выбранные
  но и не выбранные тобой». `cut9.py`: every sheet of round 9 cut into its four figures by connected blob (never by the
  sheet's quarters), as transparent PNGs in one ink, alpha from the stroke's darkness: `v9/cut/<number>-<people>-<who>-<trade>.png`
  (284, the sheets shown) and `rejected/cut/` (68). `hero-doodles-v9-cut.zip` holds both; `cut-overview-v9-{light,dark}.jpg`.
- Stas, 14:27Z: «откуда у гномов ворту монета? И почему персонажи держат мечи и топоры не за рукоять?» The coin was this
  thread's gag for the gnome; Klein drew it as a dummy or a beak: taken out. The grips: `HAND` said "rough stub hands,
  no careful anatomy" and the axe was laid on the shoulder by this thread's own words. From v10: "mitten hands that
  still close in a plain fist round whatever they hold"; sword "held point up in one fist, the fist closed round the
  grip between the crossguard and the pommel"; mace by the lower end of its handle; axe "held upright at the side in
  one fist … the butt of the haft near the ground". Sample `sample-sheet-v10-grip.jpg` (human he, gnome he, 2 takes,
  $0.056): the grip holds on all four sheets.
- Stas, 14:27Z, on a chroma key or a transparent ground next time: answered no to the key (green fringe on grey
  strokes, the model tints the drawing), transparency comes from the white paper by code (`cut9.py`).
- v10 redraw of all 26 slots started and STOPPED at 64 sheets ($0.90; takes 3, 4 and part of 5, in `v10/`) when Stas
  asked, 14:39Z: «Давай шутки для каждого народа и для каждого класса с варинтами и почему варвары всегда голые?» The
  barbarian is bare because this thread wrote "bare-chested in a rough hide kilt" for "fights without armour". A list
  of three variants a slot (4 trades, 13 peoples) went to him in the thread; the next batch waits for his letters.
  Not looked at yet: the 64 v10 sheets (new grip, old jokes).
Spent on doodles in all: $6.20 by the price pages.

## Rounds 11-13: the new jokes, a sample (2026-12-19, about 17:10-17:40 Jerusalem)

Stas, 15:06Z, on Zoya's read of the pasted jokes review: she does not see that this is a picture; the bird must be
bigger and seen; no visual noise (the plaster is such noise, "better no joke than a bad one"); forget the anachronism
rule for this picture, "its main job is simply to be a cute doodle at the start of a chapter".

24 sheets on Klein at 2K, $0.34 (doodles total $6.54). Peoples drawn: orc, elf (he and she), dwarf, tiefling.

- **v11** (8 sheets): the review's jokes as written. Worked at once: the orc's daisy wreath, the bow on the mace, the
  shield nailed with crossed planks, the tiefling's corks. Failed: the bird small and on the head, the beard not
  rolled, one mitten and no string, the book an ordinary book, the tiefling's pupil-less eyes a mask.
- **v12** (8 sheets): bird "as big as the elf's whole head… on one long ear, halfway along it, as on a branch" works
  but on one to three figures of four; beard "rolled up from the bottom into one fat tight roll… a spiral at each end,
  two belts with buckles" works on one sheet of two; mittens and book still fail.
- **v13** (8 sheets, the ones shown: `sample-sheet-v13.jpg`, numbers 104-111, `v13/numbers.tsv`, cuts in `v13/cut/`):
  "The same bird sits on the ear in every one of the four sketches" = the bird on all 8 figures of 2 sheets; mittens
  hang on a cord round the neck, hands bare (Klein never draws a mitten on the hand that holds the axe) = clear on all
  8 sheets; the book stands on the ground, chest high, the wizard's elbow on it = reads as a giant book on 6 of 8
  ("as thick as a tree stump" made a stump once: reword before a batch). `mock-closing-page-v13.jpg`: five figures on
  the dark closing page and on light paper at page size; the bird, the wreath and the corks read at that size.

Not from the review, the thread's own: the cleric has no shield, the hobgoblin one row of three big medals, the
goliath no bump and no plaster, the mittens on a cord round the neck, the book on the ground. Nine peoples and every
"she" but the elf's are not drawn in the new words yet.

## Rounds 14-15: no jokes, well kept, women told at a glance (2026-12-19, about 17:40-18:00 Jerusalem)

Stas, 15:34Z, on the v13 sample: the same prompts with no jokes at all, of trades or of peoples, only the miniatures
in the hand there is; what stays: the orc's daisies, the gnome's hat, the human's pack. The women did not read as
women (worst: hobgoblin, goliath). Make everyone a little more groomed (ribbons in the hair, moustaches, the dwarf's
beard): "stoics, but with a soul".

19 sheets on Klein at 2K, $0.27 (doodles total $6.81). Shown: `sample-sheet-v15.jpg`, numbers 112-124
(`v15/numbers.tsv`; cuts in `v15/cut/`).

- **v14** (8 sheets: hobgoblin, goliath, dwarf, orc, he and she): plain gear for every fit (no "too short", no "too
  big"), every people's joke taken out but the three, `_SHE` (a woman's face, a long skirt), braids with ribbons,
  trimmed moustaches, the dwarf's beard in two braids. The women read; the dwarf and both orcs are shown from this
  round. But with the jokes gone Klein slid to a thin realistic sketch on the tall peoples (the goliath an ordinary
  bald man) and "a soft jaw… a narrower waist" drew sad realistic faces.
- **v15** (11 sheets): STYLE says the proportions ("a big head, a short thick body about three heads high… never a
  realistic figure study"), the woman's line is "a rounder face with a few long lashes, the mouth a short straight
  calm line", the hobgoblin has fangs and bat ears, the goliath bold stripes on cheeks, scalp and arms. The hand is
  back. Left over: the gnome man grows a small beard against "bare shaved chin"; the human woman's pack is lower
  than her head; goliath-he t1 came out with sad brows (t2 shown).

The kobold woman keeps her kerchief and glasses (Stas's card of 14:26Z), the thread's reading of "no jokes".

## Round 16: each people's own build (2026-12-19, about 17:50-18:10 Jerusalem)

Stas, 15:50Z, on the v14 and v15 sheets: «Да орк стал карликом на обоих кстати». The v15 line gave every people one
stumpy build; the orc had been squat since v11.

15 sheets on Klein at 2K, $0.21 (doodles total $7.02). Shown: `sample-sheet-v16.jpg`, numbers 125-132
(`v16/numbers.tsv`, cuts in `v16/cut/`). The prompts whole: `hero-doodles-prompts-v16.md` (built by `mkprompts.py`).

- The shared line now only keeps the figure a doodle; a "Build:" sentence per people says how many heads tall and
  how broad. Klein undershoots: "about five heads tall" drew three and a half, "seven… legs half of the figure's
  height" drew a tall figure in another, thin hand; "about six heads tall" gives a big brute in the set's hand
  (orc-he t4, orc-she t4).
- The orc woman under the shared woman's line ("a rounder face with a few long lashes") came out with closed eyes
  and tusks on the cheeks that read as tears (t1, t2): she has her own line now (the man's face, open stern eyes,
  tusks out of the corners of the mouth, braids and a skirt).
- orc-he t3 came back as an all-black image: `has_nsfw_concepts: [true]` in the response, the safety checker's false
  alarm. A batch must check that flag and draw the take again.
- Left over: goliath-he t1 lost its stripes and has sad brows; the elf is tall and thin but his ears are shorter.

## Round 17: Stas's four sentences in the style block (2026-12-19, about 18:05 Jerusalem)

Stas, 16:02Z: add to the prompts «Every absurd detail is a perfectly sensible solution to a real everyday problem.
The character is entirely unaware of being funny. Draw them with dignity. Never exaggerate their facial expression
to sell the joke.» They are in STYLE word for word; the thread's line beside them now reads "Nothing is added that is
not named above". 4 check sheets, $0.06 (doodles total $7.08): `sample-sheet-v17.jpg`, numbers 133-136. Nothing new
was invented on them: the wreath, the cap and the pack only. Prompts whole: `hero-doodles-prompts-v17.md`.

## Rounds 18-19: the ban on added things goes, the model is asked for its own (2026-12-19, about 18:10-18:25 Jerusalem)

Stas, 16:04Z: «Nothing is added that is not named above - убери, я не против если модель добавит что-то от себя. Можешь
даже попросить это». 12 sheets, $0.17 (doodles total $7.25). Shown: `sample-sheet-v19.jpg`, numbers 137-142.
Prompts whole: `hero-doodles-prompts-v19.md`.

- **v18** (6 sheets): the ban and its list are gone; "You are welcome to add something of your own: … one small
  telling detail". Klein added nothing one can point at (a bandana where a flat cap was asked, bows on boots).
- **v19** (4 sheets): the same as an order ("Then invent one thing yourself… a pet, a keepsake, a tool of some other
  trade, an odd hat… Draw it big and clear"). Again nothing: with prompt expansion off Klein draws what is named.
- **v19x** (2 sheets, `EXPAND=1`): Klein's own prompt expansion on. It does invent, and both times the same thing, a
  bird on the shoulder (the first word of the list was "a pet"); and it rewrites the whole prompt, so the hand goes:
  the tiefling is a clean tall cartoon, the halfling a heavy dot-eyed one. The rewritten prompt is in the response.

## Rounds 20-21: Stas's own prompts, then his postures in the v19 frame (2026-12-19, about 18:30-19:00 Jerusalem)

Stas, 16:26Z: «Вот зацени», with his own rewrite of the prompts: `hero-doodles-prompts-v20-stas.md` (his file as sent).
Every hero is a person with a one-line story, told by a habitual posture and not by props; FRAME, TRADES and STYLE are
rewritten shorter. 15 calls, $0.21 (doodles total $7.46). Shown: `sample-sheet-v20-v21.jpg` (143-146 over 151-154, the
same four heroes) and `sample-sheet-v20-v21-rest.jpg` (147-150, 155-156); `v20/numbers.tsv`, `v21/numbers.tsv`, cuts
in `v20/cut/`, `v21/cut/`.

- **v20** (`run20.py`, 8 sheets + 1 black): his prompts word for word, numbers 4, 17, 13, 11 (his own sample) and 2,
  9, 12, 24. The hand changes to a thin, realistic, older figure study; faces sad or grim. The four sketches are not
  one hero: the tiefling has horns on one figure of four, the orc tusks and wreath on one, the goliath stripes on one;
  human-she's barbarian is a bearded man. The orc woman and the hobgoblin woman do not read as women. Swords point
  down, maces hang head down, axes lie on the shoulder (his TRADES has no "point up / head up / butt near the
  ground"). The halfling woman (143) is the one sheet where his character reads: a stern old innkeeper.
  Number 11 take 1 came back black with `has_nsfw_concepts: [true]`; take 2 drawn.
- **v21** (`VER=v21 round5.py`, 6 sheets): his PERSON postures for the four sample heroes (`PERSON21`) inside the v19
  frame; the v19 order to invent a thing is gone (it drew nothing, and his file says "Keep only the specified
  belongings"); "standing squarely" gives way to the hero's habit. One hero on all four sketches again, horns, tail,
  tusks, wreath and stripes on every figure, grips right, the hand back. What the postures do: the tiefling's straight
  back and lifted chin read (but he scowls); the orc's tilted head reads as a gentle gardener (take 1); the halfling's
  planted feet read, but she looks like a girl, not a middle-aged innkeeper; the goliath's bowed head and bent knees
  read as a sad stooped man and cost him his height on both takes: a towering people and a bow do not fit one
  thumb-high figure. Both orc takes are 3.5-4 heads tall, not six.
- Fixed on the way: the halfling still said "the same face, pot and build … pot to boots" from the joke rounds
  (v14-v19); from v21 "curls" and "head to bare feet".

## Round 22: the merge on the tiefling and the orc, and v16-v22 side by side (2026-12-19, about 19:00 Jerusalem)

Stas, 16:45Z: «да, давай проверим на тифлинге и орке сейчас и сделай мне сравнения между всеми промптами начиная с
v15», then «Сравнение картинок по промптам начиная с в16». 19 sheets, $0.27 (doodles total $7.73). Shown:
`compare-v16-v22-tiefling-orc.jpg` (`sheet22.py`): tiefling he / she and orc he / she, one row a version, every sheet
on take 1, so only the words differ (v20 orc-he is take 2, take 1 was black).

- **v22** (`VER=v22`): postures for the tiefling woman and the orc woman from his cards 18 and 12; the tiefling's face
  told calm ("wary" drew a scowl); "at his full height" for the orc. The thread's own changes to his cards: the
  tiefling woman leans forward with her head up (not "bends at the hips"); the orc woman keeps braids and skirt, not
  "close-cropped grey hair".
- What the rows show: v16, v17, v18 and v19 are the same picture on one seed, so the words about "add your own" and the
  four "Every absurd detail" sentences move nothing. v20 is another hand and another set of people. v21 and v22 are
  the v19 hand again; what moves is the face and the hair: the tiefling stops scowling, the tiefling woman becomes a
  warm round nanny with a bob and corks (she smiles with shut eyes: "laugh lines", "eyes warm"). The orcs' habits
  (head to one side, hip out) do not show on this seed, and the orc is about four heads tall on every row.

## Round 23: the batch and the matrix "hero x trade" (2026-12-19, about 19:10-19:40 Jerusalem)

Stas, 16:54Z: «Берем 22 промпт и генерируем оставшиеся листы потом режем их на матрицу "герой" x "классы"».
`VER=v23` = the v22 frame with the other 22 cards of his file carried in (see the block's comment in `round5.py` for
where the thread changed his words: bent postures told with the head up, cropped women keep braid and skirt, the
elf's bird in the v13 words). Prompts whole: `hero-doodles-prompts-v23.md`. Zoya read them before the batch:
`zoya-read-v23-2026-12-19.md` (her page `zoya-page-v23.md`); her points (iron cap = Gritch's, the halfling's pot = the
mill-yard goblin's kettle and the roadfolk, the bird = Mother Sedge's crow, the pack's pot) were NOT applied: the items
are Stas's own cards, and they go to him with the matrix.

- 74 sheets, $1.04 (doodles total $8.77): 26 heroes x 3 takes in `v23/` (take 1 of the tiefling and the orc is the v22
  sheet, the same prompt word for word). No black sheets.
- The thread's pick, one sheet a hero: `v23/picks.tsv`. The orc man is the v21 sample sheet (number 154): on all three
  v23 takes he is grim or sad, and 154 is the one where the gardener reads.
- `matrix23.py`: the picked sheets cut into `v23/matrix/NN-people-who-trade.png` (104 transparent PNGs, one ink),
  every take cut into `v23/cut/`, the matrix on two pages `hero-matrix-v23-1.jpg` (heroes 1-14) and
  `hero-matrix-v23-2.jpg` (15-26), and `hero-doodles-v23-matrix.zip`.
- What the batch shows: one hero on all four figures on every picked sheet; women read as women. About one take in
  three is sad or in another hand (as before). Postures that read: human woman looking up under the pack, halfling
  under his pot, dwarf song leader with his chin up, gnome auctioneer, elf with the bird and shut eyes, tiefling,
  goblin woman peering sideways, kobold squinting. Postures that do not read at this size: the ferryman looking back,
  the satyr's pointed hoof, the hobgoblin conductor's elbow, the goliath woman's diagonal (it reads on take 3 only,
  which is angry and in another hand). Tall peoples are still 3.5-4.5 heads: the elf is not tall and thin.

## Rounds 24-25: Stas's fixes on the matrix (2026-12-19, about 21:00-21:25 Jerusalem)

His words on the v23 matrix, in order: 19:01Z the elf woman reads as a kerchief or bald, a stately long-haired lady and "a little epic for the elves";
19:07Z the goblins failed (his face is not a goblin's, her posture is odd), the satyr woman leans forward too far, the corks come off the tiefling
woman's horns, regenerated barbarians bare to the waist and never in rags, the dragonborn woman's face reads as a cow, the kobold man squints
and gets classic thick-framed dark glasses (described by shape, no maker's name in the prompt); 19:13Z "the old ones need no redrawing";
19:14Z "if something was generated, add it to the matrix".

- `VER=v24`: elves grave and stately, long loose hair, a thin plain circlet; six sheets in `v24/`.
- `VER=v25` (current): the barbarian's dress for every people (he: bare to the waist, a neat hide kilt on a broad belt; she: a short sleeveless
  fur top and a knee skirt; "nothing ragged or torn"), goblins rewritten (big head, long hooked nose, wide mouth, bat ears; he a comb-over,
  she straight with only eyes and one ear turned), satyr woman upright in a knee skirt, tiefling woman without corks, dragonborn woman's long
  narrow snout and swept-back horns, kobold man's glasses. Prompts whole: `hero-doodles-prompts-v25.md`.
- Drawn on v25: the eight fixed heroes (three takes; goblin he a fourth, take 3 came back black with the false nsfw flag). The thread's picks:
  elves take 1, goblin he 4, goblin she 3, satyr she 3, tiefling she 1, dragonborn she 2, kobold he 1 (`v25/picks.tsv`).
- `swap25.py`: asking Klein to edit a drawn sheet and change only the barbarian does not work (the sheet comes back nearly as it was);
  results in `v25/swap-test/`.
- Before his 19:13Z stop the thread had started redrawing the old heroes for the new barbarian: 45 sheets were already drawn, kept in
  `v25/not-asked/` (16 heroes, none for the hobgoblins). On his 19:14Z word they go into the matrix as a second row.
- `matrix25.py` cuts the first rows into `v25/matrix/` (104 figures); `matrix25b.py` cuts one take per old hero from `v25/not-asked/` into
  `v25/matrix-new/` (64 figures, `v25/picks-new.tsv`) and draws `hero-matrix-v25-1..3.jpg` (heroes 1-8, 9-16, 17-26; a green second row
  "новый лист" under each old hero that has one). `hero-doodles-v25-matrix.zip` carries both sets.
- What the second rows show: on one seed the new sheet is nearly the same hero with another barbarian. Bare to the waist came out for the orc,
  goliath, tiefling, satyr, gnome and kobold men and the elf; the human, halfling, dwarf and dragonborn men got a neat shirt and kilt instead.
  The gnome man's new sheet grew a beard; the goliath woman's new sheet smiles and wears a fur coat.
- Cost: v24 6 + v25 70 + swap test 4 = 80 calls, about $1.12; doodles total about $9.89.

## Round 26: solid shields (2026-12-19, about 21:45 Jerusalem)

Stas 19:41Z, pinned on the kobold man's fighter in the matrix: "the shields are holes". Klein had drawn the shield of v25 take 1 as a hoop
round the arm (the cut was faithful). `VER=v26` (current) adds to every fighter's and cleric's shield: "a solid full disc of planks seen from
its front, shaded all over, that hides the arm and the body behind it; never a hoop, never an empty ring". Kobold man redrawn, three takes in
`v26/`, all with solid shields; take 1 picked (the same kobold as v25 take 1, bare-chested barbarian) and put into `v25/matrix/`, the pages and
the archive. 3 calls, $0.04; doodles total about $9.93.

## Round 27: the goblin man's face from the Mill's goblin avatar (2026-12-19, about 21:50-22:00 Jerusalem)

Stas 19:43Z, pinned on the goblin man's cleric: the face "turned into a beak", find the Mill goblin's avatar and redraw it in the
character's style; "only for him, she looks great". `VER=v27` (current): for `goblin-he` alone the drawn avatar
(`portraits-drawn-v1/avatar_goblin.png`, grey, cropped to the face) goes in as a fourth image, the prompt's lead says to copy only the
face (not the kettle, the clothes, the grin, the paint), and his face is told in words too (`SPECIES["goblin"]["is_he"]`: broad wrinkled
face, bulging uneven eyes, a fat drooping nose, wide mouth, ragged ears). `NOFACE=1` keeps the words and leaves the picture out.
- With the picture (3 takes, `v27/`): the avatar's face on all four figures in the pencil hand. Take 1 picked for the matrix (calmest
  smile, bare-chested barbarian); take 3 is nearest the avatar but grins with all its teeth.
- Words only (2 takes, `v27/words-only/`): a bald smiling little old man with small ears, not a goblin. A face reference works on Klein
  where words do not (unlike a drawn sheet as a style reference, which it copies whole).
- `sample-sheet-v27-goblin.jpg`: the avatar, the sheet he pinned, takes а/б/в, one words-only sheet. 5 calls, $0.07; doodles total about $10.00.

## Rounds 28-30: the goblin man after the goblin woman, dressed in hides and bones (2026-12-19, about 22:00-22:15 Jerusalem)

Stas on round 27: 19:52Z "words only is already better, but closer to the goblin woman and our common style"; 19:53Z "take б [v27 take 2] as
the base if you can bring it to the goblin woman's face"; 19:54Z "his clothes do not suit a goblin: they would rather use parts of animals,
closer to voodoo in feel than to old England".
- `VER=v28`: no portrait, his face in words after her drawn face (wide flat face, small nose, a tooth at each mouth corner, huge ears).
  3 takes in `v28/`: nearer the common hand, but small ears, a little man with pointed ears.
- `VER=v29`: the face reference is the goblin woman's own head, cut from her picked sheet (v25 take 3, the cleric), with a lead that
  says "her brother: the same kind of head; no bun, no earrings, no lashes". 3 takes in `v29/`: her face on him, the same hand. Take 1
  still drew lashes. A face crop of a drawn figure works as a face reference (a whole drawn sheet as a style reference does not).
- `VER=v30` (current): his own dress (`SPECIES["goblin"]["gear_he"]`, a people's dress overriding the fit's gear): a jerkin of stitched
  hide with rib bones sewn across the chest, a hide shield with feathers, feathers on the mace, a hide coat with a fringe of bones and a
  staff topped with a small animal skull, a kilt of furs and tails; in all four a necklace of big teeth and a bird skull at the belt.
  The trades' signs stay (sword, mace + disc, staff + book, greataxe). 3 takes in `v30/`. On takes 1 and 2 the mace turned into a stick
  with feathers (the trade's sign lost); take 3 keeps the mace and is in the matrix. Next time say "a mace with a round iron head, the
  feathers tied to the handle under it". Zoya has not read these words. The goblin woman keeps her v25 sheet and dress.
- `sample-sheet-v30-goblin.jpg`: her sheet, v29 take 2, a v28 sheet, v30 takes 1-3. 9 calls, $0.13; doodles total about $10.13.

## Rounds 31-32: the goblin man's look and hair, the kobold man's axe arm (2026-12-19, about 22:05-22:20 Jerusalem)

Stas 20:02Z: "The goblin, he is good! Work on the look: the eyes look two ways, he is not focused. The hair in the goblin classic: a small
mohawk or an asymmetry, shaved temples, not slick." And, pinned on the kobold man's barbarian: "a broken arm here".
- `VER=v31`: goblin man's hair = shaved sides and temples, one short stiff strip standing along the skull; the look "both eyes point the
  same way, straight at the viewer… never cross-eyed, never wall-eyed"; the cleric's mace "with a big round iron head, feathers tied to
  its handle just under the head" (the head is back on all three takes). 3 takes in `v31/`; take 3 in the matrix (take 1 drew lashes).
- `VER=v32` (current): kobold man's barbarian holds the axe "round the middle of the haft at the height of his chest, the elbow bent, the
  arm drawn simply and whole" (`SPECIES["kobold"]["gear_he"]`); "the lower end of the haft" had put the fist by the hip on v26 take 1.
  3 takes in `v32/`; take 1 in the matrix (the same kobold, solid shields, the arm whole).
- `sample-sheet-v32-goblin-kobold.jpg`. 6 calls, $0.08; doodles total about $10.21.

## The reference set in nat20-studio (2026-12-19, about 22:15-22:30 Jerusalem)

Stas 20:09Z: collect every result ever drawn into an archive and save it in the studio as references. `build_refs.py <out>` builds the
set: all 495 sheets as JPEG 1280 px wide with their prompts (`rounds/<round>/`), the review sheets, the prompts files, the scripts, this log
(`LOG.md`), and the picked figures at full size (`picked/`, `picked-new-sheet/`); about 170 MB. Left out: the 2K PNG originals (2.3 GB,
they stay here), other rounds' cut figures, response.json, zips, the pasted jokes review. In the studio it is `references/hero-doodles/`,
nat20-studio #9 (branch `studio/hero-doodle-references`). The same set as a zip: `hero-doodles-references-2026-12-19.zip`.

Later the same evening: Stas said the pasted jokes review is his own (20:19Z), so both jokes-review files went in; he merged studio #7
and #9; on his 20:20Z ask the 2K PNG originals went into Git LFS (`originals/<round>/`, `.gitattributes`, `.lfsconfig` with
`lfs.fetchexclude` so a clone downloads none of them) and on his 20:24Z "do not forget all the prompts" the current words whole
(`hero-doodles-prompts-v32.md`) and nine prompts missing beside unshown early sheets: nat20-studio #10, the same branch.
`ORIGINALS=1 python3 -I build_refs.py <out>` copies the originals.

## Round 33: the looks of the eight new trades (2026-12-26)

Stas, 2026-12-24: twelve trades in the book, the drawings by look and not by trade ("12 классов, рисунки по облику"). Paladin wears the
Fighter's figure, Sorcerer and Warlock the Wizard's. Four looks are new: `leather` (Ranger and Rogue), `bard`, `druid`, `monk`; 26 heroes,
104 figures, one sheet of four per hero.
- `looks33.py`: the words are `round5.py`'s at `VER=v32`; only what the hero wears and holds changes. Take 1 uses the seed of the sheet the
  hero was picked from, and the last reference picture is that hero's own drawn head, so the new figures are the same person as the old four.
- Zoya read the words before the batch. "Druid fails. Raised sickle plus tied bundle says harvest hand": the bundle became one living
  branch. "Leather is fine. Hood down and an open bow say scout, not poacher." "Bard is fine. The lute carries it; no jester." "No clash
  with Wend or the bible." Her smaller notes went in (`MENDS`).
- The monk's first pose, an open palm held out, read as a host asking guests in; two wound fists in a quiet guard instead.
- 26 heroes, three takes each; five for the goliath man, the tiefling woman and the goblin woman. `rounds/v33/`. Round 34 replaced all of them.
- The 2K originals of this round are not in Git LFS; `rounds/v33/` has the 1280 px copies, prompts and seeds.

## Round 34: the same four looks in action (2026-12-26)

Stas, on round 33: the monks' stance is not a martial arts professional's; make sure the hero holds the bow correctly or is even drawing the
string; every pose should look as if the hero is about to act. Bow or crossbow, by the rules: SRD 5.2.1 gives the Ranger a longbow and
the Rogue a shortbow in the starting kit, a crossbow to neither, so the bow stays.
- `looks34.py`: people, dress, hand, faces and seeds are round 33's; the four poses are new, and the sentence about each hero's standing
  habit is gone. Archer side-on, the string pulled to the jaw; monk in a long low stance with two fists; bard with a foot up for the beat;
  druid in a lunge with a living branch and the sickle drawn back.
- An open front hand on the monk was drawn as a wave, a stop sign or a knife in every try. Two empty fists read at once.
- Zoya read the words before the batch: "Monk fails. 'Blade of a knife' gets drawn"; "Druid half fails. Flying leaves are fireworks; the
  big sickle says reaper"; "Leather reads"; "Bard reads. A high knee risks a jester"; "No bible clash". All answered in the words, and her
  notes on each people's build (tails clear of the back leg, no boots on a satyr, the string in front of a long ear) are `BODY` and `HERO`.
- 26 heroes, three takes each; five for the human woman, both orcs and the tiefling woman, eleven for the dwarf man, whose beard hid the
  drawing hand until the words put his fist in front of it (takes 6 to 11 have that sentence). 94 sheets. `rounds/v34/`.
- Picked figure by figure, not sheet by sheet: `picked-looks/picks.tsv`, review sheets `contact-sheets/hero-looks-1..3.jpg`.
- The 2K originals of this round are not in Git LFS either.

## Round 35: the bard and the druid on both feet, and every hero at one size (2026-12-26)

Stas, on round 34: "can the bard and the druid stay on two feet, and note that the pictures differ a lot in size now, the druid is much
smaller than the rest"; "the ask was that they are about to act, not acting: the moment before the movement"; "the monk is good, by the
way, leave him as he is".
- `looks35.py`: only the bard and the druid, two poses of each on a sheet; people, dress, hand, faces and seeds stay. Both feet flat and wide
  apart, the weight low. Bard: the hand just above the strings, the chin up. Druid: the branch at the top of its swing, the sickle drawn back.
- Standing straight with the hands at rest read as a portrait. The bard's arm swung high above the lute was drawn as a wave or as a third
  arm on three sheets of five; the hand close above the strings holds.
- 26 heroes, three takes each, 78 sheets, and 18 trial sheets that are not kept; the dwarf man's first take came back black. `rounds/v35/`. Picked figure by
  figure: `picked-looks/picks.tsv` now names the round, the take and the sheet's left (a) or right (b) pose. The archer and the monk are round 34's.
- One size: the bake stretched every figure to 396 px whatever stood in it, so a raised sword or a lunge made its hero smaller. `size35.py` finds the
  hero's drawn head in all eight figures and measures crown to sole; `bake.py` draws all 208 at one stature, 322 px of the 396, soles on
  the lower edge. The old four looks are baked again for it; their drawings are the same.
- The 2K originals of this round are not in Git LFS either.
