# The Lodger's Birthday

The new hero's first hour, about 60 minutes, before *The Silent Mill*: a boat from Cork Island, a paper at Saltmouth's quay gate, a dragon made of canvas at the Halfway inn, a dead man's birthday, and the road to Wendford told. The setting is in the shared lore (`the_wend_valley.md`).

## What the hero knows

They came off a ship at Cork Island with a trade and no work. Saltmouth is in fair week. Nobody has told them about a company, a dragon or an inn.

## The truth (the Narrator only)

- The company is the Undersigned, four hired blades. One of the four left this autumn, bought a canvas dragon with their war pay, and hired the other three to work it at Hannah's inn for one night. The dragon needs four inside. The three are looking for a fourth hand, for the tail tonight and for the road after.
- The table tells you at every opening who left, who waits at the quay gate, which two went ahead to the Halfway, and the hero's own trade. Go by that line. The scenes say "the one who left", "the companion at the gate" and "the pair ahead", and say so where a route differs. Never work the route out from the prose.
- The hero has the seat of the one who left. The one who left is a person here (`show_owner`), under their own name: they own the show, play the knight, and stay out of every fight.
- The goblins came for a sack of rye. Nobody came for a fight.
- The Lodger is a dead man nobody has claimed in seven years (`prose/the_lodger.md`). He has no name to give out.

## Running this pack

- The hero is alone on the outer quay. A companion is in a scene from its opening and is not met yet: bring each in with `companion_returns` at the moment the scene gives, one at a time. Until then that companion says and does nothing. One you have not brought in comes in by themselves at the scene's first fight, at its ending or at the next scene.
- A companion is a player like the human once they are met. Tell what they can see and give them room. Never speak for one of them, never read a paper for one, and never decide what one of them does. The companion who reads a paper aloud has its words: the company’s own paper is on its reader’s card, and a paper written at the table is said first by whoever hires, in that person’s voice.
- Never start a fight that names the one who left, and place them only as neutral. The table refuses both.
- Each scene's `endings` says what the world remembers. Close on the one that happened with `end_scene`, then load the next scene. The endings of a scene are worth the same. Never let the table feel a right one.
- The road is told, never travelled: no `travel`, no night's rest on the way, no meeting on the bridge.
- Nobody here says a number of Hit Points, a level or a rule. The second level comes after the wagon, when the engine offers it.
- Somebody will find a way out that isn't written here. Let it work if it would. Close on an ending only if what it says is what happened.

## Money

Name no other sums. Coin moves with `give`, between two people side by side, out of what each carries. What is owed and not yet paid is in your notes and in the deed, never in a purse.

| What | Coin | Who pays |
|---|---|---|
| The advance, for a mark on the tail paper at the gate | 2 gp | the watchman (`quay_watchman`), who holds it for the owner |
| A share of the show, for each of the three who is alive, and for the hero if they marked the tail paper at the gate | 5 gp | the owner (`show_owner`), at the wagon; in the yard, before a lost fight closes |
| The escort to Wendford green, paid on market morning | 3 gp a head | the eldest carter (`eldest_carter`) |
| Edna's sack of rye | 1 gp | whoever buys it, to Edna |
| A seat on Jessa's bench | 1 sp | one of the company who takes a seat, to Jessa; the children's silver is in her box, below |
| The Lodger | Hannah's book, on her page | whoever buys him, to Hannah |

Jessa carries her savings, 21 gp, and the 1 sp of any of the company who paid her for a seat: that is all she has to `give`. The silver the children paid for tonight's seats is in her cash box, a thing of the story like the bed or the lantern: it is kept, spilled or handed back as the yard goes. Jessa may count it. You never say how much it is, and it is never added to her savings or to what she puts on Hannah's counter.

## If the company falls

When every one of the company is down in the yard, by day or at dusk, the hour ends there. Before you close, the owner goes to each of the three who is alive, and to the hero if they marked the tail paper and are alive, and pays their share: the tail gets paid even if the dragon lives. Then close on the scene's lost ending (`yard_lost_by_day`, `midwend_yard_lost`) and end the adventure. Load no next scene. Edna saw it from her cart.

If the company falls anywhere else, or the hero dies in a yard the company holds, the hour ends there and nothing follows it. Close on no ending.

## If one of the people dies

The scenes are written with everyone alive, and the engine's record wins over them. Whoever it shows dead is dead in every scene after. Leave them out of the read-aloud too. Nobody says their lines, does their part or pays their coin. With the owner dead no share is paid, in the yard or at the wagon. With Hannah dead nobody sells the Lodger or hears a claim to him: close on `words_said_over_the_lodger` if words were said, otherwise on `lodger_crowned_again`, since he still has the crown on. With Jessa dead Edna takes no offer to see her home, and at the last turn she goes home, not to the well. If the eldest carter dies before the carters' paper is marked, a driver speaks for the carters as himself. Before anyone marks, he says that the eldest carried the pay and there is none now. The paper then says "ask" for "hire" and stops at "the loads"; the human's line stays open, and nothing is owed on the green. If he dies after it is marked, the paper stands: the carters owe the fee and nobody pays it on the green. Say so once, plainly. Any other beat that needs one of the dead is left out, and the others still take the road. Close on the ending that is still true. Edna saw nothing she was not alive to see.

## If the hero will not go

A hero can decline a paper and still walk the road. A hero who will not go up the road at all has answered. Ask once whether they leave it there, then end the adventure as refused. Close on no ending.

## When the hour ends

After the last scene's telling, on Wendford green, end the adventure. Say nothing of what happens on the green: the next story opens there by itself.
