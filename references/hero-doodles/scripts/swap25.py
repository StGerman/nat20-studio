# v25, Stas 19:07Z: «рванину в которую ты их одел не используется, вариант где они голые по пояс были лучше». For a hero
# whose picked sheet stays, only the barbarian is redrawn: the picked sheet itself goes to Klein's edit as the one image,
# with an order to change the bottom-right figure's clothes and nothing else. Only that figure is cut from the result.
# usage: [TAKE=n] python3 -I swap25.py <out dir> <people>-<he|she> ...     (reads v23/picks.tsv for the picked sheet)
import base64, io, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + "/"
OUT, K, TAKE = sys.argv[1], os.environ["FAL_API_KEY"], os.environ.get("TAKE", "1")
PICK = {}
for line in open(D + "v23/picks.tsv").read().splitlines()[1:]:
    n, p, w, t, f, ok = line.split("\t"); v = "v21" if t == "v21" else t.split(":")[0] if ":" in t else "v23"
    PICK[f"{p}-{w}"] = (int(n), f"{D}{v}/{f}")
HE = ("he is now bare to the waist: bare chest, bare belly and bare arms, wearing only a neat hide kilt to the knee on a "
      "broad leather belt, the hem cut straight, and his boots or bare feet as before. No tunic, no shirt, no rags")
SHE = ("she now wears a short sleeveless fur top and a neat hide skirt to the knee on a broad leather belt, her shoulders, "
       "arms and waist bare, the hems cut straight, and her boots or bare feet as before. No ragged dress, no rags")
def prompt(who):
    return ("This is a sheet of four small pencil sketches of one hero. Keep the whole sheet exactly as it is: the same "
            "four figures in the same places and at the same size, the same faces, the same pencil line and hatching, the "
            "same white paper. Change one thing only, the clothes of the bottom-right figure, the one with the greataxe: "
            + (HE if who == "he" else SHE) + ". The bottom-right figure keeps its own head, face, hair, horns, ears, tail "
            "and everything it wears on the head, its build, its stance and its axe, held as it is. The other three figures "
            "are not touched. Same rough dark pencil hand, no colour, no text, pure white background.")
def uri(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
def run(job):
    n, src = PICK[job]; who = job.split("-")[1]; stem = f"{n:02d}-{job}-swap-v25-t{TAKE}"; pr = prompt(who)
    open(os.path.join(OUT, stem + "-prompt.txt"), "w").write(pr + "\n")
    body = {"prompt": pr, "image_urls": [uri(Image.open(src).convert("RGB"))], "output_format": "png",
            "seed": 1000 * int(TAKE) + sum(map(ord, job)) % 997, "image_size": {"width": 2048, "height": 2048},
            "enable_prompt_expansion": False}
    r = urllib.request.Request("https://fal.run/blackforestlabs/flux-3/klein/edit-image", data=json.dumps(body).encode(),
                               headers={"Authorization": "Key " + K, "Content-Type": "application/json"})
    t = time.time()
    try:
        out = json.load(urllib.request.urlopen(r, timeout=600))
    except urllib.error.HTTPError as e:
        return job, e.code, e.read().decode()[:300]
    urllib.request.urlretrieve(out["images"][0]["url"], os.path.join(OUT, stem + "-raw.png"))
    open(os.path.join(OUT, stem + "-response.json"), "w").write(json.dumps({k: v for k, v in out.items() if k != "images"}))
    return job, round(time.time() - t, 1), out.get("has_nsfw_concepts")
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(run, sys.argv[2:]): print(r, flush=True)
