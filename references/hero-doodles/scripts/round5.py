# Hero doodles, round 5 (2026-12-19): Stas took sheet 6 (the kobold woman in a headscarf) as the hand and the tone
# ("the funniest"; a doodle must at least be funny) and asked for a satyr, a gnome and an elf, he and she, and for dark
# glasses as an experiment, on kobolds and gnomes first. The v4 recipe: one sheet of four at 2k ($0.10 a call), FLUX 3
# edit, a blank sheet first, then the map's own pencil doodles as hand references.
# usage: python3 -I round5.py <out dir> <job> ...      job = <species>-<who>[+glasses], e.g. gnome-she+glasses
import base64, io, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

OUT = sys.argv[1]
VER = os.environ.get("VER", "v5")
K = os.environ["FAL_API_KEY"]
TAKE = os.environ.get("TAKE", "")   # 1, 2, 3: several draws of one slot, each with its own seed
MODEL = os.environ.get("MODEL", "flux3")   # flux3 | klein (FLUX.3 Klein) | nb3 (Nano Banana 3)
MAP = "/mnt/project-files/worlds/wend/mapgen/out/doodles/"
REFS = ["d_ring_hands-raw.png", "d_halfway_bed-raw.png"]
PICK = "/mnt/project-files/assets/generations/hero-doodles-v1/kobold-she-kerchief-sheet-refs-v4-raw.png"  # sheet 6, Stas's pick
# From v7 (Stas, 00:17Z to 00:20Z, beside the title page's quill): more contrast or hatching, the quill's weight on the
# dark page, more post-dark fantasy; the kobold woman in a headscarf was great, the gnomes too soft and doll-like.
# The v5/v6 words are in those rounds' prompt files.
HAND = ("a small, quick margin drawing in dark soft pencil pressed hard, the kind a tired traveller scratches beside a note on "
        "a map: a firm dark wobbly outline, simple shapes, simple mitten hands that still close in a plain fist round whatever they hold, no careful anatomy, and bold rough hatching that "
        "fills the shadowed side of the figure, the folds of the cloth and the dark of the metal, so that each figure has "
        "strong darks against bare white paper and would still read as a white shape on black; crude and quick, never "
        "polished, never a clean cartoon")
# v9: Stas, 12-19 13:47Z: «делай их милыми и чуть суровыми но не грустными». Zoya's read: hard times are ordinary here,
# no catastrophe stands behind the figures.
STYLE = ("The mood is dark fantasy where hard times are ordinary: worn, patched, mended gear on small stubborn people who "
         "get on with it. Every figure is endearing and a little stern: a firm shut mouth, a steady level look, brows set, "
         "standing squarely, proud of what they carry, and funny because they are perfectly serious about themselves. "
         "Never sad: no drooping eyes, no downturned mouth, no tears, no slumped shoulders, no weariness. Likeable at "
         "first glance without being a doll: no button noses, no huge eyes, no grin for the viewer, not a children's "
         "book. Dark pencil only, no colour at all, no brown, no text, no letters, no numbers, no frame, no "
         "ground line, no buildings, no cast shadow on the ground, no paper texture. Pure white background.")
# Stas, 00:20Z: the glasses need not be round; they must read as a style accessory
SHADES = {
    "he": "broad angular dark sunglasses with a straight top edge and thick frames",
    "she": "pointed cat-eye dark sunglasses with upswept corners and thick frames",
}
GLASSES = (" In all four the figure also wears {shades}, a worn, cheap thing worn with great style, the lenses filled in "
           "solid dark with the pencil; the eyes are hidden behind them and the face stays perfectly serious. Every one of "
           "the four figures, the last one too, wears them and everything else said above.")

# who a species is, what marks "she" (a thing worn or the build), and the gear's fit: small folk drown in it
SPECIES = {
    "kobold": {
        "is": ("a child-sized, thin little dragon-like lizard person standing upright: a lizard's head with a long blunt snout "
               "like a small crocodile's, no ears at all, no fur, no whiskers, two small horns swept back from the top of the "
               "head, a thick lizard tail that curls at the tip, and eyes squinted to two short lines against the light. The "
               "skin is smooth and bare, drawn as a plain outline with no hatching on it; never a rat, a mouse or a goblin"),
        "he": " A lighterman's iron cargo hook is stuck through his belt and a coil of wet rope hangs over one shoulder, in all four.",
        # v9: Klein made a hood of "like a bonnet"; and she alone keeps the dark glasses (Stas, 12-19 13:45Z)
        "she": (" She wears a small triangular kerchief tied flat over the top of her head and knotted under her chin, the way "
                "a village granny wears one, with her two horns sticking up through two holes in the cloth, both horns "
                "clearly seen above the kerchief; her whole snout and face stay "
                "bare; it is never a hood or a cowl and nothing lies on her shoulders. She also wears pointed cat-eye dark "
                "sunglasses of cheap scratched plastic with upswept corners and thick frames, a worn thing worn with great style, the lenses "
                "filled in solid dark; in all four."),
        "same": "the same face, horns and build", "whole": "head to feet and tail", "fit": "small",
    },
    "gnome": {
        "is": ("a very small, wiry person, knee-high to a man, with a long sharp nose, big ears that stick out, short legs "
               "and big boots, in a tall pointed felt cap as long as the rest of them, bent over at the tip, with a hard "
               "knowing look. Plain outline; never a garden "
               "ornament, never a dwarf in armour plates, never a doll"),
        "he": " He has a bushy moustache wider than his face and a bare shaved chin, no beard, in all four.",
        "she": (" She has two thick stiff braids that stick straight out sideways from under the cap, and a long apron over "
                "whatever she wears, in all four; no beard, no moustache."),
        "same": "the same face, nose, cap and build", "whole": "cap tip to shoes", "fit": "small",
    },
    "dwarf": {
        "is": ("a short, very broad person, nearly as wide as tall, almost a square with a head on it: no neck, a big bulb of "
               "a nose, small eyes under heavy brows drawn as one line, short thick arms and legs and heavy boots, with a "
               "plain round iron cap that sits low on the brows. Stern and unimpressed, chin up, mouth a firm straight line; never sorrowful. Plain smooth outline; never a garden "
               "gnome, no pointed hat, no plate armour"),
        "he": " He has a beard so long that it is tucked into his belt and still hangs out below it, in all four.",
        "she": (" She has no beard; one plait as thick as her arm hangs down her front, tucked into her belt the way a "
                "dwarf man tucks in his beard, and still hangs out below it, in all four."),
        "same": "the same face, nose, cap and build", "whole": "cap to boots", "fit": "small",
    },
    "human": {
        "is": ("the most ordinary person there is, of ordinary height and build, standing straight under the load, with a "
               "square plain face, a big plain nose, a firm shut mouth and a level, unimpressed look, carrying on their back "
               "everything they own: a pack taller than "
               "their head with a cooking pot, a rolled blanket and a spare boot tied to it. Plain outline; nothing heroic "
               "about them at all"),
        "he": " He has a thick brush of a moustache and three days of stubble, in all four.",
        "she": " Her hair is pinned in a tight bun and her long skirt is hitched up into her belt for walking, in all four.",
        "same": "the same face, pack and build", "whole": "head to feet", "fit": "plain",
    },
    "halfling": {
        "is": ("a small round person half a grown man's height, with curly hair, a round nose and big feet in split "
               "boots that show the toes, who wears a dented iron cooking pot on the head as a helmet, the handle sticking "
               "out to one side, and a wooden spoon tucked in the belt. Plain outline; never a child, never a gnome, no "
               "pointed hat"),
        "he": " He has curly side-whiskers down to the jaw, in all four.",
        "she": " Her curly hair bursts out from under the pot in a cloud on both sides, and her skirt has two big bulging patch pockets, in all four.",
        "same": "the same face, pot and build", "whole": "pot to boots", "fit": "small",
    },
    "goblin": {
        "is": ("a small, skinny, bandy-legged person no taller than a child, with huge bat ears that stick out sideways, a "
               "long pointed nose, a young sharp face with quick narrowed sly eyes, a wide firmly shut mouth, chin up, and three purses of different sizes "
               "hanging from the belt, the biggest one sewn shut. Plain outline; never a lizard, "
               "no tail, no horns"),
        "he": " He wears a flat cloth cap pulled down over one eye, in all four.",
        "she": " Her hair is tied up in two short tufts with string, and her skirt is all patches, in all four.",
        "same": "the same face, ears and build", "whole": "ears to feet", "fit": "small",
    },
    "hobgoblin": {
        "is": ("a tall, lean, hard person, kin to goblins but a head taller than a man, with a flat nose, pointed ears swept "
               "back and a grim shut mouth, who stands at rigid attention in every one of the four: heels together, back "
               "like a plank, chin tucked in, eyes straight ahead, every buckle done up and every strap squared, "
               "whatever they hold held at an exact drill angle. Plain outline; never small, never hunched"),
        "he": " His hair is cropped to bristle and his jaw is shaved clean, in all four.",
        "she": " Her hair is pulled back into a small hard knot at the nape, not one hair loose, in all four.",
        "same": "the same face, ears and bearing", "whole": "head to boots", "fit": "tall",
    },
    "orc": {
        "is": ("a big heavy person with long thick arms, a low brow, a broad jaw and two lower tusks that stick up over the "
               "upper lip, grim and scarred, who has one small daisy tucked behind one ear and is perfectly serious about "
               "it. Plain outline; never green shading, never a pig's snout, never a snarl"),
        "he": " His head is shaved and one old scar crosses his brow, in all four.",
        "she": " Her hair is tied in a topknot with a rag and a single big ring hangs from one ear, in all four.",
        "same": "the same face, tusks and build", "whole": "head to boots", "fit": "tall",
    },
    "dragonborn": {
        "is": ("a tall, proud person with a dragon's head on a person's body: a long scaled muzzle, a row of short horns "
               "swept back from the brow, no hair, no wings, a thick tail held stiffly off the ground, the chest thrown out "
               "and the chin lifted, with one thin curl of smoke rising from one nostril. The scales are a few curved "
               "strokes on the muzzle and the tail, the rest a plain outline; never a small lizard, never a full dragon"),
        "he": " The front of whatever he wears has one scorched hole in it, just under the chin, in all four.",
        "she": " A row of small rings runs along one horn and a string of big round beads hangs round her neck, in all four.",
        "same": "the same face, horns and bearing", "whole": "horns to feet and tail", "fit": "tall",
    },
    "tiefling": {
        "is": ("a lean, wary person with two long horns that sweep back from the brow, eyes with no pupils, and a long thin "
               "tail that ends in a spade tip and curls up behind them, who has pushed a wine cork onto the sharp tip of "
               "each horn, for other people's safety, and is perfectly serious about it. Plain outline; never wings, never "
               "hooves, never a pitchfork, never a grin"),
        "he": " He has a thin moustache with waxed points, in all four.",
        "she": " Her long straight hair hangs to the waist and a small ring hangs from each ear, in all four.",
        "same": "the same face, horns and tail", "whole": "horns to feet and tail", "fit": "tall",
    },
    "goliath": {
        "is": ("an enormous person, a giant's kin, a head and a half taller than any man, with huge shoulders, a "
               "heavy brow and plain dark lines marked on the skin of the scalp and arms, who stoops with the head ducked "
               "as if always standing under a ceiling that is too low. Everything they hold looks like a toy in their "
               "hands. Plain outline; never fat, never a troll"),
        "he": " He is bald, his head marked with the same plain lines, with a jaw like a shovel, in all four.",
        "she": " Her hair is tied in a high bun on the very top of her head, which makes her duck lower still, in all four.",
        "same": "the same face, markings and build", "whole": "head to feet", "fit": "tiny",
    },
    "satyr": {
        # v5 drew a goat's head on a man: v6 says whose face it is, and takes the fur down to a few strokes
        "is": ("a goat-legged person about a man's height. Above the waist an ordinary person: a person's head with a human "
               "face, a human nose and mouth and a round human chin, never a goat's muzzle or snout, and bare human arms and "
               "hands. Below the waist a goat's hind legs that bend backward at the hock and end in cloven hooves, with a "
               "short goat tail that sticks up. On the head two ridged goat horns that curl back out of curly hair, and long "
               "goat ears that stick out sideways. The legs are a plain outline with five or six short strokes for shag, "
               "no fur drawn anywhere else. A long knitted scarf is wound twice round the neck against the cold, in every one of the four. Half-closed eyes and a small smug smile, far too pleased with themself; no pipes, no flute; never "
               "a goat standing up, never a devil, never a child"),
        "he": " He has a little pointed goat beard and chews a long straw, in all four.",
        "she": (" She has no beard; a big ribbon is tied in a large plain bow on each horn, clearly seen, in all "
                "four."),
        "same": "the same face, horns, ears and goat legs", "whole": "horns to hooves", "fit": "tall",
    },
    "elf": {
        "is": ("a very tall, very thin person, all neck, arms and legs, like a stretched figure, with a long narrow calm "
               "face and enormously long pointed ears that stick out sideways far past the shoulders, who is dozing on "
               "their feet, bolt upright with the chin lifted, eyes shut to two small arcs like a contented cat's, the mouth "
               "a short straight calm line, with one long ear turned to listen all the same; serene, never sorrowful. "
               "Plain smooth outline; never a fairy with wings, never a child"),
        "he": " His straight hair is tucked behind the ears and cut at the jaw, in all four.",
        "she": (" Her straight hair falls all the way to the ground and trails behind her on it like the train of a dress, "
                "with the long ears poking out through the hair, in all four."),
        "same": "the same face, ears and build", "whole": "head to feet", "fit": "tall",
    },
}
# v10: Stas, 12-19 14:27Z: «почему персонажи держат мечи и топоры не за рукоять?» The axe is held, not carried.
AXE = "a greataxe held upright at the side in one fist, the fist closed round the lower end of the haft, the butt of the haft near the ground and the axe head up above the shoulder"
GEAR = {
    "small": {
        "fighter": "in a mail shirt that hangs to the knees, a longsword held point up in one fist, the fist closed round the grip between the crossguard and the pommel, and a round shield nearly their own size on the other arm",
        "cleric": "in a mail shirt that hangs to the knees, a mace held head up in one fist, the fist closed round the lower end of its handle, and a round shield on the other arm, a plain round tin disc on a cord around the neck",
        "wizard": "in a plain long coat, leaning on a wooden staff taller than themself, a thick book clamped under the other arm",
        "barbarian": "bare-chested in a rough hide kilt, a greataxe held upright at the side in one fist, the fist closed round the lower end of the haft, the butt of the haft near the ground and the axe head up above the shoulder, the axe far too big for them",
        "barbarian-she": "in a rough hide tunic belted with rope, a greataxe held upright at the side in one fist, the fist closed round the lower end of the haft, the butt of the haft near the ground and the axe head up above the shoulder, the axe far too big for her",
    },
    "tall": {
        "fighter": "in a mail shirt much too short for them, a longsword held point up in one fist, the fist closed round the grip between the crossguard and the pommel, and a small round shield on the other arm",
        "cleric": "in a mail shirt much too short for them, a mace held head up in one fist, the fist closed round the lower end of its handle, and a small round shield on the other arm, a plain round tin disc on a cord around the neck",
        "wizard": "in a plain long coat, leaning on a wooden staff, a thick book clamped under the other arm",
        "barbarian": "bare-chested in a rough hide kilt, a greataxe held upright at the side in one fist, the fist closed round the lower end of the haft, the butt of the haft near the ground and the axe head up above the shoulder",
        "barbarian-she": "in a rough hide tunic belted with rope, a greataxe held upright at the side in one fist, the fist closed round the lower end of the haft, the butt of the haft near the ground and the axe head up above the shoulder",
    },
}

