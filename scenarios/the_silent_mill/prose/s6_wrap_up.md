# Scene 6: back on the green

**Read aloud.** Behind you, faint at first and then steady, the mill wheel is turning again, and by the time you reach the green half of Wendford has come out to hear it. Wenna runs the last stretch, and Bertil stumps out to meet her on his crutch. The reeve comes down off his porch to meet you. If wages were agreed, he weighs the purse in his palm.

If Bertil has no broken leg in the engine's state, it was healed: say "and Bertil runs too" in place of "and Bertil stumps out to meet her on his crutch".

**What the characters can notice**

- The village is grateful and loud. Bread and cider appear from nowhere.
- The reeve laughs a little too loud, and looks at the wheel as often as at the girl.
- The women from the well are back at the well, and this time they are talking about you.

**Who is here**

- Osric Hale (`osric_hale`) at his porch (`reeve_porch`).
- Bertil Pell (`bertil_pell`) and Wenna Thorne (`wenna_thorne`) together on the green.

**Running it**

- Let each character have a moment: a villager's thanks, a question about the fight, Wenna's own thanks.
- If Bertil's leg was healed, he has Wenna in his arms first and then wants whoever did it. If they are here, his thanks go to them before the rest of the company; if they did not come back, he asks after them. The green knows who it was only if it was done on the green, or someone has told it. Wenna left him on a crutch: she sees him without it before anyone tells her. If it was not, it can still be healed here, by the same rule as on the green: real healing spent on him through the engine knits the bone, and the engine's line says the leg is whole again. Healing him is no payment and changes no sum.
- Once, when the party is near her, Wenna looks back up the lane at the turning wheel: "Two days, and it's a mile. How long did the village take to notice it was quiet?" She dropped the sluice gate herself, so the wheel would stop; she says that only if asked.
- If the party bought Wenna from Gritch and never fought him, Bertil stands and listens to the wheel a while. If Wenna raised the gate, Bertil says, "You got the wheel going." Wenna, "I did." Otherwise he asks who did it. Leave the answer to someone who knows. Bertil, after a while: "What are we going to grind?"
- If the party bought Wenna from Gritch and never fought him, Wenna says it to Bertil as she reaches him, loud enough for the green: "They bought me. Gritch took the grain." That is the cause the green hears.
- If the party bought Wenna from Gritch and never fought him, Bertil's line before the purse is "Stone's not paid for. Two days dead, that's two days I can't pay him." The choices around the purse do not change.
- Buying Wenna changes no sum.
- Check the agreement before payment. If they left without terms, Osric can offer twenty now as thanks. Give them time to answer. If they refused wages, respect it and skip the transfer. Bertil's stone line still plays before Osric puts the purse away, and a `give` to Bertil from the party's own coin stays open. Pay only agreed or accepted sums through the engine. For an accepted Scene 1 bargain read `get_state`: 40 GP on `pay_forty`, else 30 GP on `pay_thirty`, else 20 GP. A fresh offer accepted here pays 20 GP regardless of earlier bargaining. Play the purse choice below before any transfer. Move Osric beside the character who won the bargain, as you remembered it (when nobody won, or the winner is dead: the human's character; if that character is dead, or no human plays: the first living character in the party's order), then `give` that character the sum in gold from Osric. If a paper was marked on the green, Osric holds out his hand for it first, lays his stick along it and runs a thumb down the notches. They agree. As the gold changes hands, Osric: "Count it. I did, twice." Tell the sum as the ledger line shows it. One character is paid; sharing is the party's own `give`.
- Asked about the loan when the party did not learn of it on the green (no `knows_miller_debt`, and nothing remembered of it), Osric smooths the front of his coat and says nothing, and Bertil's stone line plays: who lent the money stays for the party to find. A share given to Bertil is in his hand; the loan itself does not move.
- Asked when the loan falls due, Osric: "By harvest. Every coin of it is notched on my stick." No other date and no other terms.
- If the party learned of the loan on the green, Osric's eyes go to the turning wheel before they go to Wenna.
- Before anyone asks about the goblin, read whose knot is on him: the engine's record of whom the party left behind says how Snitt was left and who tied him, and if he is here, `get_state` shows it on him. What you remembered since wins over that record: someone untied him, let him go or brought him along on the way out. Then find who picked up his `scimitar` in the yard (the pick-up in the story names the item's handle), and read that character's sheet (`get_sheet`) to see they still carry it. If they own a scimitar besides, go by the story: picked up, and not given away or dropped since. If Snitt was promised his freedom (`promised_snitt_his_freedom`) and is still a prisoner, and he is here to say so or someone has told the green, the question goes first to whoever promised it, "because you gave him your word". Otherwise the knot and the blade decide. When a villager asks what is to be done with the goblin, the question goes to whoever's knot is on Snitt, "because you tied him at the mill"; if nobody's is, to whoever picked up his blade and still carries it, "because you picked it up in the yard". If Snitt is here and holds his blade himself, the villager looks at the party instead of at him. When the story doesn't show who did it, or the thing has changed hands since, the villager asks the party as a whole.
- If Snitt is here or someone has told the green he was left at the mill, tied or not, a villager asks what is to be done with the goblin. Whatever the party answers is the last word on it.
- If foes of the cellar are here alive, or someone has told the green they were left at the mill, the villager asks about those too, and about nobody else: Gritch by name if he is among them, any other as "that one". The question goes to whoever's knot is on them, else to the party as a whole. `remember` the answer in words; the goblin's endings are Snitt's only.
- If the party fought the yard to the end (`yard_to_the_end`), or you remembered that the yard's band left unfought, Osric asks whether any of them got away. If the answer is none, he nods: "Good. Then nobody carries word back to the hills," and Wenna looks at him a moment too long. On any other answer he looks up the lane toward the hills and says nothing more. If the party bought Wenna from Gritch and never fought him, this does not play: Gritch's whole band walked home.
- **The purse**, when Osric holds it out. Before the choice, the green hears the price: Bertil, behind Wenna, says to nobody, "Stone's not paid for. Two days dead, that's two days I can't pay him," and Osric does not look round; the reeve is the one who hires in Wendford. Never read the choices out as a menu: when a player's words are one of them, that choice is taken. Taking it leaves Bertil's stone unpaid; a share goes through the party's own `give` to Bertil, in a sum the player names (never propose a sum or a fraction); asking aloud is offered only when the party knows of the loan (`knows_miller_debt`, or Bertil told them under the oak), with its cause said ("you saw where his eyes went under the oak", or "Bertil told us"): Osric goes red and pushes the purse at them all the same.
- Asked aloud before the purse is out, by a party that knows of the loan, that is the third choice taken. Wenna answers what is asked of her; a question put to the reeve waits for the reeve.
- Only after an actual transfer of forty from the chest, the purse comes back to the porch empty. Nell, the reeve's niece, has been chalking the coins on her slate as he counts them out; she wipes the slate with her sleeve and holds it up to him, empty. Osric: "Go home, Nell." Nothing more is said about it, by her or by him; never say a sum, and never tie it to anything she does later.
- The hook: Wenna repeats what she heard at the mill: "His goblins said a name, the Hollow King. Gritch hit the one who did." Pause for a witness. If the name connects to something a character said earlier, let a listener act on the connection. A sceptic can ask where the speaker heard it even while doubting their story. Keep the question with that speaker. If nobody made the connection, move on. Then an old shepherd says the barrows in the Hollin Hills have been lit at night all autumn. Leave it there.
- The scene ends, and the quest with it, when pay is settled or declined and any question raised about the goblin has an answer. The closing line says what the party carries out: the pay in one hand, shared or left with Osric; the prisoner's fate as it stands (left at the mill, tied or not, set free, or here on the green), who tied him and who carries his blade when the story shows it, and, with `promised_snitt_his_freedom`, the word he was given and who gave it, as remembered; a captive from the cellar, Gritch by name, and what was settled about him; the Hollow King's name; if the party bought Wenna from Gritch and never fought him, Wendford's grain in the hills and Gritch alive with it. It stops at nightfall, before any morning the party has planned: that morning belongs to the next quest. There is no exit.

