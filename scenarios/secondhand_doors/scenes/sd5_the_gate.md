---
place: funeral_road
title: First light
title_ru: Первый свет
matters: "Wenna wants the water off her uncle's mill, the King's voice wants it off eleven houses, and the frost will not wait. The player hears each cost from whoever pays it, and has a say in the gate."
beat: narrative
target_minutes: 20
enter: ramp_head
here: [ebba, mott]
later: [della, pim, wenna_thorne, osric_hale, gritch]
endings:
  - id: gate_to_the_mill
    xp: 150
    remember: gate_to_the_mill
  - id: gate_to_the_hollow
    xp: 150
    remember: gate_to_the_hollow
  - id: gate_on_the_middle_tooth
    xp: 150
    remember: gate_on_the_middle_tooth
---

# Scene 5: first light

**Read aloud.** On top of the hill there's a black pool with frost growing out across it. Beside it stands a round stone, waist high, with teeth cut in it. Wenna is sitting on that, her lantern in her lap.

"West," says a thick, cross voice out of a hole under the old road. "All the way over."

Forty people sit about on their bedding in the frost. Nobody wants to be the one to lift her off.

If Wenna is dead or never came home, it's Osric sitting there, in his good coat, and the line is: "Osric the reeve is sitting on that, in his good coat, a lantern in his lap." If he's dead too, the stone is empty, and the last line is: "Forty people sit about on their bedding in the frost, looking at you."

**What the characters can notice**

- The pool (`head_pool`) empties two ways. On this side is the frame (`door_dam`), with hardly a door left in it, and the water's going through and down to the hollow. On the far side there's a dry channel with heather in it (`west_channel`). That's west. You can see the river from there, and a mill, very small, with its wheel going round if anybody set it going.
- The gate stone (`gate_stone`) has three notches in it for the bar. It stands at the first. Frost is climbing it from the foot.
- The hole (`kings_hole`) is under the kerb of the old road (`road_kerb`). Round the back there's a way in, for somebody small, or for somebody who doesn't mind about their elbows. A blanket hangs across it. There's a bowl outside with a spoon in it.
- At the far edge the polished groove starts (`groove_head`), and it goes all the way home. A door lies beside it with straps on.

**Who is here**

- Wenna (`wenna_thorne`) on the gate stone (`gate_stone`). Place her as the scene opens. If she's dead or never came home, it's Osric (`osric_hale`) sitting there, in his good coat. If `killed_osric_hale` as well, nobody is: see `adventure.md`, If somebody dies.
- Mott (`mott`) beside her with his jacket off. If `lost_the_bar`, and nobody has got it back since, the iron is in the teeth already, with his hand on it, and she's the only reason it hasn't moved. Otherwise it's with whoever brought it up.
- Ebba (`ebba`) in the hole (`kings_hole`), behind the blanket. Nobody can see her.
- Della (`della`) comes up the ramp with the company, and Pim (`pim`), if he lives. Place them both before the opening, at the ramp head (`ramp_head`), and say in the opening that they're there. If `left_the_drain`, they come up before she asks about the boy instead. About Pim: if he was in the drain, he's grey and wet through and wrapped in whatever they put round him, and one of the big carriers has him on their back. He talks in short pieces. Nobody lets him stand in the frost for long. If a Blade has him, he's there from the start, with that Blade. Della has her papers out of her hat, to see what's dry, and the rubbing is on top.
- The people of the hollow, told in words. Nobody is angry. They've been up all night.

**Running it**

- The question is where the water goes this winter, and there are people at both ends of it.
- Ask the company first what they do. Then the two of them have it out over the company's heads, whoever else is talking. They don't wait to be asked: one line of theirs in every narration, in this order, until all are said, with room after each for somebody to speak:
  - Wenna: "My uncle bought his millstone on credit. Every turn of that wheel pays a bit of it. What do I tell him he's earning this winter?"
  - The voice: "Eleven houses. Get her off."
  - Wenna looks down at the lantern. "Somebody gave me soup," she says to the company. "She came out with me to show me the path, and when she went back in she had to hold her skirt up to sit on the bed."
  - There's nothing from the hole for a while. Then a nose is blown. "I know those cellar steps," says the voice. "Years I carried from that mill, when it was bought and paid for. Down sideways with an empty sack. You try coming up them backwards with a full one."
  - Osric in her place: "I gave leave for that cut. They were paying by the cartload. Nobody said there was anybody up here." Then, "Nobody asked me if I'd looked." And he says whose soup it was.