GEAR["plain"] = {
    "fighter": "in a mail shirt, a longsword held point up in one fist, the fist closed round the grip between the crossguard and the pommel, and a round shield on the other arm",
    "cleric": "in a mail shirt, a mace held head up in one fist, the fist closed round the lower end of its handle, and a round shield on the other arm, a plain round tin disc on a cord around the neck",
    "wizard": "in a plain long coat, leaning on a wooden staff, a thick book clamped under the other arm",
    "barbarian": "bare-chested in a rough hide kilt, %s",
    "barbarian-she": "in a rough hide tunic belted with rope, %s",
}
GEAR["tiny"] = {
    "fighter": "in a mail shirt that ends above the belly like a bib, a longsword that looks like a table knife held point up in one fist closed round its grip, and a round shield the size of a saucer on the other arm",
    "cleric": "in a mail shirt that ends above the belly like a bib, a mace like a rattle in one fist and a round shield the size of a saucer on the other arm, a plain round tin disc on a cord around the neck",
    "wizard": "in a plain coat that ends at the hips, holding a wooden staff like a walking cane that reaches only to the waist, a thick book pinched under the other arm like a notebook",
    "barbarian": "bare-chested in a rough hide kilt, %s, the axe looking like a hatchet",
    "barbarian-she": "in a rough hide tunic belted with rope, %s, the axe looking like a hatchet",
}
for _fit in ("plain", "tiny"):
    for _k in ("barbarian", "barbarian-she"):
        GEAR[_fit][_k] = GEAR[_fit][_k] % AXE

# v11 (2026-12-19). Stas, 14:51Z, pasted a review of the jokes (jokes-review-pasted-2026-12-19.md: "a funny picture, not a
# funny caption"; one joke a trade, one a people, each big enough to read when the figure is a thumb high; "Draw them
# with dignity"). Zoya read it (jokes-review-zoya-2026-12-19.md). Stas, 15:06Z: «У Зои проблема что она не понимает что
# это будет изображение давай убедимся что если птица по крупная и видна на картинке, еще давай без лишнего визуально
# шума пластырь как раз такой шум лучше совсем без шутки чем с плохой. В целом забудь про правило анахранизма для этой
# картинки ее главная задача просто быть милым дудлом в начала главы». So: the review's picks, no plaster, a big bird,
# calm faces, nothing odd beyond the two jokes; the bible's anachronism rule is not applied to these drawings.
def _v(ver):
    try:
        return int(ver.lstrip("v"))
    except ValueError:
        return 0
