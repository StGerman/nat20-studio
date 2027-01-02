---
place: halfway_yard
title: The Halfway
title_ru: «На полпути»
matters: "Hannah will lie for a guest who asks, a goblin is after Edna's rye, and a knight needs a way out of a dragon. The player can follow any of them and rehearse a trick of their own."
here: [hannah, edna, jessa, show_owner]
company: [saltmouth, halfway]
enter: yard_gate
endings:
  - id: told_hannah_never_saw_you
    xp: 50
    remember: told_hannah_never_saw_you
  - id: told_hannah_she_may_say
    xp: 50
    remember: told_hannah_she_may_say
  - id: told_hannah_say_nothing
    xp: 50
    remember: told_hannah_say_nothing
  - id: hannah_left_unanswered
    xp: 50
  - id: yard_lost_by_day
    xp: 250
    remember: midwend_yard_lost
closes: [yard_lost_by_day]
---

**Read aloud.** A painted half wheel hangs over the inn door. In the middle of the cobbled yard, in the sun, there’s a bed. Somebody has swept underneath it.

“Hannah!” a carter calls. “Your dragon’s here!”

A dark-haired woman in a black leather jacket leans out of the kitchen window. The slanting zip catches the sun. A little flour comes off one wide lapel as she brushes it with her wrist. Her sleeves reach right down to her hands.

“Wipe your feet, please. That goes for the dragon too.”

She leans a little further out to see how long it is.

“Every last one.”

**What the characters can notice**

- A dead man sits propped up on the bed. His hair is the red of strong tea. A wooden sword is tied to his right hand with a ribbon. His brown skin fits very closely over his knuckles. His white towelling socks have blue stripes at the tops. A board at the head says “FOR SALE. FREE TO NEXT OF KIN. BED NOT INCLUDED.”
- A woman in a faded orange headscarf with pale polka dots puts the last red stitch in a sack of rye. “Jessa, love. Where’s my good needle?” Behind the show’s long wagon, painted all over with stars, a girl in a thin nylon windbreaker stops measuring the gap heel to toe. “Mum. You’re sewing with it.” The woman looks at her hand. Introduce her as Edna, Jessa’s mother, when she offers to mend the tail with the same wool. If the human helps, Edna lends her good needle and waits to get it back. Show where she stows the rye, on the cart beside the wagon.
- The red tail from Saltmouth fastens to the wooden ribs at the back of the dragon. Its pointed end lies by the gap. A flap opens onto it. The gate is past the dragon’s head. Along the wall behind the wagon there’s a clear way to the stable door. If the human checks the approach, a cord of dirty hemp runs from the gate under a cart towards the rye. If the hemp moves, a hand under the cart has pulled it. Let the human follow it. The dragon’s own pull cord is clean, with a big knot.
- Below the inn at the crossroads the painted carts of the roadfolk turn off the river road onto a track. It runs off the edge of the map. Nobody supplies a destination.

**Who is here**

- Hannah (`hannah`) at the kitchen window (`kitchen_window`). She runs the Halfway alone. The man on the bed (`the_bed`) is the Lodger: a body, not a creature. Edna (`edna`) at her cart (`rye_cart`) and her daughter Jessa (`jessa`), eleven, in the gap behind the wagon (`behind_the_wagon`), are travelling home to Wendford with the carters.
- The hero comes in at the gate (`yard_gate`) with the companion from Saltmouth and the tail. The pair ahead are in the yard and not met: introduce them one at a time with `companion_returns`, each at their work on the dragon, never both in one breath. The route line says which two.
- Bren, the sergeant in chain mail with a longsword and a dent in his shield rim, needs room for the turn. Torva, tall and unarmoured with a greataxe, hums a marching song and gets the second verse wrong. She wants to give the head a proper roar. Ilsa, the red-scaled dragonborn with the little notebook, wants to see how the trick works from the audience. Where she wrote the paper, hers is the face on it.
- The owner (`show_owner`) is at the dragon’s jaw, by the wagon with the stars (`show_wagon`). Give them the tin helmet instead of a place under the cloth, and introduce them as the knight. They are the one who left: use their name. They bought the dragon with their war pay this autumn and hired their old friends to protect it and work the show. They want a winter’s living out of it. Where Torva left, the money in the dragon is the farm money. Where Kit left, a slim young man in polished chain mail, dark hair combed back and a big white lace collar, looks up at the second call of “Kit!” His name is painted in gold on both sides of the dragon’s jaw. He wants the whole yard to see a knight and go home saying his name. They play the knight whichever of the four they are. They are in no fight: never name them in one. If asked why they left, use the owner’s answer from their page now.

**Running it**

