---
place: beast_ship_hold
title: Feeding time
title_ru: Пора кормить
matters: "The mate sits on the last full bin because it is for the voyage, and the girl wants the hold fed tonight. The player decides whose stores go, and who goes within reach of the pens."
beat: fight
target_minutes: 25
hour: night
here: [ships_mate, quarantine_clerk, loras_girl]
later: [lora]
light: dim
stands:
  the_high_shelf: [lion, polar_bear]
  the_long_aisle: [allosaurus]
  the_wet_berth: [hippopotamus, plesiosaurus]
endings:
  - id: broached_the_stores
    xp: 100
    remember: broached_the_stores
  - id: fed_from_ashore
    xp: 100
  - id: left_the_bins_full
    xp: 100
    remember: left_the_bins_full
---

# Scene 3: feeding time

**Read aloud.** It's dark outside the hatch. Two of the three feed bins lie tipped over in the lamplight, and there are holes in the bottom.

The mate is sitting on the lid of the third. "They've had nothing," says the girl behind her, a pan against her belly.

"That's for the run north," says the mate. "Open it tonight and we'll lie here with a fair wind up our backsides till somebody buys it all over again."

**What the characters can notice**

- The two cages by the ladder have their heavy shutters down. Past them a stout cross door closes off the feeding aisle. Its hook is on the ladder side.
- Each pen has a feeding tray up on a shelf, and each tray has a cord that runs back to the lamp. Pull the cord and that pen gets its supper. The girl has chalked the shape of a dish over each. When the lamp swings, their shadows move one cord along.
- Somebody has put down the clerk's first try at the list to stand on, where the grease is. His handwriting comes off on the soles of boots.

**Who is here**

- The mate (`ships_mate`) at the bins (`feed_bins`), the girl (`loras_girl`) on the ladder (`hatch_ladder`). The clerk (`quarantine_clerk`) at the cross door (`cross_door`) with the fair copy. He can see the bolts along the aisle. He can't see the shelf.

**Who is here: the_high_shelf**

- A big tawny cat with hair all round its face (`lion`) in the left pen (`aisle_left_pen`), lying up on its own ledge, chin level with the tray. A foreleg hangs through the feeding gap nearly to the floor. The tray's handle has deep cuts in it, side by side.
- A white bear (`polar_bear`) in the right pen (`aisle_right_pen`), standing on its hind feet with its forefeet against the bars. Its nose is under the other tray, and the tray has come up out of its runners. Pull that cord now and nothing will slide.

**Who is here: the_long_aisle**

- A head big enough to take a man across the middle (`allosaurus`) comes down over the top of the end pen (`aisle_end_pen`). It stands on its hind legs with its tail stretched out behind it. Its little forelegs don't reach the shelf. Its jaws do. Half of the last tray is still there, and the cord comes back with nothing on it. Everybody on the ladder side has taken a step back, and the clerk has let go of the door. The girl has the pan up in front of her in both hands.

**Who is here: the_wet_berth**

- A brown back in the wet straw of the left pen (`aisle_left_pen`). The mouth of it (`hippopotamus`) opens till the lower teeth stand almost upright. There's a crushed iron bowl in the straw. The bolt of this pen is jumping in its staples, and it can be heard from the ladder.
- In the right pen (`aisle_right_pen`) a little head on a great length of neck (`plesiosaurus`) comes up out of a bath let into the deck and follows the light along the boards. Its teeth have met through a piece of old netting on the rail.

**Running it**

- The question is whether supper goes out, out of whose stores, and who goes past the cross door to free what's stuck. Something is: a tray, a cord or a bolt, as the beasts here have made it.
- One try settles what's stuck. If it fails, it's still settled, and it costs something: the tray drops, or the cord snaps and the tray comes down with it, and the noise sets off the whole hold; or the bolt goes home bent and won't draw again till there's a smith. Never ask for a second roll on the same tray, cord or bolt, and never leave anybody holding one shut while the rest talk.
- The mate won't be talked off the bin with a promise. She'll get up for whoever goes on deck first and tells the hands they'll lie here a day longer than the flag. "I told them we'd sail the hour it came down."
- The hold's lot from the shore supplier is 6 gold pieces, and nobody has to go up for it. The clerk is the one who may put coin in the drawer. If whoever buys gave him the 6 in the yard (`give`), never ask again: the tub comes down at once. Otherwise he comes over, they give it to him here, one `give` from the buyer's purse to his, and it's done. The coin stays with him: the drawer has it from him on his way out. The tub of cut fish and roots came out in the harbour boat with him, and it has been standing by the hatch in case anybody paid. He shouts up, and it comes down on a rope. The company's own food would do for one pen, not for all of them.
- The harbour boat is waiting to take the clerk back. When the talk has gone round once with no supper settled, a voice from the deck says so. The next time, the clerk puts the cap on his ink. "Fed or not fed? I have to write one or the other." Ask the player. Answer a question first, then take what they do next as the answer.
- Trays, cords and the shelf can be worked from the ladder side. Going into the aisle puts somebody in reach of a pen. Show what could reach them before they step.
- A fight starts when somebody attacks, or goes on past a warning into a beast's reach, or when a bolt gives way because nobody saw to it. The people on the ladder side can shut the cross door. It ends when the door is hooked, or the beast has its supper.
- If the party falls: the girl hooks the cross door and the mate opens the bin.

**If it happened**

- If `signed_the_keeper_off`: Lora comes down to show where the runners stick. The clerk writes it down and blows on the ink. "Tiger, one. Keeper, one. Same bed."
- If `caged_the_keeper`: the clerk ticks the list. "That's the beasts done. Now I'm a keeper short." The girl puts her hand up. "I know one. You'll have to let her out, though." If the company goes to her cage, Lora looks at whoever opens it, and at their hand. "Thumb outside, darling." Out for the night, she works beside them. She goes back in after.
- If `left_the_hold`: the clerk, in his shirtsleeves, finds whoever went up first. "You were nearest the ladder," he says. He gives them his place at the door. Lora is behind the right-hand shutter by the ladder and answers if she's spoken to.
- If `killed_lora`: the girl comes down and puts the dish of liver back in the empty cage. "Thumb outside the bolt, darling," she says, the way her mother said it, and shuts it. She takes the pan back to the ladder. The clerk has to ask her which cord is which.
- If `sold_the_beasts`: the mate has asked the girl to come and do the feeding when she shows her beast. The girl is still thinking about it.
- If `opened_the_land_gate`: nobody's been to the spring since. There's one bucket, and the hands and the pens want it.
- If `left_the_pens_shut`: the yard is loud enough to hear down here. The girl wants some of whatever goes out tonight sent up there.
- If `bought_the_feed`: it's quiet overhead. "They've stopped," says the girl.

**The ways out**

The scene is over once supper has reached one pen, wherever it came from, and what's stuck has had its one try or been left, or once they've said there won't be any. The girl pulls the other cords in the same breath. Don't play out each pen. If only the company's own food went out, it feeds that one pen: the girl leaves the other cords alone, and the ending is `left_the_bins_full`.

- `broached_the_stores`: anything out of the bin went to a beast, as supper or as bait.
- `fed_from_ashore`: they're fed on something else, and the bin stays shut.
- `left_the_bins_full`: they aren't fed.

All of them go on to `yf4_the_quay`. The clerk takes the company back in the harbour boat, and the mate and the girl with them, and Lora too if `signed_the_keeper_off`. If `left_the_hold`, he has her brought along for a fresh count, and she stays in the boat.