if _v(VER) >= 11:
    STYLE = ("The mood is dark fantasy where hard times are ordinary, drawn with affection: small stubborn people in plain "
             "worn gear who get on with it. Every figure is endearing at first glance. Every absurd detail is a perfectly "
             "sensible solution to a real everyday problem, and the character is entirely unaware of being funny. Draw them "
             "with dignity: a calm steady face with the mouth shut, never a face pulled to sell the joke, no grin, no wink. "
             "Never sad: no drooping eyes, no downturned mouth, no slumped shoulders. Not a doll and not a children's book: "
             "no button noses, no huge eyes. Each odd thing named above is drawn big and clear, so that it still reads when "
             "the figure is a thumb high, and nothing else odd is added: no extra patches, pouches, trinkets, scars or "
             "clutter. Dark pencil only, no colour at all, no brown, no text, no letters, no numbers on anything, no frame, "
             "no ground line, no buildings, no cast shadow on the ground, no paper texture. Pure white background.")
    _SWORD = "a longsword held point up in one fist, the fist closed round the grip between the crossguard and the pommel"
    _SHIELD = ("on the other arm a round wooden shield that was once split in two and is nailed back together with two rough "
               "planks crossed over its face, the ends of the planks sticking out past the rim")
    _MACE = ("a huge heavy mace held head up in one fist, the fist closed round the lower end of its handle, with a big festive "
             "ribbon bow tied round the mace just under its head, the two long ribbon ends hanging down")
    _BOOK = ("with a monstrously thick book almost as big as their whole torso clamped under one arm, long paper bookmarks "
             "sticking out of it in all directions, its cover and spine blank; the figure leans over to the book's side under "
             "its weight and props itself up with a plain wooden staff held in the other fist")
    _MITTENS = ("and on both hands small knitted child's mittens, joined to each other by one long string that runs up over the "
                "shoulders and behind the neck; the mittens and the string are clearly seen")
    def _gear(tail=""):
        return {
            "fighter": f"in a plain mail shirt, {_SWORD}, and {_SHIELD}{tail}",
            "cleric": f"in a plain mail shirt with a plain round tin disc on a cord around the neck, {_MACE}, the other hand resting on the belt, no shield{tail}",
            "wizard": f"in a plain long coat, {_BOOK}{tail}",
            "barbarian": f"bare-shouldered in a rough hide worn over one shoulder and belted, {AXE}, {_MITTENS}{tail}",
            "barbarian-she": f"in a rough sleeveless hide tunic belted with rope, {AXE}, {_MITTENS}{tail}",
        }
    GEAR = {"small": _gear(), "tall": _gear(), "plain": _gear(),
            "tiny": _gear("; everything they hold looks a size too small in their huge hands")}
    S = SPECIES
    S["human"].update({
        "is": ("the most ordinary person there is, of ordinary height and build, standing straight, with a square plain face "
               "and a big plain nose, carrying on their back an impossibly big travelling pack that towers high above their "
               "head, with one small wooden stool tied on the very top of it, legs up. Plain outline; nothing heroic about "
               "them at all"),
        "he": " He has a thick brush of a moustache, in all four.",
        "she": " Her hair is pinned in a tight bun and she wears a long plain skirt, in all four."})
    S["halfling"].update({
        "is": ("a small round person half a grown man's height, with curly hair, a round nose and big feet in plain boots, who "
               "wears an iron cooking pot upside down on the head as a helmet, its one long straight handle sticking far out "
               "to one side, and a wooden spoon tucked in the belt. Plain outline; never a child, never a gnome, no pointed hat"),
        "she": " Her curly hair bursts out from under the pot in a cloud on both sides, in all four."})
    S["dwarf"].update({
        "is": ("a short, very broad person, nearly as wide as tall, almost a square with a head on it: no neck, a big bulb of "
               "a nose, small eyes under heavy brows drawn as one line, short thick arms and legs and heavy boots, with a "
               "plain round iron cap. Stern and unimpressed, chin up; never sorrowful. Plain smooth outline; never a garden "
               "gnome, no pointed hat, no plate armour"),
        "he": (" His long thick beard is rolled up into one neat fat horizontal roll under his chin, like a bedroll, and held "
               "by two leather straps with buckles, in all four."),
        "she": (" She has no beard; her one heavy plait is rolled up into the same neat fat roll, like a bedroll, worn on one "
                "shoulder and held by two leather straps with buckles, in all four.")})
    S["gnome"].update({
        "is": ("a very small, wiry person, knee-high to a man, with a long sharp nose, big ears that stick out, short legs and "
               "big boots, in a pointed felt cap nearly as tall as the gnome; the top third of the cap is bent over at a sharp "
               "right angle and splinted on the outside with two little wooden sticks bound on with cord, like a broken leg. "
               "Plain outline; never a garden ornament, never a dwarf, never a doll"),
        "she": " She has two thick stiff braids that stick straight out sideways from under the cap, in all four; no beard, no moustache."})
    S["elf"].update({
        "is": ("a very tall, very thin person, all neck, arms and legs, barefoot, with a long narrow calm face and enormously "
               "long pointed ears that stick straight out sideways far past the shoulders, who stands bolt upright with the "
               "chin lifted, eyes closed to two small arcs like a contented cat's and a serene face; a plump round bird as big "
               "as the elf's fist, drawn dark and clear, sits on top of one long ear and faces the same way as the elf. Plain "
               "smooth outline; never a fairy with wings, never a child, never sorrowful"),
        "she": " Her straight hair falls to her waist behind the ears, in all four."})
    S["orc"].update({
        "is": ("a big heavy person with long thick arms, a low brow, a broad jaw and two lower tusks that stick up over the "
               "upper lip, grim and calm, who wears on the head a neatly woven wreath of big field daisies, the flowers large "
               "and clear all the way round. Plain outline; never green shading, never a pig's snout, never a snarl"),
        "he": " His head is shaved bald under the wreath, in all four.",
        "she": " Her hair is tied in a topknot that sticks up through the wreath, in all four."})
    S["goliath"].update({
        "is": ("an enormous person, a giant's kin, a head and a half taller than any man, with huge shoulders, a heavy brow "
               "and a few plain dark lines marked on the skin of the scalp and arms, who stoops a little with the head ducked, "
               "as if always standing under a ceiling that is too low. Plain outline; never fat, never a troll")})
    S["dragonborn"].update({
        "is": ("a tall, proud person with a dragon's head on a person's body: a long scaled muzzle, a row of short horns "
               "swept back from the brow, no hair, no wings, a thick tail held stiffly off the ground, the chest thrown out "
               "and the chin lifted, with one thin curl of smoke rising from one nostril, who wears a big white bib tied round "
               "the neck over the chest, its edges uneven and charred black, with several holes burnt clean through it. The "
               "scales are a few curved strokes on the muzzle and the tail, the rest a plain outline; never a small lizard, "
               "never a full dragon"),
        "he": "",
        "she": " A row of small rings runs along one horn, in all four."})
    S["satyr"]["is"] = (
        "a goat-legged person about a man's height. Above the waist an ordinary person: a person's head with a human "
        "face, a human nose and mouth and a round human chin, never a goat's muzzle or snout, and bare human arms and "
        "hands. Below the waist a goat's hind legs that bend backward at the hock, with a short goat tail that sticks up. "
        "On the head two ridged goat horns that curl back out of curly hair, and long goat ears that stick out sideways. "
        "On both goat legs they wear neat white socks with turned-down cuffs, pulled up over the shag, and out of the "
        "bottom of each sock sticks a bare cloven hoof. A small smug closed-mouth smile, well pleased with themself; no "
        "pipes, no flute; never a goat standing up, never a devil, never a child")
    S["satyr"]["he"] = " He has a little pointed goat beard, in all four."
    S["goblin"].update({
        "is": ("a small, skinny, bandy-legged person no taller than a child, with huge bat ears that stick out sideways, a "
               "long pointed nose, a young sharp face and a wide firmly shut mouth, with a heavy iron padlock hanging from "
               "each ear on a ring like an earring, each padlock as big as the goblin's fist; one ear is dragged visibly lower "
               "than the other by the weight. Plain outline; never a lizard, no tail, no horns"),
        "he": " He wears a flat cloth cap, in all four.",
        "she": " Her hair is tied up in two short tufts with string, in all four."})
    S["hobgoblin"]["is"] = (
        "a tall, lean, hard person, kin to goblins but a head taller than a man, with a flat nose, pointed ears swept "
        "back and a grim shut mouth, who stands at rigid attention in every one of the four, heels together, back like a "
        "plank, chin lifted; across the left side of the chest hangs one neat row of three big medals on identical short "
        "ribbons, and the three medals are plainly a spoon, a key and a small horseshoe. Plain outline; never small, "
        "never hunched")
    S["kobold"]["he"] = (" He wears a huge flat straw hat with a wide brim; both his horns poke up through the crown with "
                         "frayed straw sticking out round them, and the hat sits on the horns a little askew, in all four.")

# v12: what the v11 sample (8 sheets) showed. The book came out an ordinary book, one mitten of two was drawn and the
# string was lost, the dwarf's beard was not rolled, the elf's bird was small and sat on the head, the tiefling's
# pupil-less eyes read as a mask.
if _v(VER) >= 12:
    _BOOK = ("hugging to the chest with one arm a closed book of monstrous thickness, as thick as the figure's own body is "
             "wide and as tall as from their chin to their knees, with a dozen long paper strips hanging out of its pages "
             "as bookmarks, its cover and spine blank; the other fist holds a plain wooden staff planted on the ground, and "
             "the figure leans back a little under the book's weight")
    _MITTENS = ("and both hands are in big thick knitted mittens with a zigzag band across each, the mitten on the axe closed "
                "round the haft; one thick cord joins the two mittens, running from the cuff of one mitten up the bare arm, "
                "over both shoulders in front of the neck like a loose collar, and down the other bare arm to the other "
                "mitten, drawn as one dark clear line")
    GEAR = {"small": _gear(), "tall": _gear(), "plain": _gear(),
            "tiny": _gear("; everything they hold looks a size too small in their huge hands")}
    S["dwarf"]["he"] = (" His beard is not hanging loose: it is rolled up from the bottom into one fat tight roll, a thick "
                        "sausage of hair as wide as his face, lying across his chest just under the chin like a soldier's "
                        "rolled blanket, with a spiral seen at each end of the roll, and two leather belts with buckles are "
                        "strapped round the roll to keep it shut, in all four.")
    S["dwarf"]["she"] = (" She has no beard; her one heavy plait is rolled up into one fat tight roll, a thick sausage of "
                         "hair with a spiral seen at each end, carried on one shoulder like a soldier's rolled blanket, with "
                         "two leather belts with buckles strapped round the roll, in all four.")
    S["elf"]["is"] = (
        "a very tall, very thin grown person, all neck, arms and legs, barefoot, with a long narrow calm face, a long "
        "straight nose and enormously long pointed ears that stick straight out sideways far past the shoulders, who "
        "stands bolt upright with the chin lifted, eyes closed to two small arcs like a contented cat's and a small "
        "level shut mouth; a big fat round bird, as big as the elf's whole head, drawn dark with heavy pencil, sits out "
        "on one long ear, halfway along it, as on a branch, facing the same way as the elf, and the ear sags a little "
        "under the bird's weight. The bird is the first thing one sees. Plain smooth outline; never a fairy with wings, "
        "never a child, never sorrowful")
    S["tiefling"]["is"] = S["tiefling"]["is"].replace("eyes with no pupils", "narrow wary eyes under straight brows")

# v13: what the v12 sample (8 sheets) showed. The bird, big and on the ear, works but on one to three figures of four;
# Klein keeps the axe hand bare and draws one mitten, never the string; the book stays an ordinary book in the arms.
if _v(VER) >= 13:
    _BOOK = ("standing beside one giant closed book that stands upright on the ground on its bottom edge: the book reaches "
             "as high as the figure's chest and is as thick as a tree stump, a dozen long ribbon bookmarks hang out of its "
             "pages, its cover and spine are blank; the figure rests one elbow on top of the book as on a fence post and "
             "holds a plain wooden staff in the other fist")
    _MITTENS = ("with both hands bare; round the neck hangs one thick cord, and from each end of the cord dangles a big "
                "knitted mitten with a zigzag band, so that the two mittens hang side by side on the belly, each as big as "
                "the figure's head, the cord drawn as one dark clear line")
    GEAR = {"small": _gear(), "tall": _gear(), "plain": _gear(),
            "tiny": _gear("; everything they hold looks a size too small in their huge hands")}
    S["elf"]["is"] = S["elf"]["is"].replace(
        "a small level shut mouth", "a faint contented closed-lip smile").replace(
        "The bird is the first thing one sees.",
        "The same bird sits on the ear in every one of the four sketches, and it is the first thing one sees.")


