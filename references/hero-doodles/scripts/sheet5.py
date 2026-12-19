# Contact sheet of round 5/6: the old pick (6) beside the new sheets, numbered on from the v4 sheet's 5, 6, 7.
import sys
from PIL import Image, ImageDraw, ImageFont
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
ROWS = [
    ("6", "kobold, she: headscarf (the pick)", "kobold-she-kerchief-sheet-refs-v4-raw.png"),
    ("8", "kobold, he + dark glasses", "kobold-he-glasses-sheet-refs-v5-raw.png"),
    ("9", "kobold, she + dark glasses", "kobold-she-glasses-sheet-refs-v6-raw.png"),
    ("10", "gnome, he", "gnome-he-sheet-refs-v5-raw.png"),
    ("11", "gnome, she", "gnome-she-sheet-refs-v5-raw.png"),
    ("12", "gnome, he + dark glasses", "gnome-he-glasses-sheet-refs-v6-raw.png"),
    ("13", "gnome, she + dark glasses", "gnome-she-glasses-sheet-refs-v6-raw.png"),
    ("14", "satyr, he", "satyr-he-sheet-refs-v6-raw.png"),
    ("15", "satyr, she", "satyr-she-sheet-refs-v6-raw.png"),
    ("16", "elf, he", "elf-he-sheet-refs-v5-raw.png"),
    ("17", "elf, she", "elf-she-sheet-refs-v5-raw.png"),
]
S, PAD, CAP, COLS = 760, 24, 64, 4
rows = -(-len(ROWS) // COLS)
im = Image.new("RGB", (COLS * (S + PAD) + PAD, rows * (S + CAP + PAD) + PAD), (255, 255, 255))
d = ImageDraw.Draw(im)
big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
for i, (n, cap, f) in enumerate(ROWS):
    x, y = PAD + (i % COLS) * (S + PAD), PAD + (i // COLS) * (S + CAP + PAD)
    d.text((x, y + 6), n, fill=(180, 40, 40), font=big)
    d.text((x + 80, y + 18), cap, fill=(60, 60, 60), font=small)
    im.paste(Image.open(D + f).convert("RGB").resize((S, S), Image.LANCZOS), (x, y + CAP))
    d.rectangle((x, y + CAP, x + S - 1, y + CAP + S - 1), outline=(210, 210, 210))
im.save(D + "sample-sheet-v5.jpg", quality=88)
print(im.size)
