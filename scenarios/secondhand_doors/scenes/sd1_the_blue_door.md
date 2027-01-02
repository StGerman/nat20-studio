---
place: mill_yard
hour: evening
title: The blue door
title_ru: Синяя дверь
matters: "Mott wants the mill's cellar door for a dam uphill, Pim wants Mott's iron bar, and Wenna wants the mill dry. The player can pay, refuse, take on a debt or go and see who is asking."
beat: social
target_minutes: 15
enter: yard_gate
here: [mott, pim]
later: [wenna_thorne, osric_hale, gritch, snitt]
light: dim
endings:
  - id: after_pim
    xp: 150
  - id: took_the_tally
    xp: 150
    remember: took_the_tally
  - id: stayed_at_the_mill
    xp: 150
    remember: gate_to_the_mill
  - id: kept_the_iron_home
    xp: 150
    remember: gate_to_the_hollow
---

# Scene 1: the blue door

**Read aloud.** Nightfall, in the mill yard. A good oak door comes down the lane out of the hills: blue paint, a little brass knocker, a pair of muddy boots underneath. Somebody on the other side knocks.

"I've told you twice, Pim," says the door. "Go round."

A goblin boy does. Behind them four more pull a handcart of doors. The boots stop at the gate.

"Evening. Which of you can give me leave to take the cellar door off your mill?"

**What the characters can notice**

- The door is tied to the man's back with rope. He turns sideways to get it through the gate (`yard_gate`) and becomes a square little man in a brown suit jacket with shiny elbows. The boy has gone round. He has green teeth, and now the knocker is on the wrong side again.
- Through the man's belt there's an iron crowbar with teeth filed along one edge. The boy never looks at anything else for long.
- The race door, the cellar's own door to the water, is round by the wheel (`mill_wheel`): low, sound, three hinges on the outside. There's a wet line across its bottom plank, and the cellar floor inside is lower than the sill.
- The handcart stands in the lane (`lane_end`). The doors on it are all sorts: a green one, a red one, one with a cat hole. Under the cart are runners, polished bright. The wheels come off, and then it's a sledge.
- There's hardly any frost on the ground yet. The man looks at it as often as at the company.

**Who is here**

- Mott (`mott`) in the gate, by the gatepost (`gatepost`), and Pim (`pim`) behind him. Four goblins (`goblin_warrior`) with the cart in the lane (`lane_end`). They've been at it since noon and they sit down whenever it stops.
- Say in one clause how the company comes to be here, from where the last evening left it. The way from Wendford to the hills goes past this gate.
- Wenna (`wenna_thorne`) comes up the lane with a lantern and her bedding after the first answer. A turning wheel can't be left alone at night. If the wheel was left standing, she's come to see to the sluice.

**Running it**