# v14 (2026-12-19). Stas, 15:34Z, on the v13 sample: «А давай те же промпты но вообще без шуток ни классов ни рас! просто
# убери все шутки оставь только миниатюры в том стиле который есть. Остаются: У орка ромашки, Шляпа гнома, Рюзкак
# человека. и еше одна правка персонажи девушки не понятно что девушки в этой генерации, в прошлых было лучше но
# например не для хобгоблинки или голиафики. А еще можешь сделать персонажей чуть более ухоженными ленты в волосы, усы,
# борода дварфа. Через это мы можем сделать их стоиками но с душой».
# So: plain gear, no joke on any trade or people but those three (the wreath of v13, the cap and the pack of v9, the
# ones he has seen drawn); a woman reads as a woman at a glance; everyone is well kept. The kobold woman keeps her
# kerchief and glasses (his card of 14:26Z), the thread's reading.
if _v(VER) >= 14:
    STYLE = ("The mood is dark fantasy where hard times are ordinary, drawn with affection: small stubborn people in plain, "
             "clean, well-mended gear who get on with it. They are stoics with a soul: a calm steady face, the mouth shut, a "
             "level look, standing squarely; and each one is well kept and cared for, hair combed and clothes neat, with "
             "the pride of someone who looks after themself. Every figure is endearing at first glance. Nothing comic and "
             "nothing odd is added: no patches, no pouches, no trinkets, no scars, no clutter, nothing oversized. Never "
             "sad: no drooping eyes, no downturned mouth, no slumped shoulders. Not a doll and not a children's book: no "
             "button noses, no huge eyes, no grin. Dark pencil only, no colour at all, no brown, no text, no letters, no "
             "numbers on anything, no frame, no ground line, no buildings, no cast shadow on the ground, no paper "
             "texture. Pure white background.")
    _g = {
        "fighter": f"in a plain mail shirt, {_SWORD}, and a plain round wooden shield on the other arm",
        "cleric": ("in a plain mail shirt with a plain round tin disc on a cord around the neck, a plain mace held head up in "
                   "one fist, the fist closed round the lower end of its handle, and a plain round wooden shield on the other arm"),
        "wizard": "in a plain long coat, a plain wooden staff held upright in one fist and a thick closed book under the other arm",
        "barbarian": f"in a rough sleeveless hide tunic belted with rope, the arms bare, {AXE}",
        "barbarian-she": f"in a rough sleeveless hide dress to the knee belted with rope, the arms bare, {AXE}",
    }
    GEAR = {"small": _g, "tall": _g, "plain": _g, "tiny": _g}
    # how a woman of a people with hair and a person's face is told at a glance
    _SHE = (" She is plainly a woman at first glance, in all four: a woman's face with a soft jaw and long lashes, a "
            "narrower waist, and under whatever her trade wears a long full skirt to the ankles.")
    S = SPECIES
    S["kobold"]["he"] = " A plain neckerchief is tied neatly round his neck, in all four."
    S["gnome"].update({
        "is": ("a very small, wiry person, knee-high to a man, with a long sharp nose, big ears that stick out, short legs "
               "and big boots, in a tall pointed felt cap as long as the rest of them, bent over at the tip, with a hard "
               "knowing look. Plain outline; never a garden ornament, never a dwarf in armour plates, never a doll"),
        "he": " He has a bushy, well-combed moustache wider than his face and a bare shaved chin, no beard, in all four.",
        "she": (" She has two long thick braids that hang down in front from under the cap, each tied at the end with a "
                "ribbon bow; no beard, no moustache." + _SHE)})
    S["dwarf"].update({
        "is": ("a short, very broad person, nearly as wide as tall, almost a square with a head on it: no neck, a big bulb of "
               "a nose, small eyes under heavy brows, short thick arms and legs and heavy boots, with a plain round iron "
               "cap. Calm and unimpressed, chin up; never sorrowful. Plain smooth outline; never a garden gnome, no pointed "
               "hat, no plate armour"),
        "he": (" He has a magnificent long beard, brushed smooth and plaited into two thick neat braids that hang to his "
               "belt, each tied at the end with a small ribbon, and a broad combed moustache above it, in all four."),
        "she": (" She has no beard at all and a smooth chin; her hair hangs in two long thick braids over her shoulders to "
                "her belt, each tied at the end with a ribbon bow." + _SHE)})
    S["human"].update({
        "is": ("the most ordinary person there is, of ordinary height and build, standing straight under the load, with a "
               "square plain face, a big plain nose, a firm shut mouth and a level look, carrying on their back everything "
               "they own: a pack taller than their head with a cooking pot and a rolled blanket tied to it. Plain outline; "
               "nothing heroic about them at all"),
        "he": " He has a thick, neatly trimmed brush of a moustache and combed short hair, in all four.",
        "she": " Her long hair is in one thick braid over her shoulder, tied at the end with a ribbon." + _SHE})
    S["halfling"].update({
        "is": ("a small round person half a grown man's height, with a head of thick curly hair, a round nose, round "
               "cheeks and big bare feet with curly hair on top. Plain outline; never a child, never a gnome, no hat"),
        "he": " He has neat curly side-whiskers down to the jaw, in all four.",
        "she": " Her curly hair is held back by a ribbon tied in a bow on top of her head, and she wears an apron over her skirt." + _SHE})
    S["goblin"].update({
        "is": ("a small, skinny, bandy-legged person no taller than a child, with huge bat ears that stick out sideways, a "
               "long pointed nose, a young sharp face with quick narrowed eyes and a wide firmly shut mouth, chin up. Plain "
               "outline; never a lizard, no tail, no horns"),
        "he": " He wears a flat cloth cap set straight, in all four.",
        "she": (" Her hair is tied up in two pigtails, each with a ribbon bow, and a small ring hangs from each ear." + _SHE)})
    S["hobgoblin"].update({
        "is": ("a tall, lean, hard person, kin to goblins but a head taller than a man, with a flat nose, pointed ears swept "
               "back and a calm shut mouth, who stands straight like a soldier, shoulders back. Plain outline; never small, "
               "never hunched"),
        "he": " His hair is cropped short and he has a neat, narrow, trimmed moustache, in all four.",
        "she": (" Her long hair is in one smooth thick braid that hangs over her shoulder down to her waist, tied at the end "
                "with a ribbon bow, and a small ring hangs from each ear." + _SHE)})
    S["orc"].update({
        "is": ("a big heavy person with long thick arms, a low brow, a broad jaw and two lower tusks that stick up over the "
               "upper lip, grim and calm, who wears on the head a neatly woven wreath of big field daisies, the flowers large "
               "and clear all the way round. Plain outline; never green shading, never a pig's snout, never a snarl"),
        "he": " His head is shaved bald under the wreath, in all four.",
        "she": (" Under the wreath her long hair hangs in two thick braids over her shoulders, each tied with a ribbon, and "
                "her tusks are small." + _SHE)})
    S["dragonborn"].update({
        "is": ("a tall, proud person with a dragon's head on a person's body: a long scaled muzzle, a row of short horns "
               "swept back from the brow, no hair, no wings, a thick tail held off the ground, the chest out and the chin "
               "lifted. The scales are a few curved strokes on the muzzle and the tail, the rest a plain outline; never a "
               "small lizard, never a full dragon"),
        "he": "",
        "she": (" She is told as a woman by what she wears, in all four: a ribbon tied in a bow on one horn, a string of round "
                "beads round her neck, and under whatever her trade wears a long full skirt to the ankles.")})
    S["tiefling"].update({
        "is": ("a lean, wary person with two long horns that sweep back from the brow, narrow wary eyes under straight "
               "brows, and a long thin tail that ends in a spade tip and curls up behind them. Plain outline; never wings, "
               "never hooves, never a pitchfork, never a grin"),
        "he": " He has combed-back hair and a thin moustache with waxed points, in all four.",
        "she": (" Her long straight hair hangs to the waist, tied low with a ribbon, and a small ring hangs from each ear." + _SHE)})
    S["goliath"].update({
        "is": ("an enormous person, a giant's kin, a head and a half taller than any man, with huge shoulders, a heavy brow "
               "and a few plain dark lines marked on the skin of the arms, standing tall and calm. Plain outline; never "
               "fat, never a troll"),
        "he": " He is bald, with a broad jaw and a short neat beard along the jaw, in all four.",
        "she": (" She is not bald: her long hair is in one very thick braid that hangs over her shoulder down to her hip, tied "
                "at the end with a ribbon bow." + _SHE)})
    S["satyr"]["is"] = (
        "a goat-legged person about a man's height. Above the waist an ordinary person: a person's head with a human "
        "face, a human nose and mouth and a round human chin, never a goat's muzzle or snout, and human arms and hands. "
        "Below the waist a goat's hind legs that bend backward at the hock and end in cloven hooves, with a short goat "
        "tail that sticks up. On the head two ridged goat horns that curl back out of combed curly hair, and long goat "
        "ears that stick out sideways. The legs are a plain outline with five or six short strokes for shag. A calm, "
        "content face; no pipes, no flute; never a goat standing up, never a devil, never a child")
    S["satyr"]["he"] = " He has a little neatly trimmed pointed goat beard, in all four."
    S["satyr"]["she"] = (" She has no beard; her curly hair falls to her shoulders, a ribbon is tied in a plain bow on each "
                         "horn, clearly seen, and she has a woman's face with a soft jaw and long lashes and a narrower "
                         "waist, in all four.")
    S["elf"].update({
        "is": ("a very tall, very thin grown person, all neck, arms and legs, with a long narrow calm face, a long straight "
               "nose, calm half-lidded eyes and enormously long pointed ears that stick straight out sideways far past the "
               "shoulders, who stands bolt upright with the chin lifted and a small level shut mouth. Plain smooth outline; "
               "never a fairy with wings, never a child, never sorrowful"),
        "he": " His straight hair is combed back behind the ears and cut at the jaw, in all four.",
        "she": (" Her straight hair falls to her waist behind the ears, tied low with a ribbon." + _SHE)})