- **What each way costs.** All of it is said out loud before anything turns, and everybody has time to get clear. Each cost is said by whoever it falls on, in a sentence, with a turn to answer it. Never one person reading out the list.
  - West, all the way over: the mill cellar fills, with Wendford's winter grain in it. The wheel stands in ice till spring. The hollow dries out.
  - As it stands: the hollow goes under by noon. Forty people need a winter somewhere else.
  - Either way it freezes there, and nobody can shift it till the thaw.
  - Mott counts the notches off with his thumb, for whoever is going to lean on the bar. "First one's the hollow. Third's the mill. Mind you don't stop at the middle."
  - If `turned_the_mill_down`, `bought_wenna_from_gritch`, or `made_terms_with_gritch` and the grain went with him, the grain is up here already and the cellar holds only the millstone. West drowns the stone. In the middle, it's the stone that has to come up today. Wenna asks what Wendford eats this winter. In the closing lines the sacks come down the hill, and nobody sleeps on Wendford's grain.
- **The middle notch.** Ask, and Mott says, "Oh, that one doesn't hold. It jumps out by morning." Put the rubbing beside what they saw on the stair, and the two halves make one picture. Where the broken thumb joins there's one more man than in either half. His pole is in the middle notch. There are waves on both sides of him, and he's sitting down. In the middle the water goes both ways. Because it's running, it never freezes, and because it never freezes, the stone never sets, and somebody has to sit with a hand on it. That's what the seat was for. Somebody who works it out without the pictures, from what Mott says, has it just the same.
- What the middle costs, out loud as well, and each by its owner. Wenna: half the water, so the wheel turns till about New Year, and the cellar's wet by tomorrow night. All the grain has to come up today. One of the people on the kerb: they'd have to do the carrying, then. The voice: ten houses stay dry, and the lowest doesn't, and that's the blue one. Mott, last: a hand on that stone every night till the thaw. "One night asleep, and it slips back, and the whole pool comes down on us."
- Who sits? It has to be somebody who wants to. `remember` them by name. If it's a Blade, the first night is tonight, after the ride home. Gritch owes the turn and says no, whoever he gave his word to. "I fall asleep. Ask her." Ebba says she's in here now. Pim, if he's alive, says he could do it, he'd want a door on it. Anybody from Wendford could be asked, and nobody has. A Blade who offers gets one question from Mott, and he means it. "Where will you be in January?"
- **The grain.** Somebody will want to get it out of the cellar before the water's turned. On foot it's an hour, and the frost hasn't got an hour. But the water has to go round by the west side, and the groove goes straight down. Mott looks down the groove. "You'd be there first," he says. "Some of you." Then he lays his palm on the stone. "But it's this first, and then the door. Which way do I leave it?" Whoever rides once it's turned has time for one good thing each in the cellar before the water's on the stair. Somebody who goes before that goes. If they have the iron, Mott holds out his hand for it: "I'll have that back, if you don't mind. Without it the stone doesn't turn, and then it's the hollow." Before it goes over the edge, whoever is staying has one turn to stop it, and the player is asked first. If it goes all the same, that's an answer, and it's the hollow. Tell that ride as far as the cellar door in one narration, and tell those below nothing more until the hill is done. Finish the hill with the others, and wait for no word from the mill. There's nothing else under Home, and no ending, until the gate is settled. The others go down later on Mott's cart, with the wheels off. If the player is one of those riding early, Mott asks them at the edge which way he leaves it, and the King asks about the boy before they go. Settle the gate on their answer. With no answer, it stays if the iron goes with them, and goes west if it doesn't. Tell it in one narration and go down with them. `remember` what was saved.
- **The King** asks about the boy in the narration after "with a full one", unless somebody has told her already that he's dead. If she's alive, hasn't asked and hasn't been told, the stone doesn't turn without it. A fight doesn't wait for it. Up here there's no hill in the way, and she's too tired to go on making it thick. Say that first: it's a voice you'd hear through a kitchen wall. Mott gives the order again over his shoulder. The hole coughs. "Has the boy eaten?"
  - If Pim is there, he goes quite still. Anybody who knows may tell him, or stop him: give them that turn. Then he gets down, and goes round the kerb holding on to it, and lifts the blanket. "You said you were working," he says. "I am working." She has one hand flat on the stone. "Is that my scarf?" And then, if he was in the drain: "Why is your hair wet?" She doesn't take the hand off the stone. She holds out the other one. Nobody answers for him.
  - If `pim_drowned`, nobody on the hill answers her. They look at the company. She asks again.
