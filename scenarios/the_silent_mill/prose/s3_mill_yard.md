# Scene 3: the mill yard

**Read aloud.** The mill gate stands open on a cobbled yard: a woodpile, a kennel with its chain run out and no dog on it, a stone trough, and the great wheel hanging still in its race, dripping. The mill door is ajar, and nobody comes out to see who is at the gate. Then what you took for a heap of sacks by the kennel gets up: a wolf, hackles raised, head low, and two more behind it. On top of the woodpile two goblins come up onto their knees, and one shouts; from the mill doorway, two more answer.

If `party_ambushes` is set, replace everything from "Then what you took" with: "By the kennel lies what looks like a heap of grey sacks. Nobody has seen you yet. A goblin on the woodpile is picking its green teeth with a splinter off the woodpile."

If this scene follows `s5_mill_cellar`, read this instead of all of the above: Daylight, and the smell of wet wood. The fight below carried up through the boards, and the yard's band has turned to the mill door: three wolves up by the kennel, two goblins crouched behind the woodpile with arrows on the string, two more either side of the door. The sluice gate hangs above the still wheel. Wenna pulls at your sleeve toward it: "I dropped it. It has to go up, or the wheel stays dead and the village thinks I am too."

If this scene follows `s5_mill_cellar` and the sluice is already up, keep the paragraph above as far as "two more either side of the door", and end it so: The wheel is turning, and over the noise of it nobody has heard you yet. Wenna's lips move: she is counting goblins.

If Wenna died in the cellar, stop at "above the still wheel", or at "nobody has heard you yet" if it turns. The sluice is the party's to raise or leave.

**What the characters can notice**

- Goblins at the woodpile and the mill door, wolves at the kennel. Green-stained teeth: the Nettle Tooth band.
- The woodpile is stacked higher than a man, and its top is trampled flat.
- The stone trough is waist-high and full of water: a body can crouch behind it.
- The sluice gate above the wheel is down, let down neatly, its chain hooked, nothing broken. That is why the wheel is still: someone who knew the mill stopped it.
- No sign of anyone from the mill in the yard.

**Who is here**

- Four goblin warriors (`goblin_warrior`): two at the woodpile (`woodpile`), two at the mill door (`mill_door`).
- Three wolves (`wolf`) at the kennel (`kennel`).

**Running it**

- **The fight asks:** the archers on the woodpile, or the wolves at your throat?
- **If the party falls:** the Nettle Tooth keep the mill, its grain and Wenna, and Wendford goes on listening for a wheel that does not turn.
- Start `yard_fight` as soon as anyone attacks, or as soon as the goblins see the party, unless the party stays outside the gate and only talks: words from outside the gate do not start it, seen or not, with the ambush or without. If `party_ambushes` is set (the scouting on the road succeeded), start it when the party acts: the goblins and wolves are the surprised side. The party is never the surprised side. With the ambush, say its cause aloud on the party's first strike: the goblin on the woodpile is still watching the lane. If a spell was said aloud and the Stealth check for it failed, the ambush is gone: before anyone rolls Initiative, say what had earned it and what lost it (the goblin on the woodpile takes the splinter out of its teeth and turns its head).
- **Back from the gate.** Until `yard_fight` starts, the lane is open behind the party, and nobody in the yard comes out past the gate after them. The mill road is already played and does not load again, so tell the walk here, without a `move`: back by the boundary stone, down to the river and up under the alders to the millrace door. The door is low and barred on the inside, the bar out of reach through the planks; through them, a goblin coughing and, further in, the quern (silent if the cellar is warned). If they have not heard that before, hand the turn back once they have. Forcing the door makes noise and warns the cellar whether the bar gives or holds: remember that the cellar is warned. If it gives and they go through, load `s5_mill_cellar`. If it holds, they can try the door another way or come round to the gate again.
- The goblins yell to each other in Goblin and shoot from the woodpile. The wolves don't wait for an order: they come in low, from both sides. Nobody runs.
- The fight can end by surrender when at most one of the yard's goblins and wolves still stands. Only a goblin gives up: the last one can throw down its bow and its blade, flatten itself on the cobbles with its hands open, and beg in a few broken words the party understands. When it throws them down, `drop` its `scimitar` and its `shortbow`: they lie on the cobbles at its feet. End the fight by surrender only if the party accepts it, and only then is that goblin Snitt (`snitt`); a goblin killed after begging stays nameless. A wolf never gives up: never offer a wolf's surrender, and if the last one standing is a wolf, the fight goes on to the end.
- Before the cellar, a spared goblin can answer here. Use Snitt's one interrogation across both rooms (`prose/npcs/snitt.md`). If he asks to talk inside and the party agrees, `remember` the question and where he owes them an answer. A character may tie him here with a rope or Manacles of their own; the post's rope is still inside.
- Snitt's blade lies where he threw it. Anyone within 5 feet can `pick_up` it once the fight is over; Snitt takes it back only as his page says (`prose/npcs/snitt.md`). Whoever takes it has it on their sheet. Nobody taking it leaves it in the yard, and nothing is written.
- The chain is within reach. When someone raises the gate, the wheel starts. `remember` who did it and when. The village already noticed the silence. Water on the blades alone tells nobody who pulled the chain.
- The scene ends when the fight is over with the party standing and the party goes in through the mill door after Wenna, on to `s4_captured_goblin`. A goblin that surrendered and was spared comes with them as their prisoner; one let go or killed is simply gone.
- The scene ends when a party that turned back from the gate forces the millrace door and goes through, on to `s5_mill_cellar`, coming in by the back door: the cellar warned, the yard's band unfought above them, no prisoner.
- **After the cellar.** Out of combat, `move` the party to the mill door (`mill_door`) if they came up the stair, or to the wheel (`mill_wheel`) if they came round by the race: then they are behind the band. Start the fight as soon as the party is in the yard. The engine decides surprise from `party_ambushes`; if it gives it, tell it as the band watching the door for them while they came round the other way. Wenna (`wenna_thorne`), brought in with the party, takes no part, and the band never strikes at her; a careless blow or spell of the party's can hurt her, as in the cellar. Alive when the fight ends with the party standing, she gets the sluice up if nobody has raised it yet; if she died, here or below, the sluice is the party's to raise or leave. If she dies here, once the fight is over ask once who carries her, or whether she stays, and `remember` it. A captive brought from the cellar stands where the party left them and takes no part.
- **If the party falls** (after the cellar): the Nettle Tooth take Wenna back down to the quern, and the mill stays theirs. If she is dead, tell only the mill.
- After the cellar, the scene ends when the fight is over with the party standing, on to `s6_wrap_up`, not `s4_captured_goblin`, and the wheel turns as they go if the sluice is up. Stepping into the storeroom and back is told here. A goblin that surrendered and was spared is the party's to tie up, bring or let go; one killed is simply gone. The rope for tying him hangs on the storeroom post: when someone steps in to fetch it, `place_item` item `rope`, handle `rope`, at `mill_door`, and they `pick_up` it there before tying him. A character may tie him with a rope or Manacles of their own instead.
- The scene ends when the whole party is down: no next scene; tell the loss line, and the quest ends.
