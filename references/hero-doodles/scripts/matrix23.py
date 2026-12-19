# Batch v23 (2026-12-19), for Stas's «генерируем оставшиеся листы потом режем их на матрицу "герой" x "классы"»:
# the thread's pick of one sheet a hero out of three takes, cut into figures (cut9), and laid out as a matrix,
# one row a hero (the order and the one-line stories of his file), one column a trade.
# usage: python3 -I matrix23.py     writes v23/matrix/, v23/cut/, hero-matrix-v23-1.jpg, -2.jpg, hero-doodles-v23-matrix.zip
import os, re, sys, textwrap, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import cut9
D = cut9.D
ORDER = ["human", "halfling", "dwarf", "gnome", "elf", "orc", "goliath", "dragonborn", "tiefling", "satyr", "goblin", "hobgoblin", "kobold"]
RU = dict(zip(ORDER, ["человек", "полурослик", "дварф", "гном", "эльф", "орк", "голиаф", "драконорождённый", "тифлинг", "сатир", "гоблин", "хобгоблин", "кобольд"]))
# take picked for each hero; "v21" = the v21 sample sheet (number 154), the one orc where the gardener reads
PICK = {"human": (1, 1), "halfling": (1, 1), "dwarf": (1, 1), "gnome": (1, 3), "elf": ("v24:1", "v24:1"), "orc": ("v21", 1), "goliath": (3, 2),
        "dragonborn": (1, 1), "tiefling": (1, 2), "satyr": (1, 3), "goblin": (3, 3), "hobgoblin": (1, 1), "kobold": (1, 1)}
s3 = open(D + "hero-doodles-prompts-v20-stas.md").read().split("\n## 3. ")[1].split("\n## 4. ")[0]
BIO = {(p.lower(), w): b for n, p, w, b in re.findall(r"### (\d+)\. (\w+), (he|she)\n\n\*\*(.*?)\*\*", s3)}
def raw(p, w, t):
    if isinstance(t, str) and ":" in t:   # "v24:1" = take 1 of a later round (the elves redrawn with long hair, 19:01Z)
        v, k = t.split(":"); return f"{D}{v}/{p}-{w}-sheet-refs-{v}-klein-t{k}-raw.png"
    return f"{D}v21/{p}-{w}-sheet-refs-v21-klein-raw.png" if t == "v21" else f"{D}v23/{p}-{w}-sheet-refs-v23-klein-t{t}-raw.png"
os.makedirs(D + "v23/matrix", exist_ok=True); os.makedirs(D + "v23/cut", exist_ok=True)
rows = []; tsv = ["number\tpeople\twho\tpicked\tsheet\tclean cut"]
for i, p in enumerate(ORDER):
    for j, w in enumerate(("he", "she")):
        n = 2 * i + j + 1; t = PICK[p][j]
        ok = cut9.cut(raw(p, w, t), f"{D}v23/matrix/{n:02d}-{p}-{w}")
        tsv.append(f"{n}\t{p}\t{w}\t{t}\t{os.path.basename(raw(p, w, t))}\t{ok}")
        rows.append((n, p, w))
        for k in (1, 2, 3):
            cut9.cut(raw(p, w, k), f"{D}v23/cut/{p}-{w}-t{k}")
            if p == "elf":
                os.makedirs(D + "v24/cut", exist_ok=True); cut9.cut(raw(p, w, f"v24:{k}"), f"{D}v24/cut/{p}-{w}-t{k}")
open(D + "v23/picks.tsv", "w").write("\n".join(tsv) + "\n")
CW, CH, LEFT, TOP, PAD = 340, 380, 560, 90, 16
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
def page(part, out, paper=(250, 248, 243)):
    im = Image.new("RGB", (LEFT + 4 * CW + PAD, TOP + len(part) * CH + PAD), paper); d = ImageDraw.Draw(im)
    for k, name in enumerate(["воин", "жрец", "волшебник", "варвар"]):
        d.text((LEFT + k * CW + CW // 2, 46), name, fill=(60, 60, 60), font=big, anchor="mm")
    for r, (n, p, w) in enumerate(part):
        y = TOP + r * CH
        d.line((PAD, y, im.width - PAD, y), fill=(215, 210, 200), width=1)
        d.text((PAD, y + 40), f"{n}", fill=(180, 40, 40), font=big)
        d.text((PAD + 70, y + 40), f"{RU[p]}, {'он' if w == 'he' else 'она'}", fill=(40, 40, 40), font=big)
        d.multiline_text((PAD + 70, y + 100), "\n".join(textwrap.wrap(BIO[(p, w)], 34)), fill=(90, 90, 90), font=small, spacing=8)
        for k, trade in enumerate(cut9.TRADES):
            f = Image.open(f"{D}v23/matrix/{n:02d}-{p}-{w}-{trade}.png").convert("RGBA")
            s = min((CW - 30) / f.width, (CH - 30) / f.height); f = f.resize((max(1, int(f.width * s)), max(1, int(f.height * s))), Image.LANCZOS)
            im.paste(f, (LEFT + k * CW + (CW - f.width) // 2, y + CH - 15 - f.height), f)
    im.save(D + out, quality=88); print(out, im.size, os.path.getsize(D + out) // 1024, "KB")
page(rows[:14], "hero-matrix-v23-1.jpg"); page(rows[14:], "hero-matrix-v23-2.jpg")
with zipfile.ZipFile(D + "hero-doodles-v23-matrix.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(D + "v23/matrix")): z.write(D + "v23/matrix/" + f, "hero-doodles-v23/" + f)
    z.write(D + "v23/picks.tsv", "hero-doodles-v23/picks.tsv")
print(len(os.listdir(D + "v23/matrix")), "figures"); print(open(D + "v23/picks.tsv").read())