- The question is who pays for what Gritch owes. Mott hasn't come to fight. His hands are four tired people with a cart.
- **They'll offer to come and see the dam.** People do, and early. It suits Mott, but he's here to be paid and he wants his answer first: before anybody is through the gate he has held out the stick and said what he'll take, or, if the account is paid, asked for the door. To get the stick out of his belt he has to take the bar out first, and he leans it on the gatepost. That's when Pim goes for it, behind everybody's back but one. Make that one the player's character, and ask what they do. The check, and what comes of it, is under **Pim and the iron**.
- He stands the blue door against the trough (`water_trough`) and says it straight out: he collects for the Hollow King. There's a watch kept on the water up there, and whoever keeps it has to eat. The Nettle Tooth are behind, so their own front door has gone into the dam, and it isn't enough. "We've a dam up there made of doors, with one gap left in it. Stop that, and the King can turn the water west before the frost locks the water gate."
- Where does west go? If nobody asks, Wenna does, with her hand flat on the race door. Then she answers herself. "It goes where the Wend goes. That's in at this door." Mott looks in through the crack at the cellar. "Ah. I understood the mill was Gritch's."
- So both halves are on the table early: with the door or without it, he means to turn the water on this mill at dawn. Without it forty people get wet tonight. He says that too, if he's asked what the door is for. "I've eleven houses under that water."
- **The stick.** Mott has the account on a stick, and there's hardly room left on it for a notch. In the hills whoever beats a band takes over what it owes. If `fought_gritch_for_wenna`, `gritch_got_away`, `killed_gritch`, or `made_terms_with_gritch` and he went with nothing, he works that out and holds the stick out to the company. "There's the Nettle Tooth, then. And there's what they owe." If Gritch is here and alive he says it himself, and not happily: "They beat me."
- What he'll take: 20 gold pieces, or Wendford's grain to that worth, or a sound door, or the new Nettle Tooth in person, uphill, to tell the King about it themselves. Paid in coin or grain, he leaves the race door on its hinges and cuts Pim's blue door off the account. "You'll have it back tomorrow. I want the lend of it for one night." The boy nods. The water still goes west at dawn. `remember` who paid, and in what.
- **The hinges.** While they talk, he kneels at the race door. At each answer that isn't one, a hinge comes off, whole, without a splinter, and he lays it on the sill. After the second: "Shall I leave you the screws?" Ask the player. Answer a question first. If nothing is settled by then, the third comes off and two of his hands carry the door to the cart. Wenna puts her bedding in the hole.
- If somebody stops him with a hand on the door, he stops. "Then I'll tell the King you said no." He stands up and brushes his knees.
- **Pim and the iron.** He goes for it once, at the gatepost or here, whichever comes first, and that's the only grab and the only check. If he hasn't by the last hinge, it happens at the sill. For the last hinge Mott drives the bar's teeth in under the iron and leaves it standing there, because he needs both hands for the door. To be paid, he leans it on the sill. Pim has been waiting for that. Show it before it happens: the boy's hand on the rim of the trough, then on the sill. Give the company one chance: one check, DC 15 Dexterity (Acrobatics) or Strength (Athletics), by whoever is nearest. If it goes well, they have the boy by the collar, with the bar in his fist. If it goes badly, they have his cap. If nobody tries, or it goes badly, he has it and he's through the gap in the hedge (`hedge_gap`) and away uphill with it (`give` it from Mott to Pim). Mott goes three steps after him, and stops. "That's the only one there is," he says. "Nothing else moves the water gate."
- If somebody catches the boy, they're holding the iron too, for a moment, with everybody looking. Mott holds out his hand for it. Ask what they do. Empty-handed, Pim says one thing, "That's our door," and goes uphill by himself.
- If nobody says where they're going, Wenna does: "Well? Are you going up there, or are you helping me carry sacks?" Ask the player. Close on `stayed_at_the_mill` or `kept_the_iron_home` only on an answer.
- Pim had meant to sell it. Della's deposit is in his pocket, 2 gold pieces, and a receipt. If he's caught and asked, he shows it: "Received by Pim on account of one toothed iron bar. Della."
- A fight here is the company's doing. **The fight asks:** who has the race door when it stops? It ends when Mott calls his people off, and he does that as soon as one of them is down. "It's a door." If the party falls: the cart leaves with the race door on it, and before dawn the water comes in.
- **If somebody dies here**, it happens as `adventure.md` says, and the night goes on. If it's Mott, the oldest of his hands closes his eyes, puts the iron through her own belt and has his lines from here on. Whatever Pim does, he does it to her. If it's Pim, nobody runs off uphill. The iron stays with whoever has it, the blue door stays on the cart and goes into the dam, and somebody has to carry him home: ask the company who. Close on `after_pim` if they go up all the same. In the next scene read the second opening.

**If it happened**