# v15: what the v14 sample (8 sheets) showed. The women read as women, the braided beard works; but with the jokes gone
# Klein slid to a thin realistic sketch on the tall peoples (the goliath an ordinary bald man, the hobgoblin a man with
# pointed ears), and "a soft jaw… a narrower waist" drew sad realistic faces on the women.
if _v(VER) >= 15:
    STYLE = STYLE.replace(
        "Every figure is endearing at first glance.",
        "Every figure is endearing at first glance and drawn with the same stumpy doodle proportions: a big head, a "
        "short thick body about three heads high, short legs, big boots and big simple hands; a tall people is only a "
        "little taller and narrower, a big people broader, never a realistic figure study.")
    _SHE15 = (" She is plainly a woman at first glance, in all four: a rounder face with a few long lashes, the mouth a "
              "short straight calm line that never turns down, and under whatever her trade wears a long full skirt to "
              "the ankles.")
    for _k in S:
        if S[_k].get("she"):
            S[_k]["she"] = S[_k]["she"].replace(_SHE, _SHE15)
    S["satyr"]["she"] = S["satyr"]["she"].replace("a woman's face with a soft jaw and long lashes and a narrower waist",
                                                  "a rounder face with a few long lashes")
    S["hobgoblin"]["is"] = (
        "a goblin's big kin, a head taller than a man and lean, with a flat nose, a heavy lower jaw with two small "
        "fangs that show over the upper lip, a dark heavy brow and big pointed ears that stick up and back like a "
        "bat's, who stands straight like a soldier, shoulders back, with a calm shut mouth. Plain outline; never an "
        "elf, never an ordinary man, never hunched")
    S["goliath"]["is"] = (
        "an enormous person, a giant's kin: twice as broad as a man, with huge round shoulders, arms as thick as other "
        "people's legs, a small head for such a body, a heavy brow, and bold dark stripes marked on the skin of the "
        "cheeks, the scalp and the upper arms, standing tall and calm. Plain outline; never fat, never a troll, never an "
        "ordinary man")
    S["goliath"]["she"] = (" She is not bald: her long hair is in one very thick braid that hangs over her shoulder down to "
                           "her hip, tied at the end with a ribbon bow, and the dark stripes are on her cheeks and upper "
                           "arms." + _SHE15)


# v16: Stas, 15:50Z, on the v14 and v15 sheets: «Да орк стал карликом на обоих кстати». The v15 line gave every people
# one stumpy build ("a big head, a short thick body about three heads high"), and the orc had been squat since v11.
# So the build is said per people, and the shared line only keeps the figure a doodle.
if _v(VER) >= 16:
    STYLE = STYLE.replace(
        "and drawn with the same stumpy doodle proportions: a big head, a "
        "short thick body about three heads high, short legs, big boots and big simple hands; a tall people is only a "
        "little taller and narrower, a big people broader, never a realistic figure study.",
        "and drawn as a simple chunky doodle with big boots and big simple hands, never a realistic figure study; "
        "how tall and how broad this people is, is said above and must be kept.")
    assert "must be kept" in STYLE
    _BUILD = {
        # "about five heads tall" drew three and a half and "seven… legs half of the figure's height" another, thin hand: six
        "orc": ("Build: an orc is big, a tall heavy brute, taller and far broader than a man: about six heads tall, a "
                "small head set low between massive shoulders, a barrel chest, long thick arms whose fists hang down to "
                "the knees, and long strong straight legs; never squat, never short, never chubby, never a dwarf"),
        "goliath": ("Build: a goliath is the biggest of all peoples: about six heads tall, towering, with a small head "
                    "on a huge long body, shoulders twice a man's width and long heavy legs; never squat, never short"),
        "hobgoblin": "Build: about five heads tall, long-legged and lean, with square shoulders; never squat",
        "elf": "Build: about six heads tall and very narrow, with long thin legs and a long neck; never squat, never short",
        "dragonborn": "Build: about five heads tall, broad-chested and long-legged; never squat",
        "human": "Build: about four heads tall, of middling width",
        "tiefling": "Build: about four and a half heads tall, lean",
        "satyr": "Build: about four and a half heads tall, lean above, the goat legs long",
        "dwarf": "Build: about two and a half heads tall and nearly as wide",
        "halfling": "Build: about two and a half heads tall, round",
        "gnome": "Build: about two heads tall under the cap, tiny",
        "goblin": "Build: about three heads tall, skinny",
        "kobold": "Build: about three heads tall, thin",
    }
    for _k, _b in _BUILD.items():
        S[_k]["is"] = S[_k]["is"] + ". " + _b
    # "her tusks are small" drew two drops under the eyes that read as tears
    # and the woman's line ("a rounder face with a few long lashes") with tusks drew closed weeping eyes: she gets her own
    S["orc"]["she"] = (" Under the wreath her long hair hangs in two thick braids over her shoulders, each tied with a ribbon. "
                       "She has the same heavy-browed face as an orc man, with open stern eyes under level brows, and the "
                       "same two tusks, which grow up out of the corners of her shut mouth and never sit on the cheeks; "
                       "nothing is drawn under her eyes. She has the same tall big build as an orc man, and she is told as "
                       "a woman by the braids and by a long full skirt to the ankles under whatever her trade wears, in all four.")


# v17: Stas, 16:02Z: «Добавь к промптам: `Every absurd detail is a perfectly sensible solution to a real everyday
# problem. The character is entirely unaware of being funny. Draw them with dignity. Never exaggerate their facial
# expression to sell the joke.`» His four sentences go into STYLE word for word. The thread's own line beside them
# changes from "Nothing comic and nothing odd is added" to "Nothing is added that is not named above", so that the
# two do not argue: the wreath, the cap and the pack are named, nothing else is invented.
if _v(VER) >= 17:
    _OLD = "Nothing comic and nothing odd is added: no patches"
    assert _OLD in STYLE
    STYLE = STYLE.replace(_OLD, "Every absurd detail is a perfectly sensible solution to a real everyday problem. The "
                                "character is entirely unaware of being funny. Draw them with dignity. Never exaggerate "
                                "their facial expression to sell the joke. Nothing is added that is not named above: no patches")


# v18: Stas, 16:04Z: «Nothing is added that is not named above - убери, я не против если модель добавит что-то от себя.
# Можешь даже попросить это». The whole ban goes (with its list: patches, pouches, trinkets, scars, clutter,
# oversized), and the model is asked for a detail of its own. One a hero, the same on the four figures, drawn clear:
# his word of 15:06Z against visual noise still holds, so it is one thing and not a scatter of small ones.
if _v(VER) >= 18:
    _OLD = ("Nothing is added that is not named above: no patches, no pouches, no trinkets, no scars, no clutter, "
            "nothing oversized. ")
    assert _OLD in STYLE
    STYLE = STYLE.replace(_OLD, "You are welcome to add something of your own: give this hero one small telling detail "
                                "that is not named above, something they would wear, carry or keep about them that says "
                                "who they are, the same on all four figures and drawn clearly; one such thing, not a "
                                "scatter of small ones. ")


# v19: the v18 invitation ("You are welcome to add something of your own…") changed almost nothing on 6 sheets: Klein
# draws what it is told. So it is told: an order, with the kinds of thing it may be.
if _v(VER) >= 19:
    _a = STYLE.index("You are welcome to add something of your own"); _b = STYLE.index("Never sad:")
    STYLE = (STYLE[:_a] + "Then invent one thing yourself, which these words do not name, and give it to this hero: "
             "something they wear, carry or keep with them that tells who they are (a pet, a keepsake, a tool of some "
             "other trade, an odd hat, something they are fond of). Draw it big and clear, the same on all four figures; "
             "one thing, not a scatter of small ones. " + STYLE[_b:])


# v21: Stas, 16:26Z, sent his own rewrite of the prompts (hero-doodles-prompts-v20-stas.md): every hero is a person
# with a one-line story, told by a habitual posture and not by props. Drawn word for word (run20.py, v20/), Klein lost
# the hand (thin realistic sad figures), the same hero across the four sketches, the peoples' marks and the grips. v21
# is the merge: his PERSON (the posture) inside the v19 frame, which holds the hand, the build, the grip and the
# woman's line. PERSON21 has the four heroes he named for a sample (4, 17, 13, 11); the others draw as v19 until their
# postures are carried over. The v19 order to invent a thing goes: it drew nothing on 10 sheets, and his v20 says
# "Keep only the specified belongings".
if _v(VER) >= 21:
    PERSON21 = {
        ("halfling", "she"): (" Her curls are piled into a high bun, she has a broad nose, and she wears an apron over her "
                              "skirt. Her habit, in all four: feet planted far apart, elbows out, chin tucked, looking up "
                              "from under level brows at someone who has just been given a last chance."),
        ("tiefling", "he"): (" He has combed-back hair and a narrow, precisely trimmed moustache. His habit, in all four: "
                             "heels nearly touching, chin lifted, back impeccably straight, the tail in one elegant high "
                             "curve behind him, like a gentleman who waits to be announced, in very plain clothes."),
        ("goliath", "he"): (" He is bald and young, with a soft broad face and no beard. His habit, in all four: he draws "
                            "his huge elbows in and bends his knees a little, making room for someone much smaller, and "
                            "his whole head bows attentively towards them."),
        ("orc", "he"): (" His head is shaved bald under the wreath. His habit, in all four: the massive shoulders relaxed, "
                        "the head inclined gently to one side, and he holds even heavy gear with the care of a gardener "
                        "handling tender stems."),
    }
    for (_p, _w), _t in PERSON21.items():
        _tail = _SHE15 if _w == "she" else ""
        SPECIES[_p][_w] = _t + _tail
    # stale words from the joke rounds (the pot helmet left in v14) and marks the v20 test dropped on three of four
    SPECIES["halfling"].update({"same": "the same face, curls and build", "whole": "head to bare feet"})
    SPECIES["orc"]["same"] = "the same face, tusks, daisy wreath and build"
    SPECIES["goliath"]["same"] = "the same face, stripes and build"
    SPECIES["goliath"]["is"] = SPECIES["goliath"]["is"].replace(", standing tall and calm", "")
    SPECIES["tiefling"]["is"] = SPECIES["tiefling"]["is"].replace(" and curls up behind them", "")
    _a = STYLE.index("Then invent one thing yourself"); _b = STYLE.index("Never sad:")
    STYLE = STYLE[:_a] + STYLE[_b:]
    assert "standing squarely;" in STYLE
    STYLE = STYLE.replace("standing squarely;", "each holding themself in their own habit, where one is said above; let "
                          "that same habit shape all four silhouettes;")