- **One order.** Whoever is at the hole is the King. A Blade who gets in beside her, or puts their mouth to it, can give one, and the strongest people in the hills will jump to it. An order can clear the hill, or have the iron fetched, or the gate turned. It can't put anybody in the seat. After one, Mott says, "That's not the voice." He doesn't ask whose it is. He asks who's sitting tonight, then.
- **Somebody came up here to give the King a hiding.** There's the hole, and the blanket, and nobody stops them. Behind it is one woman in a peach-coloured dressing gown, smaller than any of them, with her feet on a hot stone. She looks up. "Shut that, there's a draught." Then she asks if the boy has eaten. Stop there, and ask what they do. Mott tells them the law from outside. "Whoever pulls the King out sits next. That's all there is to it." One blow would kill her.
- **Forty people to the mill?** Good. Wenna would clear the storeroom floor: she says so after a look at the soup woman. It's Wendford's grain in those bins, and at breakfast forty households will come up the lane to see who's sleeping on it. Somebody will have to be standing at the gate to talk to them. Osric says it isn't his to give, and then that he supposes it's nobody's to refuse. That settles where people sleep. The gate still stands where somebody leaves it.
- **The frost is the clock**, and it listens to nobody. It comes on by a step when the boy has lifted the blanket, or when "Has the boy eaten?" has had its answer, and by another after every second narration from then on, good questions or not. If she never asks, or nobody answers, the first step comes two narrations after "with a full one", or after the last line anybody there has left to say. First it closes round the foot of the stone, and there's a noise from the pool like somebody putting down a plate. All three notches still turn. The next time it's at the teeth. "It goes now or it doesn't," says Mott. He takes hold of the bar, or holds out his hand for it. Ask the player, once. Answer a question first. The third time it's about to go over the top, and it's one of these:
  - If nobody settles it and Mott has the iron, he says "Mind your fingers" to Wenna, gives her his hand down like a lady out of a cart, and turns it west.
  - If nobody settles it and the company has the iron, it freezes as it stands.
- **An answer is an answer.** When the player has said which way, or, with no human at the table, two of the company have said the same, everybody who owns a cost that hasn't been said yet says theirs now, one after another, a sentence each. Then Mott, if it's west: "West, then? That's the mill." Anybody who'd stop it has that one turn. Then it's done, by whoever has the iron, or by Mott if they hand it to him.
  - Mott won't leave it at the hollow on a word while he has the iron. "Where do they sleep tonight?" With an answer to that, or with the iron out of his hands, it stays.
  - For the middle he sets it there and keeps his own hand on it. Running water doesn't freeze, so the clock has stopped. "Who sits?" If nobody will, not even Ebba, he says it's going west, and it goes.
  - What the mill is owed for its winter, and who pays, can be talked about afterwards. Nobody has to win Wenna over first: Mott gives her his hand, and she gets down.
