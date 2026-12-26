"""Measures how tall each hero is drawn, crown to sole, so the page shows all of them at one size.

usage: python3 -I size35.py <figures dir> <out tsv>       (the 208 full-size cut figures, NN-<people>-<he|she>-<look>.png)

The bake used to stretch every figure to the same height, whatever stood in it: a raised sword or branch made its
hero smaller, and a lunge larger or smaller again (Stas, 2026-12-26: "the pictures differ a lot in size"). Here the
hero's drawn head (looks33.py's HEADS, off the wizard figure) is found in each of the hero's eight figures at the
scale that fits best; a hero's size is the mean of what the head says and what the height from crown to sole says.
bake.py reads the table and draws every hero at one stature.
"""
import glob, os, re, statistics, sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
LOOKS = "fighter cleric wizard barbarian leather bard druid monk".split()
HEADS = eval(re.search(r"^HEADS = (\{.*?^\})", open(os.path.join(HERE, "looks33.py")).read(), re.S | re.M)[1])
TALL, BLUR, EDGE = 360, 2.2, 20
# Where the drawn-back hand, bare shoulders or an axe hide the outline the match goes astray: the head's
# side and its top by eye, in parts of the figure's height.
BY_EYE = {
    "gnome-he-leather": (.378, .153), "gnome-she-leather": (.408, .041), "elf-she-leather": (.347, .036),
    "goliath-he-barbarian": (.250, .005), "goliath-he-druid": (.250, .107), "dragonborn-she-barbarian": (.316, .020),
    "goblin-she-leather": (.500, .066),
}
# How much of the stature a pose may take away or add: a stand is a stand, an archer's knees give a little.
BOUNDS = {"monk": (1.0, 9), "leather": (1.0, 1.08)}
STAND = (.98, 1.05)


def alpha(path):
    return Image.open(path).convert("RGBA").getchannel("A")


def ink(a, least=40):
    return a.point(lambda v: 255 * (v > least)).getbbox()


def blur(im):
    return np.asarray(im.filter(ImageFilter.GaussianBlur(BLUR)), dtype=np.float64)


def likeness(page, head):
    """Normalized cross-correlation of the head over the page; windows with next to no ink don't count."""
    (H, W), (h, w) = page.shape, head.shape
    if h >= H or w >= W:
        return None
    size = (H + h, W + w)
    spread = np.fft.rfft2(np.ones_like(head), size).conj()
    t = head - head.mean()

    def over(a, kernel):
        return np.fft.irfft2(np.fft.rfft2(a, size) * kernel, size)[:H - h + 1, :W - w + 1]
    cross, total, squares = over(page, np.fft.rfft2(t, size).conj()), over(page, spread), over(page * page, spread)
    drawn, own = squares - total * total / (h * w), (t * t).sum()
    return np.where(drawn > .35 * own, cross / np.sqrt(np.maximum(drawn, 1) * own), -1)


def find(a, head, unit):
    """(likeness, left, top, side) of the head in the figure `a`, in its pixels."""
    k = TALL / a.height
    page = Image.new("L", (int(a.width * k) + 2 * EDGE, TALL + 2 * EDGE))
    page.paste(a.resize((int(a.width * k), TALL), Image.BOX), (EDGE, EDGE))
    page, best = blur(page), (-1,)
    for s in np.exp(np.linspace(np.log(.5), np.log(1.7), 34)):
        size = int(head.width * unit * s), int(head.height * unit * s)
        c = likeness(page, blur(head.resize(size, Image.BOX)))
        if c is None:
            continue
        c = c[:int(.55 * TALL)]
        y, x = np.unravel_index(c.argmax(), c.shape)
        if c[y, x] > best[0]:
            best = float(c[y, x]), (x - EDGE) / k, (y - EDGE) / k, size[0] / k, size[1] / k
    return best


def hero(job):
    folder, who = job
    paths = {look: glob.glob(os.path.join(folder, f"??-{who}-{look}.png"))[0] for look in LOOKS}
    wizard = alpha(paths["wizard"])
    left, top, width, height = (HEADS[who] + HEADS[who][-1:])[:4]
    head = wizard.crop([int(v * wizard.height) for v in (left, top, left + width, top + height)])
    seen = {}
    for look, path in paths.items():
        a, name = alpha(path), f"{who}-{look}"
        if name in BY_EYE:
            side, crown = (v * a.height for v in BY_EYE[name])
            like = 0
        else:
            like, x, y, side, deep = find(a, head, TALL / wizard.height)
            first = max(0, int(y - .15 * deep))
            box = ink(a.crop((int(x + .25 * side), first, int(x + .75 * side), int(y + .5 * deep))), 60)
            crown = max(first + (box[1] if box else 0), y - .02 * deep)
        seen[look] = like, side, ink(a)[3] - crown
    ratio = statistics.median(seen[look][2] / seen[look][1] for look in LOOKS if look not in BOUNDS)
    rows = []
    for look, (like, side, stature) in seen.items():
        by_head, (least, most) = side * ratio, BOUNDS.get(look, STAND)
        size = by_head if look == "monk" else (by_head * stature) ** .5
        rows.append((f"{who}-{look}", round(min(max(size, stature * least), stature * most)), round(like, 2)))
    return rows


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex, open(sys.argv[2], "w") as out:
        out.write("figure\tstature\tlikeness\n")
        for rows in ex.map(hero, [(sys.argv[1], who) for who in HEADS]):
            for row in rows:
                out.write("\t".join(map(str, row)) + "\n")