# v22: Stas, 16:45Z, on the v21 sample: «да, давай проверим на тифлинге и орке сейчас». The merge carried to the two
# women of his file (18, 12) and mended where v21 failed: the tiefling scowled ("wary" in the people's words), so the
# face is told calm; the orc stood 3.5-4 heads, so the habit says "at his full height". Thread's own deviations from his
# cards: the tiefling woman leans forward with her head up (his "bends forward at the hips" would stoop her, as the
# goliath's bow did), and the orc woman keeps the v16 braids and skirt in place of his "close-cropped grey hair", which
# drew a man (v20, number 12). Her corks are his card's.
if _v(VER) >= 22:
    _is = SPECIES["tiefling"]["is"]
    assert "a lean, wary person" in _is and "narrow wary eyes under straight brows" in _is
    SPECIES["tiefling"]["is"] = (_is.replace("a lean, wary person", "a lean person")
                                 .replace("narrow wary eyes under straight brows", "calm narrow eyes under level brows")
                                 .replace("never a grin", "never a grin, never a scowl"))
    SPECIES["tiefling"]["he"] += " His face is calm and courteous."
    SPECIES["tiefling"]["she"] = (
        " She is a sturdy grown woman with a short bob of hair and laugh lines at the eyes, and a large blunt wine cork "
        "caps the tip of each horn. Her habit, in all four: she leans a little forward in welcome with her head up and "
        "her feet apart, eyes warm and attentive, the tail curling up behind her." + _SHE15)
    SPECIES["orc"]["he"] = SPECIES["orc"]["he"].replace("His habit, in all four: the massive shoulders relaxed",
                                                        "His habit, in all four: he stands at his full height, the massive shoulders relaxed")
    assert "at his full height" in SPECIES["orc"]["he"]
    SPECIES["orc"]["she"] += (" She has a wide flat nose. Her habit, in all four: she stands at her full height with one hip "
                              "braced out and the opposite shoulder dropped, looking expectantly to the side, and everything "
                              "she carries seems weightless.")


# v23: Stas, 16:54Z, on the v16-v22 comparison: «Берем 22 промпт и генерируем оставшиеся листы потом режем их на
# матрицу "герой" x "классы"». The v22 frame with the other 22 cards of his file (hero-doodles-prompts-v20-stas.md, §3)
# carried in: who the person is and the habit that holds them, his words where Klein can draw them. The thread's own
# hand in it, told to him: a posture that bends the figure down is told through the silhouette with the head up (the
# goliath's bow drew a sad stooped man); where his card crops a woman's hair, she keeps the v15 braid and always the
# skirt (cropped hair drew men in v20); the elf's bird has the v13 words (big, on the ear, in all four); the pack is the
# human woman's only, the pot the halfling man's, as his cards have them. Ages are mostly left out: they pull Klein to a
# realistic study; the two halflings keep "of middle years" (without it she drew as a girl in v21).
if _v(VER) >= 23:
    S = SPECIES
    def _habit(who, text): return (" Her" if who == "she" else " His") + " habit, in all four: " + text
    S["human"].update({
        "is": ("the most ordinary person there is, of ordinary height and build, with a square plain face, a big plain "
               "nose, a firm shut mouth and a level look, in ordinary road clothes under the gear. Plain outline; nothing "
               "heroic about them at all. " + _BUILD["human"]),
        "same": "the same face, hair and build",
        "he": (" He has a square jaw, a thick, neatly trimmed brush of a moustache and wind-combed hair." + _habit("he",
               "his feet braced wide apart as on a moving deck, and his head turned to look back over one shoulder, "
               "checking who is still coming.")),
        "she": (" She is a young woman with one long thick braid over her shoulder, tied at the end with a ribbon, and on "
                "her back, in all four, a pack taller than her head with a cooking pot and a rolled blanket strapped on "
                "top." + _habit("she", "she leans a little forward under the load and lifts her face up in quiet wonder "
                "at something high above her.") + _SHE15)})
    S["halfling"]["is"] = S["halfling"]["is"].replace(", no hat", "")
    S["halfling"]["he"] = (" He is a man of middle years with neat curly side-whiskers down to the jaw, and an upturned "
                           "cooking pot sits low on his curls like a helmet, its one long handle sticking out sideways, in "
                           "all four." + _habit("he", "he peers out from under the rim of the pot with his knees a little "
                           "bent and his body half turned, as if already halfway round a corner."))
    S["halfling"]["she"] = S["halfling"]["she"].replace("Her curls are piled into a high bun, she has a broad nose",
                                                        "She is a stout woman of middle years, never a girl, with a broad "
                                                        "nose and her curls piled into a high bun")
    assert "never a girl" in S["halfling"]["she"]
    S["dwarf"]["he"] += _habit("he", "he rocks back on his heels with his chest full of air, chin high and mouth just "
                               "parting, like an old song leader about to give the first note.")
    S["dwarf"]["she"] = S["dwarf"]["she"].replace(_SHE15, _habit("she", "she draws her head back and looks sideways along "
                                                  "one shoulder with one eye narrowed, like a master checking whether an "
                                                  "edge is level.") + _SHE15)
    S["gnome"]["he"] += _habit("he", "up on his toes, the long nose thrust forward and one eyebrow cocked high, like an "
                               "auctioneer who has just spotted a bid.")
    S["gnome"]["she"] = S["gnome"]["she"].replace(_SHE15, _habit("she", "she stands with one boot directly in front of the "
                                                  "other, heel to toe, as on a tightrope, balanced with easy poise, her "
                                                  "shoulders tilted a little against the lean of her cap.") + _SHE15)
    S["elf"]["he"] = (" His straight hair is slicked back behind the ears. A plump round bird, as big as the elf's whole "
                      "head, sits on one long ear, halfway along it, as on a branch. The same bird sits on the ear in every "
                      "one of the four sketches." + _habit("he", "he stands perfectly still with his eyes calmly closed and "
                      "his head held level, so that the bird has a steady perch."))
    S["elf"]["is"] = S["elf"]["is"].replace("calm half-lidded eyes", "calm eyes")
    S["elf"]["she"] = (" She has an angular jaw and her hair is knotted low at the nape, tied with a ribbon." + _habit("she",
                       "her body faces one way while her head is turned sharply the other way, one long ear leading, her "
                       "lips just parted, about to speak.") + _SHE15)
    S["goliath"]["he"] = (" He is bald and young, with a soft broad face and no beard." + _habit("he", "he stands at his "
                          "full height but holds his huge elbows tight in against his sides and his shoulders turned a "
                          "little sideways, taking up as little room as he can, and looks down kindly, with a level mouth, "
                          "at someone much smaller."))
    S["goliath"]["she"] = (" She is not bald: she has a blunt square jaw and her hair in a tight topknot tied with a ribbon, "
                           "and the dark stripes are on her cheeks and upper arms." + _habit("she", "one foot is dug in far "
                           "ahead of the other and her long body leans back in one strong straight diagonal, like someone "
                           "about to haul a boat up a beach, watching for the signal.") + _SHE15)
    S["dragonborn"]["he"] = (" He has a deep lower jaw and broad blunt horns." + _habit("he", "the chest swelled, the muzzle "
                             "lifted and the tail swept back as a counterweight, like a town crier who waits with endless "
                             "patience for the last corner to fall silent."))
    S["dragonborn"]["she"] = (" She has a fine tapered snout and slender swept horns." + S["dragonborn"]["she"] + _habit("she",
                              "she dips her long head a little with one shoulder leading, as if passing under a low door, "
                              "her eyes looking up to check that the horns clear it."))
    S["satyr"]["he"] = (" He has a neatly trimmed pointed white goat beard, in all four." + _habit("he", "his weight rests on "
                        "one hoof and the other hoof is pointed delicately outward just above the ground, like a dancing "
                        "master, the upper body held ceremoniously upright."))
    S["satyr"]["she"] += _habit("she", "she leans forward a little with both hooves planted apart, her neck stretched out to "
                                "one side and her eyes narrowed, like a judge watching a finish line.")
    S["goblin"]["he"] = (" He is meticulously groomed, his hair combed flat with a neat side parting." + _habit("he", "he "
                         "leans forward on the balls of his feet with his head tilted in polite professional interest, one "
                         "corner of his wide mouth lifted ever so slightly."))
    S["goblin"]["she"] = (" Her hair is twisted up into a tall narrow bun, and a small ring hangs from each ear." + _habit("she",
                          "her feet stay planted while her whole upper body leans far out to one side, peering round "
                          "someone who stands in front of her, and one enormous ear dips with her head.") + _SHE15)
    S["hobgoblin"]["he"] = (" He has razor-straight trimmed whiskers and his hair parted severely down the centre." + _habit(
                            "he", "he stands at immaculate attention, heels together, elbows tucked in exactly, chin pulled "
                            "back, every seam of his clothes dead straight."))
    S["hobgoblin"]["she"] = S["hobgoblin"]["she"].replace(_SHE15, " She has a long sharp jaw." + _habit("she", "she rises a "
                                                          "little on her toes with the elbow of her weapon arm lifted high, "
                                                          "like a conductor a moment before the downbeat, her eyes fixed "
                                                          "straight ahead.") + _SHE15)
    S["kobold"]["he"] = (" He is wiry, with a long flat muzzle." + _habit("he", "he keeps his snout tucked down a little and "
                         "squints up into the light through two narrow slits, and his tail curls close round his feet."))
    S["kobold"]["she"] += _habit("she", "she tilts her muzzle high, one hip relaxed, the tail held in a loose confident curl.")
    for _k in ("dwarf", "gnome", "hobgoblin"):
        assert "habit, in all four" in S[_k]["she"], _k


