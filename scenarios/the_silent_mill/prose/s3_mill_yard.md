# Scene 3: the mill yard

**Read aloud.** The mill gate stands open on a cobbled yard: a woodpile, an empty kennel with its chain run out, a stone trough, and the great wheel in its race, dripping and not turning. The mill door is ajar. Then a heap of grey sacks by the kennel puts up its ears, and three wolves are on their feet. On top of the woodpile two goblins kneel up with bows in their hands, one of them yelling a warning, and two more goblins yell back from the mill door.

If `party_ambushes` is set, replace everything from "Then a heap" with: "By the kennel lies what looks like a heap of grey sacks, and it is breathing. Nobody has seen you yet. A goblin on the woodpile is picking its green teeth with a splinter."

If the party comes up from the cellar, read this instead: Daylight, and the smell of wet wood. The yard's band has heard the fight below and turned to the mill door: three wolves up by the kennel, two goblins crouched behind the woodpile with arrows on the string, two more on either side of the door.

Add that Wenna is with them, if she is. With the sluice down, the gate hangs over the still wheel. With it up, the wheel is turning, and over its noise nobody has heard them yet.

**What the characters can notice**

- The woodpile is stacked chest-high and its top is trampled flat. The stone trough is full, and a body can crouch behind it.
- The sluice gate is down, let down neatly, its chain hooked, nothing broken: somebody who knew the mill stopped the wheel. When somebody raises it, the wheel starts, and the village will hear. `remember` who.
- The teeth are stained green: the Nettle Tooth, from the hills.

**Who is here**

- Four goblin warriors (`goblin_warrior`): two at the woodpile (`woodpile`), two at the mill door (`mill_door`). They want to hold the yard until the grain is ground, and then to go home. They are more afraid of Gritch than of strangers, until strangers turn out to be worse.
- Three wolves (`wolf`) at the kennel (`kennel`), hungry, and nobody's pets.

**Running it**

- **The fight asks:** the archers on the woodpile, or the wolves at your throat?
- **If the party falls:** the Nettle Tooth keep the mill, its grain and Wenna, and Wendford goes on listening for a wheel that does not turn.
- Start `yard_fight` when anyone attacks or the goblins see the party in the gate. Talk from outside the gate starts nothing, and nobody in the yard comes out after them: the party may walk away, round by the river to the millrace door too (`s2_mill_road` says what is there), and through it on to `s5_mill_cellar`. With `party_ambushes` the party starts it, and the band is surprised unless something the party did was heard first. The party is never the surprised side.
- **A goblin that gives up.** At the latest, the last one left standing on the band's side throws down its blade and bow; `drop` its `scimitar` and `shortbow` where it stands. The first one the party spares is Snitt (`snitt`), and his page says what he wants. He can be asked here or inside, once. To tie him takes somebody's own rope or Manacles, or the rope from the post inside.
- **A goblin that runs** makes for the hills with what it saw. If nobody gave himself up, the engine remembers it; if somebody did, `remember` the one who ran yourself. The green will ask either way.
- Nobody from the mill is here. Coming up from the cellar with Wenna, `move` the party to the mill door (`mill_door`), or to the wheel (`mill_wheel`) if they came round by the race. She takes no part in the fight, and the band doesn't touch her; she has the sluice up as soon as it is safe, if nobody else has.
- The scene ends when the yard is quiet and the party goes in by the mill door, on to `s4_captured_goblin`, with a prisoner or without.
- The scene ends when, after the cellar, the yard is quiet, on to `s6_wrap_up`.
- The scene ends when the whole party is down: no next scene. Tell the loss.
