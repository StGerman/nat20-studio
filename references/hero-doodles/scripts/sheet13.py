# Sample of the new jokes (2026-12-19, rounds v11-v13 on Klein): the people's joke and the trade's joke on one figure.
# Shown: the v13 sheets, numbers 104-111, the thread's pick of each pair starred. Then the dark closing page.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np
import cut9
D = cut9.D
ROWS = [("orc", [2, 1]), ("elf", [2, 1]), ("dwarf", [1, 2]), ("tiefling", [1, 2])]
raw = lambda p, t: f"{D}v13/{p}-he-sheet-refs-v13-klein-t{t}-raw.png"
S, PAD, CAP = 900, 24, 70
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 52)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
im = Image.new("RGB", (4 * (S + PAD) + PAD, 2 * (S + CAP + PAD) + PAD), "white"); d = ImageDraw.Draw(im)
n = 104; rows = ["number\tpeople\twho\ttake\tstar"]
for i, (p, takes) in enumerate(ROWS):
    for c, t in enumerate(takes):
        k = i * 2 + c; x, y = PAD + (k % 4) * (S + PAD), PAD + (k // 4) * (S + CAP + PAD)
        d.text((x, y + 4), str(n), fill=(180, 40, 40), font=big)
        d.text((x + 130, y + 18), f"{p}, he" + ("   \u2605 my pick" if c == 0 else ""), fill=(60, 60, 60), font=small)
        im.paste(ImageOps.grayscale(Image.open(raw(p, t))).convert("RGB").resize((S, S), Image.LANCZOS), (x, y + CAP))
        d.rectangle((x, y + CAP, x + S - 1, y + CAP + S - 1), outline=(180, 40, 40) if c == 0 else (210, 210, 210), width=4 if c == 0 else 1)
        rows.append(f"{n}\t{p}\the\t{t}\t{c == 0}")
        os.makedirs(D + "v13/cut", exist_ok=True)
        print(n, cut9.cut(raw(p, t), f"{D}v13/cut/{n}-{p}-he"))
        n += 1
im.save(D + "sample-sheet-v13.jpg", quality=86); open(D + "v13/numbers.tsv", "w").write("\n".join(rows) + "\n")
print(im.size)
