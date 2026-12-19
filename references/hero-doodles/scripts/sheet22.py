# Comparison v16-v22 (2026-12-19), for Stas's «Сравнение картинок по промптам начиная с в16»: the tiefling and the orc,
# he and she, one row a prompt version, every sheet on take 1 (one seed a hero), so only the words differ.
# v20 orc-he is take 2: take 1 came back black (has_nsfw_concepts).
import os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageOps
D = os.path.dirname(os.path.abspath(__file__)) + "/"
COLS = [("tiefling", "he", "тифлинг", 17), ("tiefling", "she", "тифлингша", 18), ("orc", "he", "орк", 11), ("orc", "she", "орчиха", 12)]
ROWS = [("v16", "Рост и ширина каждого народа отдельной фразой (Build). Без шуток, кроме венка."),
        ("v17", "Плюс твои четыре фразы «Every absurd detail…» и мой запрет на всё, что не названо."),
        ("v18", "Запрет убран. «Можешь добавить что-то своё»."),
        ("v19", "«Придумай одну вещь сам» уже приказом, со списком."),
        ("v20", "Твой файл слово в слово: герой как человек с позой, твои FRAME, TRADES, STYLE."),
        ("v21", "Склейка: твоя поза в рамке v19. Позы пока только у него, у неё слова v19."),
        ("v22", "Склейка: позы и у неё, тифлингу спокойное лицо, орк «в полный рост», орчихе косы и юбка.")]
S, PAD, LEFT, TOP = 800, 20, 470, 90
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
mid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 30)
im = Image.new("RGB", (LEFT + len(COLS) * (S + PAD) + PAD, TOP + len(ROWS) * (S + PAD) + PAD), "white"); d = ImageDraw.Draw(im)
for k, c in enumerate(COLS):
    d.text((LEFT + k * (S + PAD) + 20, 24), c[2], fill=(60, 60, 60), font=mid)
for r, (v, note) in enumerate(ROWS):
    y = TOP + r * (S + PAD)
    d.text((PAD, y + 10), v, fill=(180, 40, 40), font=big)
    d.multiline_text((PAD, y + 110), "\n".join(textwrap.wrap(note, 24)), fill=(60, 60, 60), font=small, spacing=10)
    for k, (p, w, _, n) in enumerate(COLS):
        raw = (f"{D}v20/{n:02d}-{p}-{w}-v20-klein-t{2 if n == 11 else 1}-raw.png" if v == "v20"
               else f"{D}{v}/{p}-{w}-sheet-refs-{v}-klein-t1-raw.png")
        x = LEFT + k * (S + PAD)
        im.paste(ImageOps.grayscale(Image.open(raw)).convert("RGB").resize((S, S), Image.LANCZOS), (x, y))
        d.rectangle((x, y, x + S - 1, y + S - 1), outline=(210, 210, 210), width=1)
im.save(D + "compare-v16-v22-tiefling-orc.jpg", quality=84); print(im.size, os.path.getsize(D + "compare-v16-v22-tiefling-orc.jpg") // 1024, "KB")
