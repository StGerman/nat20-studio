# Contact sheets of round 9 (2026-12-19): all 13 peoples, he and she, on FLUX.3 Klein, 2-3 takes a slot.
# One row per people: his takes, then hers. A star marks the thread's own pick; Stas picks.
# Shown in grey: Klein put brown on two sheets' corks (tiefling), and the page prints one ink anyway.
from PIL import Image, ImageDraw, ImageFont, ImageOps
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
# people: (his takes, her takes), the first of each is the starred one
PICKS = [
    ("human", [4, 2, 3], [4, 3]), ("halfling", [1, 3], [1, 3, 2]), ("dwarf", [6, 5, 2], [5, 1, 2]), ("gnome", [1, 2, 3], [1, 3, 2]),
    ("elf", [4, 3], [3, 4, 2]), ("orc", [3, 2], [1, 2]), ("goliath", [2, 1, 3], [1, 2]),
    ("dragonborn", [3, 1, 2], [2, 1, 3]), ("tiefling", [2, 1, 3], [1, 2]), ("satyr", [3, 1, 2], [2, 1, 3]),
    ("goblin", [4, 2, 3], [1, 2, 3]), ("hobgoblin", [3, 1, 2], [2, 1, 3]), ("kobold", [1, 2, 3], [5, 6, 1]),
]
def raw(people, who, take):
    return f"{D}v9/{people}-{who}-sheet-refs-v9-klein-t{take}-raw.png"
S, PAD, CAP = 640, 20, 60
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
n = 33
table = []
for part, rows in enumerate([PICKS[0:4], PICKS[4:7], PICKS[7:10], PICKS[10:13]], 1):
    im = Image.new("RGB", (6 * (S + PAD) + PAD, len(rows) * (S + CAP + PAD) + PAD), (255, 255, 255))
    d = ImageDraw.Draw(im)
    for r, (people, he, she) in enumerate(rows):
        for who, takes, c0 in (("he", he, 0), ("she", she, 3)):
            for c, t in enumerate(takes):
                x, y = PAD + (c0 + c) * (S + PAD), PAD + r * (S + CAP + PAD)
                star = c == 0
                d.text((x, y + 4), str(n), fill=(180, 40, 40), font=big)
                d.text((x + 110, y + 16), f"{people}, {who}" + ("   \u2605 my pick" if star else ""), fill=(60, 60, 60), font=small)
                g = ImageOps.grayscale(Image.open(raw(people, who, t))).convert("RGB").resize((S, S), Image.LANCZOS)
                im.paste(g, (x, y + CAP))
                d.rectangle((x, y + CAP, x + S - 1, y + CAP + S - 1), outline=(180, 40, 40) if star else (210, 210, 210), width=4 if star else 1)
                table.append((n, people, who, t, star)); n += 1
    im.save(f"{D}sample-sheet-v9-{part}.jpg", quality=86); print(part, im.size)
with open(D + "v9/numbers.tsv", "w") as f:
    f.write("number\tpeople\twho\ttake\tstar\n")
    for row in table:
        f.write("\t".join(str(v) for v in row) + "\n")
print(n - 1)
