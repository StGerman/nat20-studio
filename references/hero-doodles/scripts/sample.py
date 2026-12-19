# Hero doodles, sample round (2026-12-19): one species in the four trades, drawn one by one (1k, $0.048 a call) and as one
# sheet of four (2k, $0.10 a call), FLUX 3 edit on a white sheet, as the map doodles are (worlds/wend/mapgen/doodles.ts).
# usage: python3 -I sample.py <out dir> <job> ...   jobs: fighter cleric wizard barbarian sheet-charcoal sheet-pencil sheet-ink
import base64, io, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

OUT = sys.argv[1]
K = os.environ["FAL_API_KEY"]
CHARCOAL = ("a quick, crude sketch in charcoal, the kind a bored boy with a stick of charcoal makes on a board in a minute: "
            "a few dozen loose dark strokes, simple cartoon shapes, a thumb smudge or two for shade, not a finished illustration")
PENCIL = ("a tiny, crude, quick margin doodle in soft grey graphite pencil, the kind a bored traveller scribbles beside a note "
          "on a map: a few dozen loose strokes, simple cartoon shapes, a few hatch lines at most, not a finished illustration")
INK = ("a quick, crude doodle in black ink with a dip pen, the kind a clerk's boy scratches in a margin in a minute: bold "
       "black outlines and a few solid black accents, simple cartoon shapes, a few dozen strokes, only pure black and pure "
       "white, no grey at all, no shading, no hatching, no smudge, not a finished illustration")
STYLE = ("Dry, deadpan humour. No colour except the charcoal or pencil, no text, no letters, no numbers, no frame, no ground "
         "line, no buildings, no shadow on the ground, no paper texture. Pure white background.")
WHO = ("a kobold: a child-sized, thin, scaly lizard-like person standing upright on two legs, with a long snout, two small "
       "horns swept back, a long tail, and eyes squinted nearly shut against the light")
TRADES = {
    "fighter": "in a mail shirt that hangs to its knees, holding a longsword in one hand and a round shield nearly its own size on the other arm",
    "cleric": "in a mail shirt that hangs to its knees, a mace in one hand and a round shield on the other arm, a plain round tin disc on a cord around its neck",
    "wizard": "in a plain long coat, leaning on a wooden staff taller than itself, a thick book clamped under the other arm",
    "barbarian": "bare-chested in a rough hide kilt, a greataxe far too big for it resting on one shoulder",
}

def one(trade):
    return (f"Draw {CHARCOAL}: {WHO}, {TRADES[trade]}. The whole figure, head to feet and tail, seen from the front and a "
            f"little to the side. Only this one figure and what it carries. {STYLE} The drawing small and centred with "
            f"plenty of white space around it.")

def sheet(hand):
    t = TRADES
    return (f"Draw four separate small sketches on one white sheet, each {hand}. They stand in a two-by-two grid with wide "
            f"empty white gaps between them, and all four show the same kobold, the same face, horns and build each time, "
            f"dressed for four different trades. The kobold is {WHO[10:]}. Top left: {t['fighter']}. Top right: {t['cleric']}. "
            f"Bottom left: {t['wizard']}. Bottom right: {t['barbarian']}. Each figure is whole, head to feet and tail, seen "
            f"from the front and a little to the side; no figure touches or overlaps another; no dividing lines, no labels, "
            f"no captions. {STYLE}")

JOBS = {**{t: (one(t), "1k") for t in TRADES},
        "sheet-charcoal": (sheet(CHARCOAL), "2k"), "sheet-pencil": (sheet(PENCIL), "2k"),
        "sheet-ink": (sheet(INK), "2k")}

def white():
    b = io.BytesIO(); Image.new("RGB", (1024, 1024), "white").save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def run(job):
    prompt, res = JOBS[job]
    open(os.path.join(OUT, f"kobold-{job}-v1-prompt.txt"), "w").write(prompt + "\n")
    t = time.time()
    body = {"prompt": prompt, "image_urls": [white()], "aspect_ratio": "1:1", "resolution": res, "output_format": "png",
            "safety_tolerance": 4}
    r = urllib.request.Request("https://fal.run/blackforestlabs/flux-3/edit-image", data=json.dumps(body).encode(),
                               headers={"Authorization": "Key " + K, "Content-Type": "application/json"})
    try:
        out = json.load(urllib.request.urlopen(r, timeout=600))
    except urllib.error.HTTPError as e:
        return job, e.code, e.read().decode()[:300]
    urllib.request.urlretrieve(out["images"][0]["url"], os.path.join(OUT, f"kobold-{job}-v1-raw.png"))
    return job, res, round(time.time() - t, 1)

if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(run, sys.argv[2:]):
            print(r, flush=True)
