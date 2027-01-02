---
place: larder_ward
title: Breakfast in bed
title_ru: Завтрак в постель
matters: "Una wants back in to her own bed after a night's washing, and her neighbour wants one unbroken sleep. The hole they fight over is the only way out that avoids the knight, and both ask the player."
beat: fight
target_minutes: 20
hour: morning
here: [una, nan]
later: [orm, amos, captain, greta]
light: dim
stands:
  over_the_bundle: [swarm_of_rats]
endings:
  - id: made_terms_with_una
    xp: 100
    remember: made_terms_with_una
  - id: took_the_drain_road
    xp: 100
    remember: took_the_drain_road
  - id: shut_the_drain
    xp: 100
    remember: shut_the_drain
---

# Scene 3: breakfast in bed

**Read aloud.** Nearly light. A bundle of wet washing is pushed out of the drain, then rats, over your boots. A prisoner in a nightshirt lets a paving slab fall across the hole.

It stops a hand's width short, on furred fingers. "Ow," says somebody. A broad woman with a rat's whiskers gets her shoulders under the slab and heaves.

"Lean on it, somebody," says the man.

The breakfast pail is on the stair. "That's mine," she tells you. "I live here."

**What the characters can notice**

- The man has had the slab stood up on its edge, waiting for this. The company is nearer to it than anybody else. Its bottom edge rests in the joint the man cleaned out in the night.
- The washing in the bundle is clean: white shirts buttoned up to the chin, stockings tucked into each other, sheets folded narrow. Una wants every piece of it back.
- Behind her the drain slopes away to a patch of grey daylight and grass, outside the wall. It's a crawl, wet to the wrists, and the only way out of here that doesn't pass the knight.
- There's a heel of bread on the sill over the last bed, and a clear run for the rats under the beds.
- The pail is coming down the stair one step at a time. Its lid jumps whenever it knocks against the wall.

**Who is here**

- Una (`una`) in the hole (`drain_hole`), with the slab on her back. She's a prisoner like the rest: the bed next to the nightshirt's is hers, and so is the line on the wall. The man in the nightshirt with both hands on the slab, by his own bed (`nightshirt_bed`). He sleeps over the drain and is woken by it twice a night. He's an ordinary prisoner, told in words and never placed.
- Nan (`nan`) on the stair outside `ward_door`, with the pail.
- Orm and Amos wherever the night left them.

**Who is here: over_the_bundle**

- A swarm of rats (`swarm_of_rats`) on the washing between the hole and the last bed (`nightshirt_bed`). They're on their way home as well. Bread thrown down the aisle takes them off the company's boots and away under the beds.

**Running it**

- Once the slab is up, a man two beds along says it, asked or not: "That's Una coming home." When the pail reaches the bottom step, she tells the nightshirt: "If I miss mine, I'm having yours."
- The question is whether she comes in, and what that hole is worth to them open. Show the daylight at the end of it early. If Orm or anybody else has to be out of here by breakfast, that person looks at the hole, and then at the stair.
- **The fight asks:** who is holding the slab? A fight starts when somebody attacks Una. It ends when the slab is off her back, or when she's been let go back down the hole. The rats leave as soon as she does.
- What she offers is the price of being let in. The ward gets its washing done for nothing, and she comes home without waking anybody. The line on the plaster is the width of the bed she's saving up for.
- Lifting the slab isn't a yes. Keep this order. It stands on its edge again, with the grey light far down the drain behind her. She stays in the hole and says her terms: "I'll do the ward's shirts, sheets and stockings, once a week, and I'll never wake any of you again." Nan puts her head in with her news, if she hasn't yet. "In or out?" the man asks whoever lifted it. Ask the player, and stop there.
- Nobody rolls to take the slab off her. To force it down on her takes one check, DC 15 Strength (Athletics). If it fails, the slab cracks across, she's in on top of it with a hand round the ankle of whoever pushed, and nobody will be shutting that hole tonight. She still talks terms, from there. If they say no to her then, she goes to her bed, the hole stays open, and the scene closes on none.
- Ask what she charges: "A shirt's a penny. A shirt you've been sick in is a penny too. What costs extra is telling me how."
- Ask what she'd take to leave quietly, and she takes the hair claw out to think. She'd turn round and take somebody out with her, if they'd carry the bundle, and be back before the count reaches her bed.
- When a bite turns a hero, use "When the rat has you" on her page (`prose/npcs/una.md`).
- **Before the last blow.** The slab slides off her back and lands flat beside the hole. She holds up two wet, wrinkled hands. "I've sheets out in three yards. Who's going to bring them in?" The hole is open behind her, and she has one foot in it.
- The pail keeps coming. When the talk has gone round once with the slab where it was, it reaches the bottom step. The next time, Nan puts her head in at the door. "The captain wants the beds up in the yard. All of them. The knight won't call names down a stair." The man in the nightshirt gets his shoulder under the edge. "In or out?" he asks the company. "I've a bed to carry." Ask the player. Answer a question first, then take what they do next as the answer. If it settles nothing, he pushes, and that is `shut_the_drain`.
- However the scene goes, they hear Nan's news before it ends: breakfast is in the yard, and the beds are going up. If Orm was to be got out while everybody was down here, that plan is gone.
- If the party falls: Una is in, the man gets the slab down behind her, and the seventh bed goes up with whoever the night left beside it.

**If it happened**

- If `held_the_bed`: Orm has his boots on beside Amos's bed. He asks Nan to see that Greta gets the month's pay.
- If `changed_over`: Amos has put his feet into the warm hollow in the mattress. Orm is ready to go by any road that's open. If this hole is shut, there's only the stair, the yard and the gate, with the knight beside it.
- If `left_bed_open`: Una looks along the aisle at the seventh bed. She'd like that frame beside her own after the count. She knows exactly how much of the aisle it leaves. Orm is ready to go, as he is under `changed_over`.
- If `orm_turned_in`: Nan sets the pail down and goes to wake him before anybody else can call him Amos.
- If somebody goes out by the drain with Orm, Greta is at the washing lines, taking pegs off a sheet that isn't hers. She looks at the cardigan before the face.

**The ways out**

The scene is over as soon as one of these has happened. If two did, the first one down this list counts.

- `took_the_drain_road`: one or more of the company go down the drain, with or without Orm, and come up behind the washing in the Row. The man in the nightshirt kneels at the hole and calls down after them, "How deep is it?" He listens to the splash. "I can't swim." If they come back to the ward, he turns round and shows them the back of his nightshirt, in ribbons. "I tried the wall instead. There's glass on it."
- `made_terms_with_una`: she has said her terms, the player has been asked, and the company says yes. She climbs in and holds the wet bundle out to whoever said it. "Hold that a minute. It's been on the floor enough."
- `shut_the_drain`: they say no to her, or say it's none of their business. The slab goes down, and by noon the hole is bricked up. He lies down and pulls the blanket up. "First night's sleep in a year." Then somebody tells him about the beds.

If Una dies, close on `took_the_drain_road` if one of the company went down the drain, and otherwise on none. The man sits on the edge of his bed and looks at the slab. In the morning there is a wet sheet nobody has come for, and he folds it.

All of them go on to `fb4_ten_names`, as soon as the beds start up the stair.
