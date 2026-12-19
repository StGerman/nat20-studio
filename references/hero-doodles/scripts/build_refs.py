# The reference set for nat20-studio (2026-12-19, Stas 20:09Z «Собери теперь все… результаты в архив и сохрани это в студии
# как референсы»): every generated sheet of every round as a JPEG 1280 px wide with its prompt beside it, the numbered
# contact sheets, the prompts files, the scripts, the working log, and the picked heroes cut into figures (PNG, full size).
# Left out: the 2K PNG originals (2.3 GB, they stay in this folder), cut figures of other rounds, response.json, zips.
# (The pasted jokes review was left out at first, its author unnamed; Stas 20:19Z «Автор я», so it is in.)
# usage: python3 -I build_refs.py <out dir>      e.g. <nat20-studio>/references/hero-doodles
#        ORIGINALS=1 (or a round's name) also copies the 2K PNG originals into <out>/originals/<round>/ (Git LFS there)
import json, os, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + "/"; OUT = sys.argv[1].rstrip("/") + "/"
def conv(job):
    src, dst = job
    if os.path.exists(dst): return 0
    im = Image.open(src)
    if im.mode in ("RGBA", "LA"):
        bg = Image.new("RGB", im.size, "white"); bg.paste(im.convert("RGBA"), (0, 0), im.convert("RGBA")); im = bg
    im = im.convert("RGB")
    if im.width > 1280: im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
    lo, hi = im.convert("HSV").getchannel("S").getextrema()
    if hi < 40: im = im.convert("L")            # a pencil sheet: grey is enough
    im.save(dst, "JPEG", quality=82, optimize=True); return os.path.getsize(dst)
def main():
    jobs = []; n = {"sheets": 0, "prompts": 0}
    for r, dirs, fs in os.walk(D):
        rel = os.path.relpath(r, D); parts = rel.split(os.sep)
        if "__pycache__" in parts or "cut" in parts or "mock-cuts" in parts or any(p.startswith("matrix") for p in parts): continue
        rnd = "early" if rel == "." else rel
        for f in sorted(fs):
            if f.endswith("-raw.png"):
                os.makedirs(OUT + "rounds/" + rnd, exist_ok=True)
                jobs.append((os.path.join(r, f), f"{OUT}rounds/{rnd}/{f[:-8]}.jpg")); n["sheets"] += 1
                if os.environ.get("ORIGINALS", "") in ("1", rnd.split(os.sep)[0]):   # the 2K PNG itself, for Git LFS (Stas 20:20Z)
                    os.makedirs(OUT + "originals/" + rnd, exist_ok=True)
                    if not os.path.exists(f"{OUT}originals/{rnd}/{f[:-8]}.png"): shutil.copy(os.path.join(r, f), f"{OUT}originals/{rnd}/{f[:-8]}.png")
            elif f.endswith("-prompt.txt") or (f.endswith(".tsv") and rel != "."):
                os.makedirs(OUT + "rounds/" + rnd, exist_ok=True); shutil.copy(os.path.join(r, f), f"{OUT}rounds/{rnd}/{f}"); n["prompts"] += 1
    seeds = {}   # the seed the model reports for each sheet (response.json itself is left out)
    for r, dirs, fs in os.walk(D):
        rel = os.path.relpath(r, D); rnd = "early" if rel == "." else rel
        for f in sorted(fs):
            if f.endswith("-response.json") and os.path.isdir(OUT + "rounds/" + rnd):
                try: seeds.setdefault(rnd, []).append(f"{f[:-14]}\t{json.load(open(os.path.join(r, f))).get('seed', '')}")
                except ValueError: pass
    for rnd, rows in seeds.items(): open(f"{OUT}rounds/{rnd}/seeds.tsv", "w").write("sheet\tseed\n" + "\n".join(rows) + "\n")
    with ProcessPoolExecutor(4) as ex: size = sum(ex.map(conv, jobs, chunksize=8))
    print(n, "sheets MB", size >> 20, flush=True)
    for sub, pat in (("contact-sheets", lambda f: f.endswith(".jpg")),
                     ("prompts", lambda f: f.endswith(".md") and f not in ("README.md",)),
                     ("scripts", lambda f: f.endswith(".py"))):
        os.makedirs(OUT + sub, exist_ok=True)
        for f in sorted(os.listdir(D)):
            if os.path.isfile(D + f) and pat(f): shutil.copy(D + f, OUT + sub + "/" + f)
        print(sub, len(os.listdir(OUT + sub)))
    shutil.copy(D + "README.md", OUT + "LOG.md")
    for sub, src, tsv in (("picked", "v25/matrix", "v25/picks.tsv"), ("picked-new-sheet", "v25/matrix-new", "v25/picks-new.tsv")):
        os.makedirs(OUT + sub, exist_ok=True)
        for f in sorted(os.listdir(D + src)):
            if f.endswith(".png"): shutil.copy(f"{D}{src}/{f}", f"{OUT}{sub}/{f}")
        shutil.copy(D + tsv, OUT + sub + "/picks.tsv"); print(sub, len(os.listdir(OUT + sub)))
if __name__ == "__main__": main()
