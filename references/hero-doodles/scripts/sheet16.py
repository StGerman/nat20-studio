# Sample v16 (2026-12-19): each people's own build, after Stas's «орк стал карликом». Numbers 125-132.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import cut9
D = cut9.D
SHOW = [("orc", "he", 4, True), ("orc", "he", 5, False), ("orc", "she", 4, True), ("orc", "she", 5, False),
        ("goliath", "he", 1, False), ("elf", "he", 1, False), ("hobgoblin", "she", 1, False), ("human", "he", 1, False)]
S, PAD, CAP, COLS = 900, 24, 70, 4
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 52)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
im = Image.new("RGB", (COLS * (S + PAD) + PAD, 2 * (S + CAP + PAD) + PAD), "white"); d = ImageDraw.Draw(im)
n = 125; tsv = ["number\tpeople\twho\ttake\tstar"]; os.makedirs(D + "v16/cut", exist_ok=True)
for k, (p, who, t, star) in enumerate(SHOW):
    raw = f"{D}v16/{p}-{who}-sheet-refs-v16-klein-t{t}-raw.png"
    x, y = PAD + (k % COLS) * (S + PAD), PAD + (k // COLS) * (S + CAP + PAD)
    d.text((x, y + 4), str(n), fill=(180, 40, 40), font=big)
    d.text((x + 130, y + 18), f"{p}, {who}" + ("   \u2605 my pick" if star else ""), fill=(60, 60, 60), font=small)
    im.paste(ImageOps.grayscale(Image.open(raw)).convert("RGB").resize((S, S), Image.LANCZOS), (x, y + CAP))
    d.rectangle((x, y + CAP, x + S - 1, y + CAP + S - 1), outline=(180, 40, 40) if star else (210, 210, 210), width=4 if star else 1)
    tsv.append(f"{n}\t{p}\t{who}\t{t}\t{star}"); print(n, cut9.cut(raw, f"{D}v16/cut/{n}-{p}-{who}")); n += 1
im.save(D + "sample-sheet-v16.jpg", quality=86); open(D + "v16/numbers.tsv", "w").write("\n".join(tsv) + "\n"); print(im.size)
