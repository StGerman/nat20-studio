# Scene 5: the mill cellar

**Read aloud.** The stairs come down into a low cellar lit by one lantern. A girl in a floury apron is on her knees at a hand mill, roped by the wrists to an old millstone; she sees you and jerks at the rope. The two wolves in front of her have their heads down. Two goblins have arrows on the string, and a third stands by a low door at the back. The one in a dented iron cap looks you over and names his price: your purse, and the girl walks.

If the party broke in by the millrace door, read this instead: The bar splits, and you stoop through a low door into a cellar lit by one lantern. A few steps away a girl in a flour-white apron has stopped grinding at a hand mill, her wrists roped to an old millstone. A goblin stumbles back from you. Past her are two more with arrows on the string, two wolves, and one in a dented iron cap, who names his price: your purse, and the girl walks.

**What the characters can notice**

- The girl is frightened and furious. To a party that never heard her name she is the girl, until she gives it.
- The grain bins are chest-high, solid oak: something to put between you and a bow.
- The stair and the back door are narrow, one at a time: whoever holds the foot of one holds that way.
- Something is scratching in the wooden grain chute that comes down from the floor above.

**Who is here**

- Gritch (`gritch`, a `goblin_boss`) beside the millstone (`millstone`). He wants to go home with something to pay with, grain or gold, and he would rather not fight for it.
- Three goblin warriors (`goblin_warrior`): one on each side of the millstone, one at the back door (`back_door`), and a fourth there if `boss_warned` is set (the engine places it, `extra_warrior`). Two wolves (`wolf`) in front of the stone.
- Wenna Thorne (`wenna_thorne`), tied to the millstone. She wants the rope off, and then the sluice up.
- Two giant rats (`giant_rat`), which the engine brings out of the grain chute in the third round unless somebody of the party is Bloodied or down by then (`chute_rats`).

**Running it**

- **The fight asks:** Gritch at the stone, or the teeth between you and the girl?
- **If the party falls:** Gritch keeps Wenna at the quern, and Wendford's grain goes up to the hills in goblin sacks.
- A party that comes by the millrace door stands at `back_door`: `move` them there first, out of combat.
- **The price.** Before anyone fights, Gritch will let the girl go for the purse. He names no sum: whatever is in it. He makes no secret of why: it is tribute, and grain or gold will do for it. He won't be talked round, and while they talk the bows are up; stalled twice, or attacked, or with somebody off the stair and no purse, he fights: start `cellar_fight`. Nobody is surprised. Let the player say who pays and how much, and never propose a sum. A goblin carries it: `move` it beside whoever pays, `give` it the sum, `move` it to Gritch and `give` it on. He cuts her rope himself (`break_free` for `wenna_thorne`, `untied`, by `boss`), and his band goes out with the grain, by the way the party is not standing in. An attack before he is gone starts the fight after all, with Wenna free and the coin spent.
- **Terms in the fight.** Once blood is drawn the price is a deal like any other, and he has one more thing to lose. What would stop him is going home alive with something for the tribute. What he won't do is beg or be tied up: he is beaten or he walks. His goblins want to live, and they will go if he goes or falls. Coin promised in a fight changes hands once it has stopped: `give` it, the same way. `remember` what he got for it, and whether the grain went with him.
- **Wenna** is no part of the fight. Somebody beside her can untie her with their action (`untie`); then she drops behind the stone and shouts what two days down here have taught her: the back door, the thing in the chute, which bowman is slow. If she dies, the fight goes on, and nothing below that is hers happens. Once it is over, ask who carries her, and `remember` it.
- **The name.** Gritch stops being businesslike when anyone names the Hollow King. He won't say it himself, and he hit the one who did.
- **After it.** Whoever of the band is beaten and alive is the party's to answer for before they go: ask once. A short rest can be had here.
- **The sluice** is out in the yard. Wenna will not leave with it down, and she has heard boots overhead: she says both, and lets them choose how to get to the chain. It can be reached from the race too. `remember` who raises it.
- The scene ends when the party leaves with Wenna, on to `s6_wrap_up`; or on to `s3_mill_yard`, when nobody has fought the yard and the party wants the sluice or the band in it. What they carry out is how they got her: won, bought or bargained for.
- **The yard's band, if nobody fought it.** When Gritch goes, they go with him. When he is beaten and the party goes home by the race, or the wheel starts with nobody they can see at the chain, they go too, in a breath, by ear: boots and claws overhead, then away up the hill. It was Gritch who kept them there.
- The scene ends when the party leaves without her. She stays at the stone, and the grinding starts again behind them. The cellar is as they left it if they come back.
- The scene ends when the whole party is down: no next scene. Tell the loss.

**The ways out**

- `bought_wenna_from_gritch`: Gritch is gone with the coin and no fight ever started in this cellar. Call it once he is out. What a fight came to, won or bargained, the engine writes by itself.
- `left_the_yard_unfought`: Gritch was beaten in the fight here, the yard's band was never fought, and the party goes home to `s6_wrap_up`. Call it as they leave, besides what the engine wrote.
