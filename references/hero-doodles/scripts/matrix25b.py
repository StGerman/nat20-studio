# Matrix v25 with second rows (2026-12-19, Stas 19:14Z «Если что-то сгенерировалось добавь в матрицу»):
# matrix25.py's picks stay as each hero's first row (v25/matrix/); the v25 sheets of old heroes that were drawn before
# his «старых не надо перерисовывать» (v25/not-asked/) go in as a second row, one take a hero, cut into v25/matrix-new/.
# usage: python3 -I matrix25b.py [work dir]   writes v25/matrix-new/, v25/picks-new.tsv, hero-matrix-v25-1..3.jpg, hero-doodles-v25-matrix.zip
import os, re, shutil, sys, textwrap, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import cut9
D = cut9.D
W = (sys.argv[1].rstrip("/") + "/") if len(sys.argv) > 1 else D + "v25/matrix-new/"   # cut on local disk, the mount is slow
ORDER = ["human", "halfling", "dwarf", "gnome", "elf", "orc", "goliath", "dragonborn", "tiefling", "satyr", "goblin", "hobgoblin", "kobold"]
RU = dict(zip(ORDER, ["человек", "полурослик", "дварф", "гном", "эльф", "орк", "голиаф", "драконорождённый", "тифлинг", "сатир", "гоблин", "хобгоблин", "кобольд"]))
REDRAWN = {("elf", "he"), ("elf", "she"), ("goblin", "he"), ("goblin", "she"), ("satyr", "she"), ("tiefling", "she"), ("dragonborn", "she"), ("kobold", "he")}
# the thread's pick of a take among the not-asked v25 sheets (hobgoblins have none)
NEW = {("human", "he"): 1, ("human", "she"): 1, ("halfling", "he"): 1, ("halfling", "she"): 1, ("dwarf", "he"): 1, ("dwarf", "she"): 1,
       ("gnome", "he"): 1, ("gnome", "she"): 3, ("orc", "he"): 2, ("orc", "she"): 1, ("goliath", "he"): 1, ("goliath", "she"): 2,
       ("dragonborn", "he"): 1, ("tiefling", "he"): 1, ("satyr", "he"): 1, ("kobold", "she"): 1}
s3 = open(D + "hero-doodles-prompts-v20-stas.md").read().split("\n## 3. ")[1].split("\n## 4. ")[0]
BIO = {(p.lower(), w): b for n, p, w, b in re.findall(r"### (\d+)\. (\w+), (he|she)\n\n\*\*(.*?)\*\*", s3)}
os.makedirs(W, exist_ok=True); os.makedirs(D + "v25/matrix-new", exist_ok=True)
rows = []; tsv = ["number\tpeople\twho\ttake\tsheet\tclean cut"]
for i, p in enumerate(ORDER):
    for j, w in enumerate(("he", "she")):
        n = 2 * i + j + 1; rows.append((n, p, w, "old"))
        if (p, w) in NEW:
            t = NEW[(p, w)]; src = f"{D}v25/not-asked/{p}-{w}-sheet-refs-v25-klein-t{t}-raw.png"; pre = f"{W}{n:02d}-{p}-{w}"
            if not all(os.path.exists(f"{pre}-{tr}.png") for tr in cut9.TRADES):
                loc = W + "raw-" + os.path.basename(src); shutil.copy(src, loc); ok = cut9.cut(loc, pre); os.remove(loc)
            else: ok = "kept"
            tsv.append(f"{n}\t{p}\t{w}\t{t}\t{os.path.basename(src)}\t{ok}"); rows.append((n, p, w, "new")); print(n, p, w, ok, flush=True)
if W != D + "v25/matrix-new/":
    for f in sorted(os.listdir(W)):
        if f.endswith(".png") and not f.startswith("raw-"): shutil.copy(W + f, D + "v25/matrix-new/" + f)
open(D + "v25/picks-new.tsv", "w").write("\n".join(tsv) + "\n")
CW, CH, LEFT, TOP, PAD = 340, 380, 560, 90, 16
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
tag = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
def page(part, out, paper=(250, 248, 243)):
    im = Image.new("RGB", (LEFT + 4 * CW + PAD, TOP + len(part) * CH + PAD), paper); d = ImageDraw.Draw(im)
    for k, name in enumerate(["воин", "жрец", "волшебник", "варвар"]):
        d.text((LEFT + k * CW + CW // 2, 46), name, fill=(60, 60, 60), font=big, anchor="mm")
    for r, (n, p, w, kind) in enumerate(part):
        y = TOP + r * CH
        if kind == "new":
            d.rectangle((0, y, im.width, y + CH), fill=(240, 244, 236))
            d.text((PAD + 70, y + 40), f"{n}б", fill=(40, 110, 60), font=big)
            d.multiline_text((PAD + 70, y + 100), "новый лист тех же слов:\nварвар без рванины", fill=(40, 110, 60), font=small, spacing=8)
        else:
            d.line((PAD, y, im.width - PAD, y), fill=(215, 210, 200), width=1)
            d.text((PAD, y + 40), f"{n}", fill=(180, 40, 40), font=big)
            d.text((PAD + 70, y + 40), f"{RU[p]}, {'он' if w == 'he' else 'она'}", fill=(40, 40, 40), font=big)
            d.multiline_text((PAD + 70, y + 100), "\n".join(textwrap.wrap(BIO[(p, w)], 34)), fill=(90, 90, 90), font=small, spacing=8)
            if (p, w) in REDRAWN: d.text((PAD + 70, y + CH - 50), "перерисован по правкам", fill=(180, 40, 40), font=tag)
            elif (p, w) in NEW: d.text((PAD + 70, y + CH - 50), "прежний лист", fill=(130, 130, 130), font=tag)
        sub = "matrix-new" if kind == "new" else "matrix"
        for k, trade in enumerate(cut9.TRADES):
            f = Image.open(f"{D}v25/{sub}/{n:02d}-{p}-{w}-{trade}.png").convert("RGBA")
            s = min((CW - 30) / f.width, (CH - 30) / f.height); f = f.resize((max(1, int(f.width * s)), max(1, int(f.height * s))), Image.LANCZOS)
            im.paste(f, (LEFT + k * CW + (CW - f.width) // 2, y + CH - 15 - f.height), f)
    im.save(D + out, quality=88); print(out, im.size, os.path.getsize(D + out) // 1024, "KB", flush=True)
cutn = lambda a, b: [r for r in rows if a <= r[0] <= b]
page(cutn(1, 8), "hero-matrix-v25-1.jpg"); page(cutn(9, 16), "hero-matrix-v25-2.jpg"); page(cutn(17, 26), "hero-matrix-v25-3.jpg")
with zipfile.ZipFile(D + "hero-doodles-v25-matrix.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for sub in ("matrix", "matrix-new"):
        for f in sorted(os.listdir(D + "v25/" + sub)): z.write(f"{D}v25/{sub}/{f}", f"hero-doodles-v25/{sub}/{f}")
    z.write(D + "v25/picks.tsv", "hero-doodles-v25/picks.tsv"); z.write(D + "v25/picks-new.tsv", "hero-doodles-v25/picks-new.tsv")
print(len(os.listdir(D + "v25/matrix")), "+", len(os.listdir(D + "v25/matrix-new")), "figures")
