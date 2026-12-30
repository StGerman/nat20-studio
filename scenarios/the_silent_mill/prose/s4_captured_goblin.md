# Scene 4: the captured goblin

**Read aloud.** Inside the mill door is a long storeroom, dim and white with dust. Sacks are slit open and grain is trodden into the boards. Flour barrels stand by a cold hearth. Near it is a shut hatch in the floor, and at the far end a stair goes down into the dark. From below comes a slow grinding, stone on stone, and a girl's voice saying something sharp.

If `boss_warned` is set or you remember a warning at the race door, omit the last sentence and all grinding cues. The hatch is quiet. Only if Snitt is here and hears the grinding does he dig in his heels. If present and still owing an answer, he names his price at the sill even in the quiet.

After the cellar (the party went in by the millrace door, won below, and came round through the yard), this paragraph replaces the one above. Nothing grinds and nobody calls from below. Wenna is with the party. If they came up the stair, they crossed this room on the way out: skip Read aloud and tell only what changed. Snitt's interrogation is over. Calling down the stair and holding its top do not play. The short rest is offered without the grinding.

**What the characters can notice**

- The grinding is a hand quern, not the great stones: someone below is being made to work.
- A post by the hearth, with a coil of rope on it.
- Goblin bedding of sacking and straw: more goblins have slept here than were in the yard.
- The hatch is close by the post, and the grinding comes up through its boards plainly. Tried, it does not lift: it is bolted from below.

**Who is here**

- Snitt (`snitt`), if the party brought him from the yard: in the state the party left him in.

**Running it**

- As the scene opens, lay the rope on the post: `place_item` item `rope`, handle `rope`, at `prisoner_post`. It lies there until someone takes it.
- Snitt is tied when the engine says he is bound, and by whom it says, never before. Whoever ties him with the rope on the post takes it off first (`pick_up`), then ties him with it; a character may use a rope or Manacles of their own instead, and then the rope stays on the post. The rope stays on the sheet of whoever tied him; while the knot holds, never tell it as in their hands.
- Tied with a rope, he sits by the hearth with one wrist made fast to the post, as the picture shows him; in Manacles, or untied, he is fastened to nothing. Either way he can talk. Working at the knot is his to try when nobody is looking: call `break_free`, and the knot holds until the engine says he is loose.
- Before the cellar, for a prisoner use Snitt's one interrogation (`prose/npcs/snitt.md`). Keep the result from the yard even if Snitt is gone.
- Without a prisoner the party can search the storeroom for the bedding, hatch and stair.
- Anyone who calls down the stair or through the hatch is heard: Wenna shouts back, and the grinding stops. Remember that the cellar is warned.
- If the party holds the top of the stair and waits, the wolves come up it, one at a time: go on to `s5_mill_cellar` and start its fight with the party on the stair.
- Offer a short rest here. If the grinding stopped, it stays quiet. Otherwise it continues. Gritch doesn't come up.
- The storeroom door opens on the yard. Stepping out into it and back is told here: the yard's fight is over, and the party stands at `storeroom_door`.
- Before the cellar, the scene ends when the party goes down the stair, on to `s5_mill_cellar`, whether or not anyone got an answer. Snitt stays where the party leaves him, tied or not, or goes if they let him go. Left untied, he stays because Gritch is still below, and he wants to see who comes up the stair.
- After the cellar, the scene ends when the party goes out by the storeroom door for home, on to `s6_wrap_up`, with Snitt if they take him. Going down the stair is told here: the cellar as the party left it.
