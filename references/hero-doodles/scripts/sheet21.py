# Sample v20 + v21 (2026-12-19). v20 = Stas's own prompts drawn word for word (run20.py); v21 = his postures inside
# the v19 frame (round5.py VER=v21). Numbers 143-150 (v20) and 151-156 (v21).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import cut9
D = cut9.D
V20 = lambda n, p, w, t=1: (f"{D}v20/{n:02d}-{p}-{w}-v20-klein-t{t}-raw.png", "v20", p, w, t)
V21 = lambda p, w, t=1: (f"{D}v21/{p}-{w}-sheet-refs-v21-klein{'' if t == 1 else f'-t{t}'}-raw.png", "v21", p, w, t)
A = [V20(4, "halfling", "she"), V20(17, "tiefling", "he"), V20(13, "goliath", "he"), V20(11, "orc", "he", 2)]
B = [V20(2, "human", "she"), V20(9, "elf", "he"), V20(12, "orc", "she"), V20(24, "hobgoblin", "she")]
C = [V21("halfling", "she"), V21("tiefling", "he"), V21("goliath", "he"), V21("orc", "he")]
E_ = [V21("goliath", "he", 4), V21("orc", "he", 4)]
NUM = {}; n = 143
for it in A + B + C + E_: NUM[it[0]] = n; n += 1
S, PAD, CAP, COLS = 900, 24, 70, 4
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 52)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
LAB = {"v20": "your v20, word for word", "v21": "v21: your posture, v19 frame"}
def page(rows, out):
    im = Image.new("RGB", (COLS * (S + PAD) + PAD, len(rows) * (S + CAP + PAD) + PAD), "white"); d = ImageDraw.Draw(im)
    for r, row in enumerate(rows):
        for k, (raw, ver, p, w, t) in enumerate(row):
            x, y = PAD + k * (S + PAD), PAD + r * (S + CAP + PAD)
            d.text((x, y + 4), str(NUM[raw]), fill=(180, 40, 40), font=big)
            d.text((x + 130, y + 18), f"{p}, {w}   {LAB[ver]}", fill=(60, 60, 60), font=small)
            im.paste(ImageOps.grayscale(Image.open(raw)).convert("RGB").resize((S, S), Image.LANCZOS), (x, y + CAP))
            d.rectangle((x, y + CAP, x + S - 1, y + CAP + S - 1), outline=(210, 210, 210), width=1)
    im.save(D + out, quality=86); print(out, im.size)
page([A, C], "sample-sheet-v20-v21.jpg"); page([B, E_], "sample-sheet-v20-v21-rest.jpg")
for ver in ("v20", "v21"):
    os.makedirs(f"{D}{ver}/cut", exist_ok=True); tsv = ["number\tpeople\twho\ttake\tfile"]
    for raw, v, p, w, t in A + B + C + E_:
        if v != ver: continue
        tsv.append(f"{NUM[raw]}\t{p}\t{w}\t{t}\t{os.path.basename(raw)}"); print(NUM[raw], cut9.cut(raw, f"{D}{ver}/cut/{NUM[raw]}-{p}-{w}"))
    open(f"{D}{ver}/numbers.tsv", "w").write("\n".join(tsv) + "\n")