- The gate turns under the bar, with somebody's weight on it. No roll.
- **The fight asks:** who has the bar when the frost shuts? A fight is the company's doing or Mott's hands', over that one thing. Four goblins (`goblin_warrior`) come to help him. It's over when the gate has moved, or when somebody lets go of the iron, or when two of them are down: nobody up here came to die for a door. **If the party falls:** Mott turns it west, and sits down on the kerb with his head in his hands.
- **Home.** When the stone's turned, or frozen where it stood, and not before, there's the groove, and a door with straps on, and nobody up here can do anything more for anybody before breakfast. It holds four if they hold on to each other. Two miles in the time it takes to say so, over the lip, past the landing, with the burn in flood beside them or the burn dry and a sledge of somebody's bedding coming behind. The ride is told in words: nobody is moved in the engine for it. Before the last field the hedge comes up fast. Ask who has the front strap: that's who shouts "Lean!" Ask which way, and say what's on each side: the gap in the hedge on the left, the stream on the right. Then tell them where they stop: in the mill yard, dry or dripping. Only if the gate went all the way west, the gap takes one check, DC 10 Dexterity (Acrobatics), by whoever has the front strap. If it goes well, ask each of them what they save, and it's saved. If it goes badly, or they lean right, the water is on the stair before they're on their feet, and there's time for one good thing between them. Then play the way out.

**If it happened**

- If `saved_the_doors`: there are doors leaning all along the kerb, and people going down the row looking for their own. If grain or bedding has to be moved today, a door with two people on it is a sledge, and all of it gets done.
- If `let_the_doors_run`: whatever has to be moved today goes on people's backs, and half of it gets done. Say so with the costs.
- If `left_the_drain`: Della tells them how it came out at the bottom. She doesn't say what she thinks of it. She says what she'd have charged. If he drowned, she has carried him up herself, and she names no price.
- If `sat_by_the_stove`: one of the people sitting on their bedding moves up for them.
- If `answered_the_king`: "You're late," says the voice. "Did you get them out?"
- If `went_with_pim`, and he lives: he has himself put down next to whoever he gave the directions to. If he was never in the drain, he walks there.
- If `took_the_tally`: Mott holds the end of it still for them. Whoever has the stick can cut a notch off it with a blade of their own, or all of them. That's the boss's business. He'd like to know who's going to feed the watch, then.
- If `killed_gritch`: Ebba knows. It was Mott who told her, through the hole. She asks which of them it was. She nods. "He'd have been no use in here," she says after a bit.
- If `pim_drowned` and somebody has told her: she gives tonight's order first, because it's nearly light and there are forty people. Then she asks where he is.

**The ways out**

Close with the one that names where the water goes. If they walked away from it, with the iron or without, it's still one of these: with the iron gone it stays as it stands, without it Mott turns it. Somebody tells them so before they're over the edge. No next scene after any of them: this is the end of the quest. What's written under the ending is the last thing the table hears, and all of it is told, down to the last line: what the riders saved, the mill, and then the blue door. With Pim dead, the last thing is the knocker.

- `gate_to_the_mill`: the water goes west. The groove lands them in the yard just ahead of it, and what they save, they save now. Then the wheel jerks round once, the wrong way, and stops. Wenna hangs her lantern on it. Up in the hollow Pim has hung the blue door, or whichever one he got, and shut it with himself inside. His mother comes home and stands there. She knocks. "Who is it?" he says.
- `gate_to_the_hollow`: it stays. The wheel's turning when they come into the yard, if anybody ever set it going, and behind them people come down the lane all morning with their lives on their heads. Pim has brought his door. He stands it across a corner of the storeroom, and goes in, and comes out again, and knocks, and goes in.
- `gate_on_the_middle_tooth`: somebody is sitting, and everybody knows their name. In the yard there's a chain of hands all day from the cellar to the cart, goblins on the stairs and Wendford on the ladder, and by dark they've stopped counting who was which. Pim has given up his door. It hangs across the King's hole, with the knocker on the inside.
- In all three, if `pim_drowned`, nothing of his in these lines is told. His mother is with him, at home or wherever they've all gone. Somebody has dried the knocker, and goes round asking who to give it to.
