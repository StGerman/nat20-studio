---
place: wendmouth_quay_gate
title: The back end of a dragon
title_ru: Задняя часть дракона
matters: "The company needs a fourth for the tail of a canvas dragon, and one of them is stuck in the gate with it. The player hears the offer to the last line and can sign, bargain or hold back."
here: [quay_watchman]
company: [saltmouth]
enter: quay_steps
endings:
  - id: signed_the_tail_paper
    xp: 50
    remember: signed_the_tail_paper
  - id: walked_with_the_tail
    xp: 50
    remember: walked_with_the_tail
---

**Read aloud.** At Saltmouth’s quay gate a watchman props his pike against the wall. He takes two sheets out of the leather tube and holds them up, one on either side of your face. He looks from one to the other. So does a gull on the wall.

“The boy always does two. Which one’s going with you?”

Behind him something large and red is trying to get through the gate backwards.

*Letters instead of portraits.* At Saltmouth’s quay gate the watchman counts the letters, dries the last one on his sleeve and waves you through. Behind him something large and red is trying to get through the gate backwards. Go straight to the tail.

**What the characters can notice**

- Both drawings are of you. Put the differences the human can actually see into the two offers. Asked which goes where, the watchman hands over the chosen face and keeps the other. This choice gives the character their portrait. If the drawings were handled aboard, honour that.
- Past the gate the fair fills the streets. There are other people looking for hands, with queues in front of them. Nobody is queuing for the red tail.
- Seven little crosses in a row on a sleeve at the gatepost. The new hand has none. Only if asked about those crosses or the name, leave room for a veteran to tell Holt’s account from the valley lore. Don’t supply a lesson afterwards.

**Who is here**

- A watchman (`quay_watchman`) at the quay gate (`quay_gate`), in a mustard roll-neck under his mail. Wants the line moving. Enjoys the likenesses. He puts the spare sheet inside his coat. Asked what happens to it, “Kept.” He won’t say by whom.
- The companion at the gate is under the tail, by the lane into the town (`town_lane`). They are in the scene and not met: bring them in with `companion_returns` when the human reaches the tail, speaks to whoever is under it or asks who is hiring. Until then they are something large and red with boots.
- Where Kit left, that companion is Bren. A sergeant in chain mail with a longsword and a shield, an old dent in the shield’s rim. He wants someone who can do the work Kit did, and means to get between that person and trouble.
- On the other three routes it is Kit, with the tail over his shoulder. A slim young man in polished chain mail, dark hair combed back, a big white lace collar. Saltmouth is his town. He stayed behind to find a fourth. One of the marks is his. He’d like a name under his own.
- The job is drawn in the margin of the paper.

**Running it**

- Let a joke, an objection or a third description get an answer. If the human wants both, the watchman tucks one under each arm. “Which one would you sooner I didn’t have?” Honour a clear choice already made. Give back the selected sheet before he pockets the other. He doesn’t take a name for the job.
- The tail has caught on the gate hook. Let the human help, walk round it or ask what it pays. The watchman answers the boatman’s shout here, once. To a hero of the quay, “Good. Start with the latch.” Use the actual introduction. A private trade stays private. On the paper a little ink figure is bent double in the tail. Beside it is the missing trade: the hero’s own, as the route line gives it.
- Midwend is the village up the lower road. Tomorrow at the Halfway the owner of the show plays the knight. The owner left the company this autumn and bought the dragon with their war pay. The new hand has the place of the one who left. The tail lets the swallowed knight out through a flap. When the dead birthday boy strikes, a pull on the cord drops the dragon. With only three corners the dragon is splendid going straight ahead.
- For a mark there’s an advance of 2 gp, a full share of the show and a place in the company on the road to Wendford. The carters haven’t hired anybody yet. Someone who won’t get inside can work the flap and cord from the wagon. One who won’t perform can guard the tail there. Work out how the fourth corner will be carried, or let the dragon be splendid going straight ahead.
- Where Ilsa left, Kit wrote the sheet, and it ends “Written by Kit.” There’s no portrait in the margin. On the other three routes Ilsa wrote it before going ahead, and it ends “Written by Ilsa.” Her signature drawing is a red-scaled profile with a pencil behind one horn.
- Where Kit is at the gate, he reads the paper aloud himself, as if at a play, right down to who wrote it. His player has the words: ask him to read, and never read it for him. Where Bren is at the gate, the watchman reads it, slowly, to the last line. The three have heard and marked it. The whole text is read aloud before anyone accepts a mark.

The paper Ilsa wrote:

> “We, the Undersigned, take the hand who marks below into our company, for the tail of the dragon at Midwend and the road after. Equal shares. What one of us promises, the four of us pay. Whoever leaves gets their share in daylight, at the wagon. The tail gets paid even if the dragon lives. Written by Ilsa.”

The paper Kit wrote, where Ilsa left:

> “We, the Undersigned, take the hand who marks below into our company, for the tail of the dragon at Midwend and the road after. Equal shares. What one of us promises, the four of us pay. Whoever leaves gets their share in daylight, at the wagon. The tail gets paid even if the dragon lives. Written by Kit.”

- The three marks leave a space below them. Offer “Read me the bit about promises again.” / “Put my name under theirs.” / “Carry the tail, but don’t sign yet.” Read back what’s asked, even the funny bit. If a term troubles the human, hear why. The three marks cover this wording alone. They can discuss new terms together at the wagon. Never turn silence, a question or a refusal into a signature.
- A name, cross or drawing freely given ends with `signed_the_tail_paper`. The watchman pays the advance, 2 gp, with `give`, hand to hand. Carrying the tail without signing ends with `walked_with_the_tail`. Make the cost clear before departure. No advance, no share of the show. The paper goes up the road with the tail and will be on the wagon at the Halfway. If nobody helps, the dragon leaves for Midwend with three corners; a hero who goes up the road with it unsigned, carrying or not, also ends with `walked_with_the_tail`.
- Tell the lower road in passing. Leave Saltmouth that afternoon, sleep once on the way and reach Midwend at noon next day, fourteen miles in all. The tail will ride on a cart if asked. If the two walkers have struck up a friendship, there’s a stall with two apples left, one considerably bigger. Leave the division to them.

- Close with `end_scene` on the one that happened, then load the next scene.

**Nearby at the close.** At the mark or refusal, the new hand, the waiting companion and the watchman. On the road, the two travellers.

**Next.** Noon at the Halfway is `p3_halfway_yard`.
