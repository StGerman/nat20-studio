---
place: halfway_yard
title: A good look
title_ru: Хорошенько посмотреть
matters: "Hannah shows the Lodger, a dead man nobody has claimed, to every stranger in case one knows him. Jessa is saving to buy him before anyone else can, and the player may pay, claim, speak for him or pass."
light: dim
hour: night
here: [hannah, jessa]
later: [edna, eldest_carter]
company: [saltmouth, halfway]
enter: the_bed
endings:
  - id: claimed_the_lodger
    xp: 50
    remember: claimed_the_lodger
  - id: bought_the_lodger
    xp: 50
    remember: bought_the_lodger
  - id: words_said_over_the_lodger
    xp: 50
    remember: words_said_over_the_lodger
  - id: lodger_crowned_again
    xp: 50
    remember: lodger_crowned_again
---

**Read aloud.** Hannah smooths the Lodger’s hair down with her palm and lifts a lantern.

“Those of you who’ve come a long way. Would you come a little closer, please? Have a good look at his face.”

A man steps up, bends over the bed and shakes his head. Hannah waits for him to get out of the light.

She lifts the lantern to the next face in the crowd. Yours.

**What the characters can notice**

- The nearest wheel’s still in the rut if nobody freed it. The wooden sword has been untied. In the light there’s a clean strip across his wrist where the ribbon ran. No one’s asking him to do anything else tonight.
- If Jessa had to abandon the box, she’s kneeling where the light ends, feeling down the cracks between the cobbles. If her money’s safe she’s counting it on the turned-up hem of her windbreaker. If she had to give it back, she’s still got her savings from before today.
- The account opens flat. There’s an old thumbprint beside one of the earlier totals. At the bottom of the page Hannah has entered the cost of tonight’s show. The last word on the line is Dragon. Jessa keeps her thumb up at the old total. Look back as far as the human asks. Every figure is in the book on Hannah’s page. Don’t guess one.

**Who is here**

- Hannah (`hannah`) holds the light for the travellers at the bed (`the_bed`). She wants one of them to stay by the bed after looking. The Lodger remains quite still.
- Jessa (`jessa`) has come back for her own purpose, by the rut (`the_rut`). Give her time to carry it through. Edna is with the carters beyond the ring of light, at the gate carts (`gate_carts`). The company is in the yard: tell where each stands only when the human looks.

**Running it**

- Let the human decide what to do with the light. Offer “Ask her to turn his face towards me.” / “Ask who brought him here.” / “Step aside for the next person.” Someone with a practice for the unclaimed might be offered “Say the words I know for the dead.” Anyone can do it. Don’t fill in a prayer, a memory or recognition for them.
- Looking closely uses the same evidence as in the yard. If this is the first real examination and Medicine succeeds, give only “He never drowned. Something kept him the way peat keeps things. How long, the skin doesn’t say.” If it fails, the ribbon mark is all the light gives up. Jessa takes the human’s hand if offered and shows where the knot was. She’s been tightening it all afternoon.
- If asked why the crowd, or as the last stranger comes forward, Hannah says, “Somebody might know him this year.” Anyone who asks about the first night gets the carter’s question. “He offered to take him home for nothing. Wanted to know which house to stop at.” If challenged about showing the one guest whose leave she never asked, she lowers the lantern. “I’d show him just to his family if I knew which ones they were.”
- Take an unexpected rite, kindness or protest seriously. Give the response to one person. At words for the dead the eldest carter (`eldest_carter`) takes his corduroy cap off halfway through and stands there holding it as if someone might come and collect it. Hannah asks “At home, after the words, what do you do with them?” Wait for the answer. If the human gives them to the sea, “We haven’t got a sea.” She looks down. “Not one I’d give him to.” Jessa may ask “Does that mean he’s buried now?” No recital by the company.
- If the human thinks of sending a likeness, Hannah turns the light to whichever side the artist asks for. The show wagon painted with stars goes back to town in the morning. Find out who will make the drawing, who takes it and what they have leave to show. A portrait can leave without anyone learning his name. Don’t supply a successful search.
- Before anyone closes a sale, let Jessa arrive with the box. If no one has asked, she opens the account to the thumbprint and asks the human to hold the book there. She has to use both hands to count her savings. “I’ve got enough now. For what he cost when he was three.” Asked what for, “To buy him.” Give that answer a moment. “So nobody else can.” If the human learnt this earlier, go straight to what she does about it.
- Let the human act on the difference between that line and tonight’s. They can help find a dropped silver piece, ask whose idea the birthday was, pay, object, offer a home or change the arrangements with Hannah. At five Jessa asked for the first birthday pie. If she’s asked whether she’d like the charge for it taken off, she thinks a moment. “Was there a pie?” Let Hannah answer. “Then leave it on.” A gift already paid for is on the account at cost.
- If she’s still saving, Jessa puts what she can spare of her savings on the counter, with `give` to Hannah; the box’s silver is no part of it. If the human already spotted the danger of lowering a stranger’s price, she asks for her own account straight away. Otherwise let her work it out. “On account.” Hannah turns back to the Lodger’s page. Jessa holds the page down. “On mine.” Jessa’s money goes on her own line in the book. No other buyer gets her savings. If someone takes responsibility, Jessa shuts the box. “Do I still bring the pie here?” Hannah nods.
- A claim of kinship gets a hearing before a coin changes hands. Hannah asks “Who am I giving him to?” A claim the hero’s entry supports is heard. Any other goes to the engine. Success can win her trust without establishing his identity. On failure she keeps the bed beside her and offers to take a message for the family. The sale and the vigil remain open. He gets no canonical name.
- Show the book’s price before a purchase, 62 gp tonight. Coin reaches Hannah with `give`, from whoever pays, and several hands may pay towards it. Hannah honours a full payment, however hard it is for her. Next of kin pay nothing. Before accepting a mark or money Hannah explains the arrangement. “He sleeps here. Whose name shall I put the room under?” Give them time to reconsider. She leaves the man in his bed at the Halfway, rules through the offer of sale and puts the new name in the book.
- Accepted kinship takes `claimed_the_lodger`. He stays with Hannah under the claimant’s name.
- Full payment takes `bought_the_lodger`. He stays with Hannah under the buyer’s name.
- Otherwise, words spoken over him take `words_said_over_the_lodger`.
- Otherwise the ordinary close is `lodger_crowned_again`. “We had people all the way back to the gate looking at him.”

**Nearby at the close.** Hannah and Jessa beside the guest and the book. Edna is away with the carters.

**Next.** Close with `end_scene` on the one that happened. The wagon is `p6_at_the_wagon`.