# v24: Stas, 19:01Z, on the matrix: «у эльфийки косынка или она лысая? Давай галадриэль стаил? И вообще можно добавить
# чуть-чуть эпоса для эльфов». Her hair "knotted low at the nape" drew a bare skull. Both elves get long hair and a thin
# circlet, and the people a line of old dignity; no name of anyone's character goes into the prompt, only the look.
if _v(VER) >= 24:
    _is = SPECIES["elf"]["is"]
    assert "who stands bolt upright with the chin lifted" in _is
    SPECIES["elf"]["is"] = _is.replace("who stands bolt upright with the chin lifted",
                                       "who stands bolt upright with the chin lifted, grave and stately, with the old "
                                       "dignity of a people out of ancient songs,")
    SPECIES["elf"]["same"] = "the same face, ears, long hair and build"
    SPECIES["elf"]["he"] = (" His long straight pale hair is combed back behind the ears and falls past his shoulders, and "
                            "a thin plain circlet lies across his brow. A plump round bird, as big as the elf's whole head, "
                            "sits on one long ear, halfway along it, as on a branch. The same bird sits on the ear in every "
                            "one of the four sketches. His habit, in all four: he stands perfectly still with his eyes "
                            "calmly closed and his head held level, so that the bird has a steady perch.")
    SPECIES["elf"]["she"] = (" Her hair is very long and loose: it falls in soft waves from a centre parting, down both sides "
                             "of her face and over her shoulders to her waist, plainly seen in every sketch, and a thin "
                             "plain circlet lies across her brow. She has a long calm noble face. Her habit, in all four: she "
                             "stands tall and still with her body turned a little one way and her head the other, one long "
                             "ear leading, as one who listens to two people at once. She is plainly a woman at first "
                             "glance, in all four: the long hair, a few long lashes, a calm level mouth, and under whatever "
                             "her trade wears a long full skirt to the ankles.")


# v25: Stas, 19:07Z, on the matrix: the goblins failed (his face is not a goblin's, her posture is odd); the satyr
# woman leans too far forward, give her a bearing and mark her better; no corks on the tiefling woman; the barbarians'
# rags must go, «вариант где они голые по пояс были лучше»; the dragonborn man is fine, the woman's face is a little
# like a cow's; the kobold man squints, give him classic wayfarer sunglasses (the shape is described, no maker's name
# goes into the prompt and no mark onto the frame).
if _v(VER) >= 25:
    S = SPECIES
    for _fit in GEAR:   # v10's bare chest and kilt back, the hem straight; she in a fur top and a knee skirt
        GEAR[_fit]["barbarian"] = ("bare to the waist, the chest, belly and arms bare, in a neat hide kilt to the knee on a "
                                   f"broad leather belt, the hem cut straight, nothing ragged or torn, {AXE}")
        GEAR[_fit]["barbarian-she"] = ("in a short sleeveless fur top and a neat hide skirt to the knee on a broad leather "
                                       "belt, the shoulders, arms and waist bare, the hems cut straight, nothing ragged or "
                                       f"torn, {AXE}")
    S["goblin"]["is"] = ("a small, skinny, bandy-legged person no taller than a child, with a head too big for the body, a "
                         "low sloping forehead, a very long sharp nose that hooks down past the mouth, a very wide thin "
                         "mouth that runs from ear to ear with one small pointed tooth showing at each corner, a pointed "
                         "chin, small sharp eyes, and two huge bat ears that stick out sideways, each as long as the head "
                         "is wide. Plain outline; never a human boy, never an elf, never a lizard, no tail, no horns. "
                         + _BUILD["goblin"])
    S["goblin"]["he"] = (" He is meticulously groomed: his knobbly head is nearly bald, with a few long strands of hair "
                         "combed flat across it from a neat side parting. His habit, in all four: he leans a little forward "
                         "on the balls of his feet with his head tilted in polite professional interest, one corner of his "
                         "wide mouth lifted ever so slightly.")
    S["goblin"]["she"] = (" Her hair is twisted up into a tall narrow bun on top of her head, and a small ring hangs from "
                          "each ear. Her habit, in all four: she stands perfectly straight, chin up, and only her eyes and "
                          "one enormous ear turn to the side, one eyebrow raised, sure that somebody is hiding behind you. "
                          "She is plainly a woman at first glance, in all four: the bun, the earrings, a few long lashes, "
                          "and under whatever her trade wears a long full skirt to the ankles.")
    S["satyr"]["she"] = (" She has no beard; her thick curly hair falls to her shoulders, a ribbon is tied in a plain bow on "
                         "each horn, clearly seen, and she has a rounder face with a few long lashes. Under whatever her "
                         "trade wears she has a full skirt to the knee, and the shaggy goat legs and the hooves are plainly "
                         "seen below it, in all four. Her habit, in all four: she stands straight and springy on her "
                         "hooves, shoulders back and chin up, her head turned a little to one side and her eyes narrowed, "
                         "like a judge at a finish line.")
    S["tiefling"]["she"] = S["tiefling"]["she"].replace(", and a large blunt wine cork caps the tip of each horn", "")
    assert "cork" not in S["tiefling"]["she"]
    S["dragonborn"]["she"] = (" She has the same dragon's head as a dragonborn man, a little finer: a long narrow scaled "
                              "snout like a crocodile's that tapers to a point, a long straight jaw line, small nostrils at "
                              "the very tip, and two slender horns swept straight back close to the head; never a cow's or a "
                              "horse's muzzle, the horns never stick out sideways. She is told as a woman by what she "
                              "wears, in all four: a ribbon tied in a bow on one horn, a string of round beads round her "
                              "neck, and under whatever her trade wears a long full skirt to the ankles. Her habit, in all "
                              "four: she dips her long head a little with one shoulder leading, as if passing under a low "
                              "door, her eyes looking up to check that the horns clear it.")
    S["kobold"]["he"] = (" He is wiry, with a long flat muzzle. He wears classic dark sunglasses with a thick black frame, "
                         "each lens a trapezoid a little wider at the top, with a small square corner at each temple, the "
                         "lenses filled in solid dark, in all four. His habit, in all four: he stands easy with his snout "
                         "lifted to the sun that he could not bear before, and his tail curls close round his feet.")
    # the dress of the women's line no longer fits the barbarian: say which three trades wear the long skirt
    for _k in S:
        if "she" in S[_k]:
            S[_k]["she"] = S[_k]["she"].replace("under whatever her trade wears a long full skirt to the ankles",
                                                "a long full skirt to the ankles under her mail or her coat (as a barbarian "
                                                "the knee skirt said below)")
    S["orc"]["she"] = S["orc"]["she"].replace("a long full skirt to the ankles under whatever her trade wears",
                                              "a long full skirt to the ankles under her mail or her coat (as a barbarian "
                                              "the knee skirt said below)")
    S["satyr"]["she"] = S["satyr"]["she"].replace("Under whatever her trade wears she has a full skirt to the knee",
                                                  "Under her mail or her coat she has a full skirt to the knee")


if _v(VER) >= 26:   # Stas 19:41Z on the matrix, kobold he: «Щиты дырки!» (take 1 drew the shield as a hoop round the arm)
    for _fit in GEAR:
        for _t in ("fighter", "cleric"):
            assert "shield on the other arm" in GEAR[_fit][_t], (_fit, _t)
            if "never a hoop" in GEAR[_fit][_t]: continue   # several fits share one gear dict
            GEAR[_fit][_t] = GEAR[_fit][_t].replace("shield on the other arm", "shield on the other arm, a solid full disc "
                                                    "of planks seen from its front, shaded all over, that hides the arm and "
                                                    "the body behind it; never a hoop, never an empty ring")
FACE = {}
if _v(VER) >= 27:   # Stas 19:43Z, goblin he only («она отлично выглядит»): «Лицо гоблина вообще превратилось в клюв найди референс
    # аватарки гоблина из Мельницы и просто перерисуй в стиль персонажа» -> the Mill goblin's drawn avatar as a face reference
    # (NOFACE=1 leaves the picture out and keeps the words), and the face in words, for him alone
    FACE["goblin-he"] = "/mnt/project-files/assets/generations/portraits-drawn-v1/avatar_goblin.png"
    SPECIES["goblin"]["is_he"] = (
        "a small, skinny, bandy-legged person no taller than a child, with a head too big for the body and a broad, "
        "wrinkled face: a heavy low brow, big round bulging eyes with small pupils, one eye a little bigger than the "
        "other, a fat fleshy nose that droops like a small potato over the lip (never a beak, never a long pointed "
        "nose, never a bird's face), deep creases from the nose to the mouth, a very wide mouth with a few small crooked "
        "teeth showing along it, a small round chin, and two huge ears that stick out sideways, each as long as the head "
        "is wide, their edges nicked and ragged. Plain outline; never a human boy, never an elf, never a lizard, no tail, "
        "no horns. " + _BUILD["goblin"])
    SPECIES["goblin"]["he"] = (" He is meticulously groomed: his knobbly head is nearly bald, with a few long strands of "
                               "hair combed flat across it from a neat side parting. His habit, in all four: he leans a "
                               "little forward on the balls of his feet with his head tilted in polite professional "
                               "interest, his wide mouth held in a small courteous smile, never a mad grin.")
if _v(VER) >= 28:   # Stas 19:52Z: «Только словами без портрета уже лучше но давай ближе к гоблинке и нашей общей стилистики»
    # -> no portrait; his face told as the goblin woman's came out on her v25 sheet (take 3), a man's head on it
    FACE.pop("goblin-he", None)
    SPECIES["goblin"]["is_he"] = (
        "a small, skinny, bandy-legged person no taller than a child, with a head too big for the body and a wide flat "
        "face: a broad low forehead, heavy straight brows low over small slanted eyes, a small blunt nose, a very wide "
        "thin straight mouth with one small pointed tooth sticking up from the lower lip at each corner, a short broad "
        "chin, and two huge pointed ears that stick straight out sideways like wings, each as long as the head is wide. "
        "Drawn with a few plain lines, no wrinkles; never a human, never an old man, never an elf, never a bird, no beak, "
        "no long nose, no tail, no horns. " + _BUILD["goblin"])
    SPECIES["goblin"]["he"] = (" He is meticulously groomed: the top of his broad head is bald, with a few long strands of "
                               "hair combed flat across it from a neat side parting. His habit, in all four: he stands "
                               "straight with his head tilted a little in polite professional interest, his wide mouth "
                               "shut and level, one eyebrow lifted.")