- If `fought_gritch_for_wenna` and he lives, Gritch (`gritch`) is where the company left him: tied up at the mill if nobody untied him since. If `promised_gritch_his_freedom`, ask whoever gave him their word, once: "It was tribute. I said so. Is anybody going to see to this knot?" Mott confirms it.
- If they brought Gritch down to Wendford, Osric has had him walked back up to the mill with the rope still on. Nobody on the green would have him for the night.
- If `left_gritch_bound`: Wendford hasn't fetched him yet. Mott can hear him. "Is that him?"
- If `let_gritch_go` or `gritch_got_away`: he came past Mott on the hill road an hour ago without a word and without his cap.
- If `bought_wenna_from_gritch`: he went home with the grain and the company's coin, and the account is paid. Mott has brought the stick down to have it seen and cut. He still wants a door, for the gap, and here he has to ask for it nicely. Nobody here owes him anything.
- If `made_terms_with_gritch`: he went home on the terms the company gave him. If coin or grain went with him, it is tribute paid: go by `bought_wenna_from_gritch`, here and in every scene after, but say only what he really took. If he went with nothing, go by `let_gritch_go`.
- If `killed_gritch`: "Who was it that beat him?" asks Mott. He takes his jacket off for a moment and puts it on again. Pim looks at the mill door until somebody talks to him.
- If `yard_to_the_end`: Pim looks at the cobbles. "Who killed ours?" He asks it once, and then he wants to know where they were put.
- If `yard_goblin_got_away`, or you remembered one who ran: Pim has heard about the yard from that one, who didn't stay to see the end of it. If any died there, he asks where the others are.
- If `killed_wenna_thorne`, and not `killed_osric_hale`: Osric (`osric_hale`) comes up the lane with her lantern. His own money is in that stone. He has Wenna's place in this quest from here on, and some of her lines. If `left_wenna_at_the_mill` too, two men from the village have carried her down already, with Bertil walking beside them if he lives.
- If `snitt_yielded` and he's at the mill, Snitt (`snitt`) knows the quick way up: the old coffin stair, beside the west burn. Tied up, he sells it for the knot. If `promised_snitt_his_freedom`, he holds his wrists out to whoever promised and says nothing at all. If `let_snitt_go`, he calls it down from the hedge for nothing. If `left_snitt_to_wendford` or `settled_snitt_their_own_way`, he's wherever that put him. If `killed_snitt_after_he_yielded`, one of the hands asks if anybody's seen him.
- If `left_wenna_at_the_mill` and she lives, she's here herself (`wenna_thorne`), and Osric (`osric_hale`) isn't. If Gritch still has the mill (none of `fought_gritch_for_wenna`, `gritch_got_away`, `made_terms_with_gritch`, `bought_wenna_from_gritch` and `killed_gritch`), go by `turned_the_mill_down`, except that the company did go in. Wenna sees who is in the lane and stops counting sacks. Otherwise he's gone, dead or tied up, and she comes out of the mill with the lantern, not up the lane. If nobody had untied her, she sawed the rope through on the edge of the stone: "It took me till the lantern was nearly out." If somebody had, she stayed for the sluice, and it's up. If Bertil lives (not `killed_bertil_pell`), he came up the lane for her. He's on the mill step getting his breath back, told in words, and he minds the wheel tonight.
- If `turned_the_mill_down`: the company never went in, and this scene opens in the lane. Begin the opening "Nightfall, in the lane below the mill." End it: "Evening. I'm told there's a good door on that cellar. Is it yours, or Gritch's?" Gritch still has the mill, and he's paying: his band is loading Mott's cart with Wendford's sacks and going home with it tonight. He needed rope for the sacks, so he has untied the girl he found in the cellar, and Wenna is walking behind her grain telling everybody what it weighs. Mott wants the race door for the gap. Gritch says he can have it.

**The ways out**

The scene is over as soon as one of these has happened.

- `after_pim`: Mott has said what he'll take, the boy has made his grab, if he's alive and there was anything to grab, and they go up: after him, with the iron, or to see this King for themselves. It's all the same road. On to `sd2_the_peat_stair`.
- `took_the_tally`: they take the stick, as the new Nettle Tooth, and go up with Mott and the cart. On to `sd2_the_peat_stair`.
- `stayed_at_the_mill`: they stay, and Mott has the iron, or will have it from Pim by midnight. Let them get ready. Before dawn the water slides in under the race door, or through the hole where it was, and comes up the cellar stair a step at a time. Every Blade gets one good thing done: sacks up the ladder, a chain of hands, the stone levered onto its edge. The wheel jerks round once the wrong way and stops. In the morning show what stands dry on the cobbles, and who comes up from Wendford to claim it. No next scene: end the adventure, as refused. With no human at the table, load `sd5_the_gate` first, place nobody there and tell nothing of it, and end the adventure there.
- `kept_the_iron_home`: they keep the bar and stay with it. Mott sits down on the cart shaft. "Then it stays as it is," he says, and a while later he goes home. Nothing comes in under the race door. In the grey light the people of the hollow start coming down the lane with their bedding on their heads, about forty of them, and the boy in front, with no door. They stop at the gate. "Can we come in?" he says. Let the company answer. No next scene: end the adventure, as refused. With no human at the table, load `sd5_the_gate` first, place nobody there and tell nothing of it, and end the adventure there.
