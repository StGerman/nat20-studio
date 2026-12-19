# Round 9: cuts every 2x2 sheet into its four figures, one figure a file, as transparent PNGs in one ink.
# Stas, 2026-12-19 14:27Z: «нареж пожалуйста все рисунки на отдельных персонажей по одному персонажу на рисунок,
# не только выбранные но и не выбранные тобой». The white paper is the key: alpha is the darkness of the stroke.
# A figure is found as a connected blob (not by the sheet's quarters), so a long sword or axe is never clipped
# and a neighbour's tip never comes along. usage: python3 -I cut9.py   (reads v9/ and rejected/, writes */cut/)
import glob, os, sys
from collections import deque
import numpy as np
from PIL import Image, ImageFilter, ImageOps
D = os.path.dirname(os.path.abspath(__file__)) + "/"
TRADES = ["fighter", "cleric", "wizard", "barbarian"]
INK, PAPER, K, PAD = (28, 28, 32), 232, 8, 24

def blobs(mask_small):
    h, w = mask_small.shape
    lab = np.zeros((h, w), np.int32); n = 0; sizes = [0]
    for y0, x0 in zip(*np.nonzero(mask_small)):
        if lab[y0, x0]:
            continue
        n += 1; lab[y0, x0] = n; q = deque([(y0, x0)]); c = 0
        while q:
            y, x = q.popleft(); c += 1
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < h and 0 <= xx < w and mask_small[yy, xx] and not lab[yy, xx]:
                        lab[yy, xx] = n; q.append((yy, xx))
        sizes.append(c)
    return lab, sizes

def figures(gray):
    """Four boolean masks at full size, in sheet order, and whether the blobs were clean."""
    a = np.asarray(gray); H, W = a.shape
    dark = Image.fromarray(((a < PAPER) * 255).astype(np.uint8))
    small = dark.resize((W // K, H // K), Image.BOX).point(lambda v: 255 if v > 6 else 0).filter(ImageFilter.MaxFilter(5))
    lab, sizes = blobs(np.asarray(small) > 0)
    order = sorted(range(1, len(sizes)), key=lambda i: -sizes[i])
    big = [i for i in order[:4]]
    clean = len(big) == 4 and sizes[big[3]] > 0.25 * sizes[big[0]] and (len(order) < 5 or sizes[order[4]] < 0.12 * sizes[big[0]])
    if not clean:
        return None, False
    boxes = {}
    for i in big:
        ys, xs = np.nonzero(lab == i); boxes[i] = (xs.min(), ys.min(), xs.max(), ys.max(), xs.mean(), ys.mean())
    # a small stray blob (a curl of smoke, a flower) joins the nearest figure when it is close to it
    for i in order[4:]:
        ys, xs = np.nonzero(lab == i); cx, cy = xs.mean(), ys.mean()
        def gap(b):
            return max(b[0] - cx, cx - b[2], 0) + max(b[1] - cy, cy - b[3], 0)
        near = min(big, key=lambda j: gap(boxes[j]))
        if gap(boxes[near]) < 12:
            lab[lab == i] = near
    rows = sorted(big, key=lambda i: boxes[i][5]); top, bottom = sorted(rows[:2], key=lambda i: boxes[i][4]), sorted(rows[2:], key=lambda i: boxes[i][4])
    out = []
    for i in top + bottom:
        m = Image.fromarray(((lab == i) * 255).astype(np.uint8)).resize((W, H), Image.NEAREST)
        out.append(np.asarray(m) > 0)
    return out, True

def quarters(gray):
    a = np.asarray(gray); H, W = a.shape; out = []
    for i in range(4):
        m = np.zeros((H, W), bool); m[(i // 2) * H // 2:(i // 2 + 1) * H // 2, (i % 2) * W // 2:(i % 2 + 1) * W // 2] = True; out.append(m)
    return out

def cut(src, prefix):
    gray = ImageOps.grayscale(Image.open(src).convert("RGB")); a = np.asarray(gray).astype(np.float32)
    masks, clean = figures(gray)
    if not clean:
        masks = quarters(gray)
    alpha = np.clip((PAPER - a) * 255.0 / PAPER * 1.15, 0, 255)
    for name, m in zip(TRADES, masks):
        al = np.where(m, alpha, 0).astype(np.uint8)
        ys, xs = np.nonzero(al > 20)
        x0, y0, x1, y1 = max(0, xs.min() - PAD), max(0, ys.min() - PAD), min(al.shape[1], xs.max() + PAD), min(al.shape[0], ys.max() + PAD)
        im = Image.new("RGBA", (x1 - x0, y1 - y0), INK + (0,)); im.putalpha(Image.fromarray(al[y0:y1, x0:x1]))
        im.save(f"{prefix}-{name}.png", optimize=True)
    return clean

if __name__ == "__main__":
    os.makedirs(D + "v9/cut", exist_ok=True); os.makedirs(D + "rejected/cut", exist_ok=True)
    flagged = []
    for line in open(D + "v9/numbers.tsv").read().split("\n")[1:]:
        if not line:
            continue
        n, people, who, take, star = line.split("\t")
        if not cut(f"{D}v9/{people}-{who}-sheet-refs-v9-klein-t{take}-raw.png", f"{D}v9/cut/{int(n):03d}-{people}-{who}"):
            flagged.append(n)
    for f in sorted(glob.glob(D + "rejected/*-sheet-refs-v9-klein-t*-raw.png")):
        stem = os.path.basename(f).replace("-sheet-refs-v9-klein", "").replace("-raw.png", "")
        if not cut(f, D + "rejected/cut/" + stem):
            flagged.append(stem)
    print("cut by quarters, not by blobs:", flagged)
