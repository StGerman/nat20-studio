# Sample without jokes (2026-12-19, rounds v14-v15 on Klein): plain gear, women told at a glance, everyone well kept.
# The only jokes left are the orc's daisies, the gnome's cap and the human's pack (Stas, 15:34Z). Numbers 112-124.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont, ImageOps
import cut9
D = cut9.D
SHOW = [("dwarf", "he", "v14", 1), ("dwarf", "she", "v15", 1), ("orc", "he", "v14", 1), ("orc", "she", "v14", 1),
        ("hobgoblin", "he", "v15", 1), ("hobgoblin", "she", "v15", 1), ("goliath", "he", "v15", 2), ("goliath", "she", "v15", 1),
        ("human", "he", "v15", 1), ("human", "she", "v15", 1), ("gnome", "he", "v15", 1), ("gnome", "she", "v15", 1),
        ("tiefling", "she", "v15", 1)]
S, PAD, CAP, COLS = 760, 24, 66, 5
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 50)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
rows_n = -(-len(SHOW) // COLS)
im = Image.new("RGB", (COLS * (S + PAD) + PAD, rows_n * (S + CAP + PAD) + PAD), "white"); d = ImageDraw.Draw(im)
n = 112; tsv = ["number\tpeople\twho\tround\ttake"]
os.makedirs(D + "v15/cut", exist_ok=True)
for k, (p, who, v, t) in enumerate(SHOW):
    raw = f"{D}{v}/{p}-{who}-sheet-refs-{v}-klein-t{t}-raw.png"
    x, y = PAD + (k % COLS) * (S + PAD), PAD + (k // COLS) * (S + CAP + PAD)
    d.text((x, y + 4), str(n), fill=(180, 40, 40), font=big); d.text((x + 130, y + 16), f"{p}, {who}", fill=(60, 60, 60), font=small)
    im.paste(ImageOps.grayscale(Image.open(raw)).convert("RGB").resize((S, S), Image.LANCZOS), (x, y + CAP))
    d.rectangle((x, y + CAP, x + S - 1, y + CAP + S - 1), outline=(210, 210, 210), width=1)
    tsv.append(f"{n}\t{p}\t{who}\t{v}\t{t}"); print(n, cut9.cut(raw, f"{D}v15/cut/{n}-{p}-{who}")); n += 1
im.save(D + "sample-sheet-v15.jpg", quality=86); open(D + "v15/numbers.tsv", "w").write("\n".join(tsv) + "\n"); print(im.size)
