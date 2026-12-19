# Cuts a 2x2 sheet into its four figures and cleans each as doodle_clean.py does (paper to pure white, crop with a margin).
# usage: python3 -I cut.py <sheet-raw.png> <out prefix>   writes <prefix>-<trade>.png
import sys
from PIL import Image, ImageOps
src, prefix = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
w, h = im.size
names = ["fighter", "cleric", "wizard", "barbarian"]
for i, name in enumerate(names):
    x, y = (i % 2) * w // 2, (i // 2) * h // 2
    q = im.crop((x, y, x + w // 2, y + h // 2))
    lum = ImageOps.grayscale(q)
    hi = 232
    lut = [255 if v >= hi else int(v * 255 / hi) for v in range(256)]
    mask = lum.point(lambda v: 255 if v < hi else 0)
    out = Image.merge("RGB", [ch.point(lut) for ch in q.split()])
    out.paste((255, 255, 255), mask=ImageOps.invert(mask))
    box = mask.getbbox()
    if box:
        pad = 24
        out = out.crop((max(0, box[0] - pad), max(0, box[1] - pad), min(q.width, box[2] + pad), min(q.height, box[3] + pad)))
    out.save(f"{prefix}-{name}.png")
    print(name, out.size)
