# Runs prompts written out whole in a Markdown file (Stas's hero-doodles-prompts-v20-stas.md, 2026-12-19 16:26Z: the
# file's section 4, one ```text block per hero) through the same call as round5.py: FLUX.3 Klein edit, 2048x2048,
# prompt expansion off, a blank sheet and the two map doodles as images, the same seed rule.
# usage: [TAKE=n] python3 -I run20.py <prompts.md> <out dir> <number> ...     number = the hero's number in the file
import base64, io, json, os, re, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
MD, OUT, K, TAKE = sys.argv[1], sys.argv[2], os.environ["FAL_API_KEY"], os.environ.get("TAKE", "1")
MAP = "/mnt/project-files/worlds/wend/mapgen/out/doodles/"; REFS = ["d_ring_hands-raw.png", "d_halfway_bed-raw.png"]
part = open(MD).read().split("\n## 4. ")[1]
HERO = {n: (p.lower(), w, text) for n, p, w, text in re.findall(r"### (\d+)\. (\w+), (he|she)\n\n```text\n(.*?)\n```", part, re.S)}
def uri(im):
    b = io.BytesIO(); im.save(b, "PNG"); return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
def run(n):
    p, w, prompt = HERO[n]; job = f"{p}-{w}"; stem = f"{int(n):02d}-{job}-v20-klein-t{TAKE}"
    open(os.path.join(OUT, stem + "-prompt.txt"), "w").write(prompt + "\n")
    images = [uri(Image.new("RGB", (1024, 1024), "white"))] + [uri(Image.open(MAP + f).convert("RGB").resize((1024, 1024))) for f in REFS]
    body = {"prompt": prompt, "image_urls": images, "output_format": "png", "seed": 1000 * int(TAKE) + sum(map(ord, job)) % 997,
            "image_size": {"width": 2048, "height": 2048}, "enable_prompt_expansion": False}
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
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(run, sys.argv[3:]):
            print(r, flush=True)
