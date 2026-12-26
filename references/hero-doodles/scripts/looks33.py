"""Round 33: the four looks of the eight new trades, one sheet a hero (nat20-table CHR-28, CHR-29).

usage: FAL_API_KEY=... TAKE=1 [NOFACE=1] [DRY=1] python3 -I looks33.py <out dir> human-he human-she ...

The words, the people, the hand and the call are round5.py's at VER=v32; only what the hero wears
and holds changes: leather (Ranger, Rogue), bard, druid, monk. Each sheet takes the seed of the
sheet its hero was finally picked from, and that hero's drawn head as the last image, so the new
figures are the same person as the four the book has.
"""
import csv, glob, json, os, re, sys
import urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ROUND = "v33"
os.environ["VER"] = "v32"
os.environ.setdefault("MODEL", "klein")
if os.environ.get("DRY"):
    os.environ.setdefault("FAL_API_KEY", "none")
R = {"__name__": "round5"}
exec(compile(open(os.path.join(HERE, "round5.py")).read(), "round5.py", "exec"), R)

BOW = ("a plain bow as tall as the chest held upright at the side in one fist, the fist closed round the middle of its "
       "wood, the string drawn as one straight line from tip to tip, and a quiver of arrows on the back, the feathered "
       "ends showing over the shoulder")
LUTE = ("a round-bellied lute held slanting across the front of the body, its belly under one forearm, the other hand "
        "closed round its neck, the neck pointing out to the side, no higher than the shoulder")
SICKLE = ("a curved sickle in one fist at the height of the chest, the blade a clear hook against the white, and in the "
          "other fist one living forked branch, as long as the arm, big leaves growing on it, its top no higher than the "
          "shoulder")
# The first try, an open palm held out, read as a host asking guests in: two wound fists in a quiet guard instead.
GUARD = ("both fists raised in a quiet guard, clear of the body: one held forward at the height of the shoulder, the other "
         "close by the ribs")
HANDS = (f"{GUARD}, bands of cloth wound round both fists and forearms up to the elbow; both hands empty, no weapon "
         "anywhere, no staff, no shield")
LOOKS = {
    "leather": "in a close-fitting plain leather jerkin laced up the front, a short cape with its hood down on the "
               "shoulders, a short sheathed blade on the belt, " + BOW,
    "bard": "in a neat short jacket with a wide turned-down collar and one row of buttons, " + LUTE,
    "druid": "in a plain long tunic with a short cape of overlapping big leaves on the shoulders, " + SICKLE,
    "monk": "in a plain wrapped jacket crossed over the chest and tied with a broad cloth sash, loose trousers bound at "
            "the shins, " + HANDS,
    "monk-she": "in a plain wrapped jacket crossed over the chest and tied with a broad cloth sash, a plain skirt to the "
                "knee over loose trousers bound at the shins, " + HANDS,
}
HIDE = "a neat sleeveless jerkin of stitched hide and fur patches with a row of long rib bones sewn across the chest"
GOBLIN_HE = {   # his people's dress, round 30: what the hunt leaves; the signs of the look stay
    "leather": f"in {HIDE} as armour, a short sheathed blade on the belt, {BOW}",
    "bard": "in a short jacket of stitched hides with a strip of fur at the neck, " + LUTE,
    "druid": "in a long tunic of stitched hides with a short cape of overlapping big leaves on the shoulders, " + SICKLE,
    "monk": "in a wrapped jacket of soft hide crossed over the chest and tied with a broad sash of fur, loose trousers "
            "bound at the shins, " + HANDS.replace("bands of cloth wound", "strips of soft hide wound"),
}
# Zoya's read, 2026-12-26: what a people's build or habit does to the thing in hand. hero -> look -> (old, new)
EARS = ("the feathered ends showing over the shoulder", "the feathered ends showing just behind the shoulder, below the ear")
MENDS = {
    **{f"{p}-{w}": {"leather": EARS} for p in ("elf", "goblin", "satyr") for w in ("he", "she")},
    "human-she": {"leather": ("a quiver of arrows on the back, the feathered ends showing over the shoulder",
                              "a quiver of arrows at the hip")},
    "halfling-she": {"monk": ("tied with a broad cloth sash", "tied with a broad cloth sash over the apron")},
    "hobgoblin-she": {"monk": (GUARD, GUARD + ", the elbow of the forward arm lifted high")},
}
MENDS["satyr-he"]["monk"] = ("loose trousers bound at the shins", "loose trousers to the knee, the shaggy goat legs bare below")
MENDS["satyr-she"]["monk"] = ("a plain skirt to the knee over loose trousers bound at the shins",
                              "a plain skirt to the knee, the shaggy goat legs bare below")

