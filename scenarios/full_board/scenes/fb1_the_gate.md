---
place: larder_gate
title: The clean shirt
title_ru: Чистая рубаха
matters: "Greta wants her husband Orm out by breakfast, and Amos, whose prison month Orm is serving, is in no hurry to relieve him. The player decides whose errand to carry inside the wall, or whether to sleep outside."
beat: social
target_minutes: 25
hour: night
here: [amos, greta, captain, knight]
later: [nan]
light: dim
endings:
  - id: stood_watch
    xp: 150
    remember: stood_watch
  - id: brought_amos
    xp: 150
    remember: brought_amos
  - id: went_in_quiet
    xp: 150
    remember: went_in_quiet
  - id: slept_in_the_row
    xp: 150
    remember: slept_in_the_row
---

# Scene 1: the clean shirt

**Read aloud.** The knight paid your wages at the prison gate, and the sun's gone. He read out ten names. After breakfast those men go to mend the lord's walls till spring.

A woman has a man by the sleeve. Over his other arm is a clean shirt. "He read your name, Amos. My husband's in there doing your month. Come late, and it's my Orm they'll take."

She turns to you. "How much to fetch a man out of prison tonight?"

**What the characters can notice**

- The town track (`town_track`) ends on the green. On the left are the dozen houses of the Row (`row_houses`), which live off the prison. A pie window there opens outwards, and somebody has put a stool under the shutter to keep it off the customers' heads.
- On the right, sheets on the washing lines (`washing_lines`) lift in the wind off the firth. Behind them, at the foot of the wall, is the mouth of a drain (`drain_mouth`), wide enough to crawl into. There's a hollow worn in the grass in front of it by somebody's knees. Far in, somebody coughs.
- At the gate (`prison_gate`) a prisoner whose time is up pulls a clean shirt over his head, so as not to carry the smell home. His wife gets his ear out through the neck. The guards step apart for the shirt without interrupting their conversation.
- Amos's shirt is white and very well ironed, with a row of little round weights along the bottom. It's tied round with a bit of cord, the end worked back into itself left-handed.
- Inside, across the cobbles (`yard_middle`), a stair goes down at the back to the ward (`ward_stair`). Through the kitchen door (`kitchen_door`) on the left a girl in yellow plimsolls is scrubbing out a pail with her back to everybody. From where Amos stands he can't see her. On the right is the cart with ten shovels in it (`shovel_cart`).

**Who is here**

- Greta (`greta`) and Amos (`amos`) outside the gate, on the green. Captain Hask (`captain`) in the gate. Sir Vane (`knight`) inside by the cart, working a lump of clay out from behind a spoke. Two guards (`guard`) at the gate. The company stands beside Greta.
- Nan (`nan`), Amos's daughter, is the girl in the kitchen. She comes out only if she's called. The woman at the pie window knows her: "Nan? She carries the breakfast down. Took the place the week he went in."

**Running it**

- The question is whose side of the wall they spend the night on, and what they've promised to whom.
- It's thirteen miles back to Saltmouth along the water. Say it when somebody thinks of leaving.
- Amos had just asked Hask how late in the morning she'd let him in. "After he's gone, if you like," she said. Greta's next words to the company, whatever they answer her, are what he was asking and what Hask said. Then: "They didn't all come home last winter."
- Greta lets go when Amos asks her to. He stays to hear what she's offering. "Two gold pieces a head if Orm's home by breakfast. There's twelve sewn into that shirt. His month's pay. I've nothing in my pocket." She turns it out. There's a little roll of fluff along the seam. "At breakfast the month's done, and it's his. Fetch him out tonight and it isn't. Then you'd have to get it out of Amos." If a blade says yes to her, `remember` who.
- Don't make a mystery of Orm. As soon as anybody asks how he can pass for Amos, Greta says it: he's a doppelganger, he puts on the debtor's face and serves the debtor's time, and he's been Amos for a month. She hasn't seen him looking like himself since summer.
- Ask Amos what he's waiting for and he tells them. He has fourteen months left. A winter on the wall clears all of it. If Orm answers to his name, he'd pay Orm for the winter too, when he could. "I'd got as far as thinking what we'd have for supper." And then: "There's a girl at home. Suppose I don't come back?" He thinks Nan believes he's inside. He spent the month walking backwards down a ropewalk a few miles along the shore, and he slept in its loft. He came here by the beach, so as not to pass his own door. Tell him she carries the pail in there and he'll go down to her, if somebody will come with him.
- What a debt does here, from the woman at the pie window or anybody else: "There's a body by his bed when they count, he keeps the house. There isn't, and what he owes is doubled, and they come to the house for it. It's no different up on the wall." Tell it once, when somebody asks or is about to settle something. Don't let three people explain it one after another.
- Hask is short of hands tonight, with a knight to put up. She offers it to the whole company at once: "Gold piece a head to sit downstairs with the debtors till it's light. There's nothing to it. They have their breakfast down there, everybody beside their own bed, and you could bowl a hoop across this yard till they'd finished." She pays in the morning, out of her own purse. She'll let a debtor in with them and won't ask which.
- "Captain," Vane calls across the yard. "I'll want a look at their hands tonight." Asked what for, he says it: if a name gets no answer, he takes somebody else from beside the beds. He doesn't know who yet. Told that the man in Amos's bed isn't Amos, he asks Hask if there's a man beside every bed. There is. "If he answers to it in the morning, he's Amos."
- The shirt is Amos's to hand over. He gives it to anybody going down who'll undertake to put it in Orm's hands at breakfast. The 12 gold pieces go where the shirt goes: when it changes hands, `give` the 12 with it. Otherwise it stays over his arm. If somebody takes it off him by force, he shouts "That's wages!" and a guard comes over. Hask hangs it on the gate, with the money in it, till Amos says in the morning whose it is.
- A quiet way in is there for whoever looks: past the guards behind a clean shirt or a sheet off the line, or in at the drain. The gate takes one check, DC 15 Dexterity (Stealth) or Charisma (Deception), for all of them together. If it fails, Hask holds a lantern up to them. "Well, you're in now." They stand the watch and nobody mentions a gold piece, and the scene still ends on `went_in_quiet`. The drain takes no check. It's a long crawl, wet to the wrists, and comes out at the far end of the ward.
- The gate shuts for the night. When the talk has gone round once with nothing settled, a guard kicks away the stop that holds it open. The next time, Hask takes the lantern in one hand and puts her shoulder to the wood. "Coming in?" Ask the player. Answer a question first, then take what they do next as the answer. If it isn't yes, she shuts it, and that is `slept_in_the_row`.
- A fight here is with two guards and Hask, over nothing anybody needs. It ends as soon as the company steps back over the sill, and the gate shuts on it. If the party falls: Hask has them carried down to the ward with everybody else who can't pay.

**The ways out**

The scene is over as soon as one of these has happened. If two did, the first one down this list counts.

- `stood_watch`: they take Hask's wage. "Anybody else with you?" she asks. Take the answer before the gate shuts. Whoever they bring with them comes too. On to `fb2_the_ward`.
- `went_in_quiet`: they get themselves in without her leave. On to `fb2_the_ward`.
- `brought_amos`: they walk Amos in at the gate and take no wage for it. Hask looks at the ground until he's past. On to `fb2_the_ward`.
- `slept_in_the_row`: they say no to all of it, or let the gate shut on them. At the pie window somebody makes room on a floor. Amos sits down against the wall with the shirt across his knees. On to `fb4_ten_names`.