- Let the human go to the bed, meet the others or follow the moving rope. Don’t give a tour. Bring the needle and the sack into the work on the tail if the human goes straight to it. When anyone follows the hemp, a little green hand lets go under Edna’s cart. Show an opportunity to call Edna, move the sack, set a watch or go after it now. A confrontation now is fought here, in daylight. The thief (`goblin_thief`) is under the rye cart (`rye_cart`) with Edna’s sack; the cutter (`goblin_cutter`) is outside its wheel, at the rut (`the_rut`); the archer (`goblin_archer`) is at the gate carts (`gate_carts`). Place the three, then name them and the company in `start_fight`. Use the people’s present positions. There’s no audience to evacuate. The owner is beyond the wagon keeping the stable entrance clear. The thief yields when he is the last goblin still on his feet; an escaped thief stays gone. He holds the sack up from under the cart, in full view of Edna, Jessa and Hannah. Keep the settlement (who got the rye, what became of the thief, what was promised and who heard it) in the Narrator’s notes: the birthday scene closes on it after the performance. Continue here with rehearsal and the private question. On a company defeat the hour ends here: the engine settles each fate, and Edna sees the company fall. First the owner goes to each of the three who is alive, and to the hero if they marked the tail paper and are alive, and pays their share, 5 gp, with `give`: the tail gets paid even if the dragon lives. Then close with `yard_lost_by_day` and end the adventure.
- Asked about the man, Hannah says, “Our Lodger. They brought him in off the road in fair week.” His age? “With us? Seven.” There’s no smell. Asked why, “The salt men say salt. The carters say peat. Jessa says he’s polite.” If asked the price, show his whole account. A night’s lodging every night and the actual cost of the presents and the show. Take every sum from the book on Hannah’s page.
- If someone examines the body for cause of death and the engine calls for Medicine, on success give exactly “He never drowned. Something kept him the way peat keeps things. How long, the skin doesn’t say.” On failure, “You get as far as his hands. They’re folded the way somebody folded them. A nylon sleeve comes between you and the bed. Jessa straightens his collar with two fingers.” Jessa says, “It’s his birthday. You can stare tomorrow.” Leave a chance to speak to her. Simple looking gets the visible details freely.
- The knight needs a way out. In rehearsal, let the human find one. “The dragon swallows me. When they’re all watching the mouth for the helmet, you let me out the back.” The jaw opens. A full-grown knight in a very small space is coming down the inside of the dragon on hands and knees. A rib has caught the plume, or Kit’s lace collar where Kit left. Offer “Free the knight.” / “Check who can see the flap.” / “Make the dragon cough.” Play the human’s trick. Opening a flap needs no roll.
- Right now the gap is empty of spectators. Jessa can get a bench in it. “Two, if they’re little.” If the human hires her, moves the exit or keeps the way clear, agree where she’ll sell seats, what the children get to see and where the money will go. Take her counteroffer seriously. Otherwise she’ll sell the view nobody else thought of. Remember what the two of them settled.
- Let the human try the cord or watch a demonstration if they prefer. A pull lifts a peg. The ribs swing apart. All the red canvas slides to the ground. The people inside are left standing in their everyday clothes, still bent into the shape of a dragon. The stable cat gets up and leaves. The knight’s instruction, “When he runs you through, go down straight away. He’s got a bad shoulder.” Reset the peg in sight of the human. Run the same cord outside if that’s the job they took. A guard has it within reach, never tied to their hand. If they left it with another hand, that’s where it stays until somebody passes it back.
- Hannah waits for a moment when the human is alone at the bar. At the bar Hannah opens a side pocket, takes out her loose change and sets it down so it won’t jingle. “If anyone asks, have I seen you?” Stop. If asked what she means, “I don’t tell people who sleeps here. I’ll tell a lie for you if you ask me to.” If asked who’s looking, “Nobody that I know of.” Give “You’ve never seen me.” / “You can say I came through.” / “Leave me out of it.” Leave space for a different instruction.
- End with `told_hannah_never_saw_you` only on a request for a denial. On return, “Never laid eyes on them.” Permission to acknowledge the visit gives `told_hannah_she_may_say`. “Came through here, yes.” Keep any restriction on whom to tell. A request for silence gives `told_hannah_say_nothing`. On return Hannah shuts the serving hatch before greeting the guest. “Now. How have you been?” A question or an unanswered pause leaves the offer open while supper goes on. If the guest never answers, Hannah puts her change away. “I’ll keep it, then.” End with `hannah_left_unanswered`, which writes no deed: on return she does what she does for everyone and tells nobody who sleeps here.

**Nearby at the close.** At the bar, Hannah and the guest alone. At the cart, Edna and Jessa are beside the rye.

**Next.** Close with `end_scene` on the ending that happened. Dusk and the show are `p4_lodgers_birthday`. After `yard_lost_by_day` load nothing and end the adventure.