S = R["SPECIES"]
SKIRT = [("under her mail or her coat (as a barbarian the knee skirt said below)",
          "under her leathers, her jacket or her tunic (with the wrapped jacket the knee skirt said below)"),
         ("Under her mail or her coat she has", "Under her leathers, her jacket or her tunic she has")]
for people in S:
    for old, new in SKIRT:
        S[people]["she"] = S[people]["she"].replace(old, new)
    assert not re.search(r"\bmail\b|barbarian", S[people]["she"] + S[people]["he"]), people

FACE_LEAD = ("The first image is a blank sheet to draw on. The second and third images are only examples of the hand: copy "
             "their looseness, their simplicity and how little they draw, with a darker and heavier line, and copy nothing "
             "they show (no bed, no stones, no man). The last image is the head of the very person drawn here, in this very "
             "hand: give all four figures that same head, drawn the same simple way, with the same face, the same hair and "
             "the same thing on the head, if there is one. Copy only the head: not what stands beside it. ")
PLAIN_LEAD = ("The first image is a blank sheet to draw on. The other images are only examples of the hand: copy their "
              "looseness, their simplicity and how little they draw, with a darker and heavier line, and copy nothing they "
              "show (no bed, no stones, no man). ")


def sheet(job):
    species, _, who = job.partition("-")
    s = S[species]
    g = dict(LOOKS)
    if job == "goblin-he":
        g.update(GOBLIN_HE)
    g["monk"] = g["monk" if who == "he" else "monk-she"]
    for look, (old, new) in MENDS.get(job, {}).items():
        assert old in g[look], (job, look)
        g[look] = g[look].replace(old, new)
    name = species if who == "he" else species + " woman"
    is_ = s.get("is_" + who, s["is"])
    article = "An" if species[0] in "aeiou" else "A"
    return ((PLAIN_LEAD if os.environ.get("NOFACE") else FACE_LEAD) +
            f"Draw four separate small sketches on one white sheet, each {R['HAND']}. They stand in a two-by-two grid with "
            f"wide empty white gaps between them, and all four show the same {name}, {s['same']} each "
            f"time, dressed for four different trades. {article} {species} is {is_}.{s.get(who, '')} "
            f"Top left: {g['leather']}. Top right: {g['bard']}. Bottom left: {g['druid']}. Bottom right: {g['monk']}. "
            f"Each figure is whole, {s['whole']}, seen from the front and a little to the side, and small, with white all "
            f"round it; no figure touches or overlaps another; no dividing lines, no labels, no captions. {R['STYLE']}")


# hero -> (left, top, width[, height]) of the head on the picked wizard figure, in figure heights
HEADS = {
    "human-he": (.27, .05, .26), "human-she": (.25, .09, .28),
    "halfling-he": (.25, .08, .43), "halfling-she": (.23, .03, .32),
    "dwarf-he": (.27, .02, .38), "dwarf-she": (.20, .08, .36),
    "gnome-he": (.26, .09, .41), "gnome-she": (.19, .04, .44),
    "elf-he": (.17, .02, .40), "elf-she": (.15, .02, .36),
    "orc-he": (.24, .03, .31), "orc-she": (.21, .04, .36),
    "goliath-he": (.26, .02, .26), "goliath-she": (.32, .03, .25),
    "dragonborn-he": (.22, .04, .30), "dragonborn-she": (.17, .06, .32),
    "tiefling-he": (.22, .02, .28), "tiefling-she": (.20, .08, .28),
    "satyr-he": (.20, .03, .35), "satyr-she": (.20, .02, .32),
    "goblin-he": (.19, .03, .55, .34), "goblin-she": (.13, .03, .60, .32),
    "hobgoblin-he": (.22, .06, .30), "hobgoblin-she": (.25, .09, .30),
    "kobold-he": (.19, .12, .40, .30), "kobold-she": (.22, .03, .37),
}