if _v(VER) >= 29:   # Stas 19:53Z: «вариант Б можно брать за основу если ты сможешь его привести к лицу гоблинки»
    # (Б = v27 take 2) -> the face reference is the goblin woman's own head, cut from her picked sheet (v25 take 3, the cleric)
    FACE["goblin-he"] = (
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "v25", "goblin-she-sheet-refs-v25-klein-t3-raw.png"),
        (1215, 105, 1675, 565),
        "The first image is a blank sheet to draw on. The second and third images are only examples of the hand: copy "
        "their looseness, their simplicity and how little they draw, with a darker and heavier line, and copy nothing "
        "they show (no bed, no stones, no man). The last image is the head of a goblin woman of this same people, drawn "
        "in this very hand: the goblin man drawn here is her brother, so give every one of the four figures the same "
        "kind of head, drawn the same simple way: the same wide flat face, the same small nose, the same wide straight "
        "mouth with a little tooth sticking up at each corner, the same slanted eyes under heavy brows, and the same "
        "huge pointed ears straight out to the sides. He is a man: no bun, no earrings, no lashes. ")
if _v(VER) >= 30:   # Stas 19:54Z: «для гоблина у него одежда не подходящая, они скорее будут использовать части животных
    # и чуть ближе по вайбам к вуду чем старой англии» -> his own dress: hides, bones, teeth, feathers; the trades' signs stay
    _gg = GEAR[SPECIES["goblin"]["fit"]]
    _hide = ("a neat sleeveless jerkin of stitched hide and fur patches with a row of long rib bones sewn across the chest "
             "as armour")
    _gs = "a round shield of dark hide stretched tight over wood, with three long feathers hanging from its lower rim,"
    SPECIES["goblin"]["gear_he"] = {
        "fighter": _gg["fighter"].replace("a plain mail shirt", _hide).replace("a plain round wooden shield", _gs + " held"),
        "cleric": _gg["cleric"].replace("a plain mail shirt", _hide).replace("a plain round wooden shield", _gs + " held")
                               .replace("a plain mace", "a mace with a bunch of feathers tied under its head"),
        "wizard": ("in a long coat of stitched hides with a fur collar and a fringe of small bones and feathers along the "
                   "hem, a wooden staff topped with a small animal skull held upright in one fist and a thick closed book "
                   "bound in fur under the other arm"),
        "barbarian": _gg["barbarian"].replace("in a neat hide kilt to the knee on a broad leather belt, the hem cut "
                                              "straight, nothing ragged or torn",
                                              "in a neat kilt of furs with three animal tails hanging from a broad leather "
                                              "belt"),
    }
    for _k, _v_ in SPECIES["goblin"]["gear_he"].items(): assert _v_ != _gg[_k], _k
    SPECIES["goblin"]["he"] += (" Goblins dress in what the hunt leaves, like bone-and-feather charm makers of the swamp: in "
                                "all four he wears a necklace of big animal teeth on a cord, and a small bird skull hangs "
                                "from his belt. No cloth of a town tailor, no buttons, no collar.")
if _v(VER) >= 31:   # Stas 20:02Z: «Гоблин, он хорош! Поработай со взглядом: глаза сейчас смотрят в разные стороны, он не
    # сфокусирован. Причёска должна быть в гоблинской классике: небольшой ирокез или асимметрия, бритые виски, не слик»
    _he = SPECIES["goblin"]["he"]; _cut = _he.index(" Goblins dress in what the hunt leaves")
    SPECIES["goblin"]["he"] = (
        " His hair is a goblin's: the sides of the head and the temples are shaved bare, and one short stiff strip of "
        "hair, a small mohawk, stands up along the middle of the skull from the brow to the nape, cut a little uneven; "
        "never combed flat, never slicked. His look is sharp and fixed: both eyes point the same way, straight at the "
        "viewer, each with one small dark pupil in the same place; never cross-eyed, never wall-eyed, never looking two "
        "ways. His habit, in all four: he stands straight with his head tilted a little in polite professional "
        "interest, his wide mouth shut and level, one eyebrow lifted." + _he[_cut:])
    _g31 = SPECIES["goblin"]["gear_he"]; _m = "a mace with a bunch of feathers tied under its head"
    assert _m in _g31["cleric"]     # v30 lost the mace head on two takes of three
    _g31["cleric"] = _g31["cleric"].replace(_m, "a plain mace with a big round iron head, and a bunch of feathers tied to "
                                                "its handle just under the head,")
    _f = FACE["goblin-he"]
    FACE["goblin-he"] = (_f[0], _f[1], _f[2].replace("He is a man: no bun, no earrings, no lashes. ",
                                                     "He is a man: no bun, no earrings, no lashes; his hair is his own, "
                                                     "said below. "))
    assert FACE["goblin-he"][2] != _f[2]
if _v(VER) >= 32:   # Stas 20:02Z, pinned on the kobold man's barbarian: «Поломанная рука тут» (v26 take 1: the fist on the
    # haft down by the hip, the arm twisted) -> his own barbarian line: the grip at chest height, the elbow bent
    _kb = GEAR[SPECIES["kobold"]["fit"]]["barbarian"]; _low = "the fist closed round the lower end of the haft"
    assert _low in _kb
    SPECIES["kobold"]["gear_he"] = {"barbarian": _kb.replace(_low, "the fist closed round the middle of the haft at the "
                                                             "height of his chest, the elbow bent, the arm drawn simply "
                                                             "and whole from shoulder to fist")}
def sheet(job):
    what, _, extra = job.partition("+")
    species, _, who = what.partition("-")
    s = SPECIES[species]
    g = dict(GEAR[s["fit"]]); g.update(s.get("gear_" + who, {}))   # a people's own dress, where it has one (v30)
    name = species if who == "he" else species + " woman"
    mark = s.get(who, "") + (GLASSES.format(shades=SHADES[who]) if extra == "glasses" else "")
    is_ = s.get("is_" + who, s["is"])
    face = what in FACE and not os.environ.get("NOFACE")
    if "sunglasses" in mark:
        is_ = is_.replace(", and eyes squinted to two short lines against the light", "")
        is_ = is_.replace(", eyes shut to two small arcs", "")
    barbarian = g["barbarian" if who == "he" else "barbarian-she"]
    article = "An" if species[0] in "aeiou" else "A"
    lead = ("The first image is a blank sheet to draw on. The other images are only examples of the hand: copy their "
            "looseness, their simplicity and how little they draw, with a darker and heavier line, and copy nothing they "
            "show (no bed, no stones, no man). ")
    if face and isinstance(FACE[what], tuple):
        lead = FACE[what][2]
    elif face:
        lead = ("The first image is a blank sheet to draw on. The second and third images are only examples of the hand: "
                "copy their looseness, their simplicity and how little they draw, with a darker and heavier line, and copy "
                "nothing they show (no bed, no stones, no man). The last image is a painted portrait that shows this "
                f"{species}'s face: give every one of the four figures that same head and face (its eyes, nose, mouth, "
                "wrinkles and ears), redrawn small in the pencil hand of the examples as a few plain lines. Copy only the "
                "face: not what is on its head, not its clothes, not its grin, not the paint, the tones or the dark "
                "background. ")
    return (lead +
            f"Draw four separate small sketches on one white sheet, each {HAND}. They stand in a two-by-two grid with "
            f"wide empty white gaps between them, and all four show the same {name}, {s['same']} each "
            f"time, dressed for four different trades. {article} {species} is {is_}.{mark} Top left: {g['fighter']}. Top right: "
            f"{g['cleric']}. Bottom left: {g['wizard']}. Bottom right: {barbarian}. Each figure is whole, {s['whole']}, "
            f"seen from the front and a little to the side, and small, with white all round it; no figure touches "
            f"or overlaps another; no dividing lines, no labels, no captions. {STYLE}")

def uri(im):
    b = io.BytesIO(); im.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def run(job):
    prompt = sheet(job)
    stem = f"{job.replace('+', '-')}-sheet-refs-{VER}" + ("" if MODEL == "flux3" else "-" + MODEL) + ("-t" + TAKE if TAKE else "")
    open(os.path.join(OUT, stem + "-prompt.txt"), "w").write(prompt + "\n")
    if os.environ.get("DRY"):
        return job, "dry"
    images = [uri(Image.new("RGB", (1024, 1024), "white"))]
    images += [uri(Image.open(MAP + f).convert("RGB").resize((1024, 1024))) for f in REFS]
    if job.partition("+")[0] in FACE and not os.environ.get("NOFACE"):   # the face reference, grey, the face only
        fc = FACE[job.partition("+")[0]]
        f = Image.open(fc[0] if isinstance(fc, tuple) else fc).convert("L").convert("RGB"); w, h = f.size
        box = fc[1] if isinstance(fc, tuple) else (int(w * .06), int(h * .1), int(w * .98), int(h * .86))
        images.append(uri(f.crop(box).resize((1024, 1024))))
    if os.environ.get("PICK"):   # v7 passed sheet 6 as a reference: all four dwarf sheets came out as kobolds
        images.append(uri(Image.open(PICK).convert("RGB").resize((1024, 1024))))
    t = time.time()
    body = {"prompt": prompt, "image_urls": images, "output_format": "png"}
    if TAKE:
        body["seed"] = 1000 * int(TAKE) + sum(map(ord, job)) % 997
    if MODEL == "klein":     # $0.014 at 2K
        url = "https://fal.run/blackforestlabs/flux-3/klein/edit-image"
        body.update(image_size={"width": 2048, "height": 2048}, enable_prompt_expansion=bool(os.environ.get("EXPAND")))   # EXPAND=1: Klein rewrites the prompt itself (tried at v19)
    elif MODEL == "nb3":     # billed by tokens
        url = "https://fal.run/google/nano-banana-3/edit"
        body.update(aspect_ratio="1:1", resolution="2K")
    else:                    # FLUX 3, $0.10 at 2k
        url = "https://fal.run/blackforestlabs/flux-3/edit-image"
        body.update(aspect_ratio="1:1", resolution="2k", safety_tolerance=4)
    r = urllib.request.Request(url, data=json.dumps(body).encode(),
                               headers={"Authorization": "Key " + K, "Content-Type": "application/json"})
    try:
        out = json.load(urllib.request.urlopen(r, timeout=600))
    except urllib.error.HTTPError as e:
        return job, e.code, e.read().decode()[:300]
    urllib.request.urlretrieve(out["images"][0]["url"], os.path.join(OUT, stem + "-raw.png"))
    open(os.path.join(OUT, stem + "-response.json"), "w").write(json.dumps({k: v for k, v in out.items() if k != "images"}))
    return job, round(time.time() - t, 1)

if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(run, sys.argv[2:]):
            print(r, flush=True)
