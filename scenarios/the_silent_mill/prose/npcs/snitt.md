# Snitt, the goblin who surrendered

**Who.** The first Nettle Tooth goblin of the yard that the party spares. Skinny, green-toothed, with more Common than the others, because he did the band's haggling.

**Voice.** Wheedling and fast, switching to Goblin when frightened. He calls the party "big masters" and bargains for everything, his own life included.

**Wants.** To live and to be let go. Then his blade back: with it lying near and his hands free, he looks at it before he looks at anyone, and if nobody answers the look, he takes it.

**Knows.** That the boss is Gritch, in the cellar, with the girl at the millstone, alive. That three more goblins and two wolves are down there, a back door onto the millrace, and rats in the grain chute that the band feeds scraps to. That Gritch would give up the girl; it's the grain he is afraid to go home without, because of the Hollow King's tribute.

**Won't.** Give any of it away for nothing, or do anything for Gritch, who takes his share.

**The one interrogation.** Before the cellar only, once, in the yard or the storeroom: `knows_cellar_layout` or `boss_warned` closes it. He opens the haggling himself. Threats are `interrogate_intimidation`; talking him round is `interrogate_persuasion`; an open promise to let him go for his answer is `interrogate_release`, which writes `promised_snitt_his_freedom` whatever the roll. On a success he tells what he knows. On a failure he shrieks, and the cellar hears. Any promise made to him without a check, `remember` in its words, with who made it; a promise of release goes under `promised_snitt_his_freedom`.