def picks():
    """hero -> (number, row, seed): the sheet the hero was finally picked from."""
    seeds = {}
    for path in glob.glob(os.path.join(ROOT, "rounds", "**", "seeds.tsv"), recursive=True):
        for row in csv.reader(open(path), delimiter="\t"):
            if len(row) > 1 and row[-1].isdigit():
                seeds[os.path.basename(row[0]).rsplit(".", 1)[0]] = int(row[-1])
    out = {}
    for row in csv.DictReader(open(os.path.join(ROOT, "final", "picks-final.tsv")), delimiter="\t"):
        stem = row["sheet"].rsplit(".", 1)[0]
        out[f"{row['people']}-{row['who']}"] = (int(row["number"]), row["row"], seeds.get(stem) or seeds.get(stem[:-4]))
    return out


def head(job):
    """The hero's drawn head, cut from the picked wizard figure (its staff stands clear of the face)."""
    n = picks()[job][0]
    for folder in ("final", "picked-new-sheet", "picked"):
        path = os.path.join(ROOT, folder, f"{n:02d}-{job}-wizard.png")
        if os.path.exists(path):
            break
    im = Image.open(path).convert("RGBA")
    flat = Image.new("RGB", im.size, "white")
    flat.paste(im.convert("RGB"), mask=im.split()[3])
    left, top, width, height = (HEADS[job] + HEADS[job][-1:])[:4]
    w, h = flat.size
    cut = flat.crop((int(left * h), int(top * h), min(w, int((left + width) * h)), int((top + height) * h)))
    side = max(cut.size)
    square = Image.new("RGB", (side, side), "white")
    square.paste(cut, ((side - cut.width) // 2, (side - cut.height) // 2))
    return square.resize((1024, 1024))


def run(job):
    prompt, take = sheet(job), os.environ.get("TAKE", "1")
    noface = bool(os.environ.get("NOFACE"))
    stem = f"{job}-sheet-refs-{ROUND}-klein-t{take}" + ("-noface" if noface else "")
    out = sys.argv[1]
    open(os.path.join(out, stem + "-prompt.txt"), "w").write(prompt + "\n")
    if os.environ.get("DRY"):
        return job, "dry"
    images = [Image.new("RGB", (1024, 1024), "white")]
    images += [Image.open(R["MAP"] + f).convert("RGB").resize((1024, 1024)) for f in R["REFS"]]
    if not noface:
        images.append(head(job))
    seed = (picks()[job][2] or 1000) + 10000 * (int(take) - 1)   # take 1 is the picked sheet's own seed
    body = {"prompt": prompt, "image_urls": [R["uri"](im) for im in images], "output_format": "png", "seed": seed,
            "image_size": {"width": 2048, "height": 2048}, "enable_prompt_expansion": False}
    req = urllib.request.Request("https://fal.run/blackforestlabs/flux-3/klein/edit-image", data=json.dumps(body).encode(),
                                 headers={"Authorization": "Key " + R["K"], "Content-Type": "application/json"})
    try:
        answer = json.load(urllib.request.urlopen(req, timeout=600))
    except urllib.error.HTTPError as e:
        return job, e.code, e.read().decode()[:300]
    urllib.request.urlretrieve(answer["images"][0]["url"], os.path.join(out, stem + "-raw.png"))
    return job, seed


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        for done in ex.map(run, sys.argv[2:]):
            print(*done, sep="\t", flush=True)
