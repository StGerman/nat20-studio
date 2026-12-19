# Hero doodles, round 2 (2026-12-19): Stas liked the pencil sheet but it is not the map doodles' hand, and asked for a
# kobold girl. Sheets of four at 2k ($0.10 a call), FLUX 3 edit. With `refs`, the map's own pencil doodles go in as
# style references (worlds/wend/mapgen/out/doodles/*-raw.png) after a blank sheet.
# usage: python3 -I round2.py <out dir> <job> ...
import base64, io, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

OUT = sys.argv[1]
VER = os.environ.get("VER", "v2")
K = os.environ["FAL_API_KEY"]
MAP = "/mnt/project-files/worlds/wend/mapgen/out/doodles/"
REFS = ["d_ring_hands-raw.png", "d_halfway_bed-raw.png"]  # v3 had the sheepdog too: its fur got onto the kobolds
HAND = ("a tiny, crude, quick margin doodle in thin soft grey graphite pencil, the kind a bored traveller scribbles beside a "
        "note on a map: a light wobbly outline in a few dozen loose strokes, simple cartoon shapes, dots for eyes, mitten "
        "hands, no anatomy, no muscles, no scales drawn one by one, a few light hatch lines at most, most of the figure "
        "left as bare white paper; a child could copy it; not a finished illustration")
STYLE = ("Dry, deadpan humour. Grey pencil only, no colour at all, no brown, no text, no letters, no numbers, no frame, no "
         "ground line, no buildings, no shadow, no paper texture. Pure white background.")
KOBOLD = ("a child-sized, thin little dragon-like lizard person standing upright: a lizard's head with a long blunt snout like "
          "a small crocodile's, no ears at all, no fur, no whiskers, two small horns swept back from the top of the head, a "
          "thick lizard tail that curls at the tip, and eyes squinted to two short lines against the light. The skin is smooth "
          "and bare, drawn as a plain outline with no hatching on it; never a rat, a mouse or a goblin")
HE = {
    "fighter": "in a mail shirt that hangs to the knees, a longsword in one hand and a round shield nearly their own size on the other arm",
    "cleric": "in a mail shirt that hangs to the knees, a mace in one hand and a round shield on the other arm, a plain round tin disc on a cord around the neck",
    "wizard": "in a plain long coat, leaning on a wooden staff taller than themself, a thick book clamped under the other arm",
    "barbarian": "bare-chested in a rough hide kilt, a greataxe far too big for them resting on one shoulder",
}
SHE = dict(HE, barbarian="in a rough hide tunic belted with rope, a greataxe far too big for her resting on one shoulder")
MARKS = {
    "he": ("a kobold", HE, ""),
    "she-kerchief": ("a kobold woman", SHE, " She wears a plain headscarf that covers the top of her head like a bonnet and is knotted under her jaw, with the two horns poking up through the cloth, in all four; nothing is tied round her neck."),
    "she-beads": ("a kobold woman", SHE, " She is slighter and narrower in the shoulder, with a longer neck, a string of big round beads around it and a hem of a long skirt showing under whatever she wears, in all four."),
    "she-plain": ("a kobold woman", SHE, " She is slighter, narrower in the shoulder and longer in the neck than a kobold man, with smaller horns and a small ring through the edge of one ear frill, in all four; nothing else marks her: no eyelashes, no bow, no lipstick, no chest."),
}

def sheet(who, refs):
    name, t, mark = MARKS[who]
    lead = ("The first image is a blank sheet to draw on. The other images are only examples of the hand: copy their thin "
            "grey pencil line, their looseness, their cartoon simplicity and how little they draw, and copy nothing they "
            "show (no bed, no stones, no man). " if refs else "")
    return (f"{lead}Draw four separate small sketches on one white sheet, each {HAND}. They stand in a two-by-two grid with "
            f"wide empty white gaps between them, and all four show the same {name[2:]}, the same face, horns and build each "
            f"time, dressed for four different trades. A kobold is {KOBOLD}.{mark} Top left: {t['fighter']}. Top right: "
            f"{t['cleric']}. Bottom left: {t['wizard']}. Bottom right: {t['barbarian']}. Each figure is whole, head to feet "
            f"and tail, seen from the front and a little to the side, and small, with white all round it; no figure touches "
            f"or overlaps another; no dividing lines, no labels, no captions. {STYLE}")

def uri(im):
    b = io.BytesIO(); im.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def run(job):
    who, _, how = job.partition("@")          # he@refs, she-kerchief@refs, he@plain
    refs = how == "refs"
    prompt = sheet(who, refs)
    stem = f"kobold-{who}-sheet-{how}-{VER}"
    open(os.path.join(OUT, stem + "-prompt.txt"), "w").write(prompt + "\n")
    images = [uri(Image.new("RGB", (1024, 1024), "white"))]
    if refs:
        images += [uri(Image.open(MAP + f).convert("RGB").resize((1024, 1024))) for f in REFS]
    t = time.time()
    body = {"prompt": prompt, "image_urls": images, "aspect_ratio": "1:1", "resolution": "2k", "output_format": "png",
            "safety_tolerance": 4}
    r = urllib.request.Request("https://fal.run/blackforestlabs/flux-3/edit-image", data=json.dumps(body).encode(),
                               headers={"Authorization": "Key " + K, "Content-Type": "application/json"})
    try:
        out = json.load(urllib.request.urlopen(r, timeout=600))
    except urllib.error.HTTPError as e:
        return job, e.code, e.read().decode()[:300]
    urllib.request.urlretrieve(out["images"][0]["url"], os.path.join(OUT, stem + "-raw.png"))
    return job, round(time.time() - t, 1)

if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(run, sys.argv[2:]):
            print(r, flush=True)