**The ways out**

Call `end_scene` at the close, after the last coin has moved and before the closing line: first one from the goblin's list if one holds, then one from the purse's. Two calls at most.

The goblin, only if he gave up in the yard (`snitt_yielded`) and the green has seen or been told what became of him:

- `killed_snitt_after_he_yielded`: he is dead by the company's hand or at its word, after his surrender was taken.
- `left_snitt_to_wendford`: by the company's last word he is Wendford's to deal with: handed over here, or left tied at the mill for the village to fetch.
- `let_snitt_go`: by the company's last word or act he is free: let go at the mill or here, or left there with no knot on him and not handed to Wendford since.
- `settled_snitt_their_own_way`: the company has decided about him, and none of the three says it truly: he leaves with them, or waits for a plan of theirs in the morning.
- If the green knows nothing of him, the question got no answer, or he slipped the knot or died by another's hand, call none.

The purse, one if it holds; none if coin left Osric any way but his own `give`:

- `gave_coin_to_bertil`: a `give` put coin from one of the company into Bertil's hand in this scene, whatever happened to the purse.
- `took_wendfords_pay`: Osric's `give` of the pay went through, the company kept it, and no coin went to Bertil in this scene.
- `left_the_pay_with_osric`: the company has none of the pay, refused in Scene 1 or here, or given back, and no coin went to Bertil in this scene.
