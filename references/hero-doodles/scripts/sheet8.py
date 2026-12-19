# Contact sheet of round 8 (2026-12-19): the new hand (dark line, hatching, grim) on three models.
from PIL import Image, ImageDraw, ImageFont
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
K = "-sheet-refs-v8-klein-raw.png"
ROWS = [
    ("6", "the pick (FLUX 3, old hand)", "kobold-she-kerchief-sheet-refs-v4-raw.png"),
    ("18", "Klein: dwarf, he", "dwarf-he" + K), ("19", "Klein: dwarf, she", "dwarf-she" + K),
    ("20", "Klein: dwarf, he + glasses", "dwarf-he-glasses" + K), ("21", "Klein: dwarf, she + glasses", "dwarf-she-glasses" + K),
    ("22", "Klein: gnome, he", "gnome-he" + K), ("23", "Klein: gnome, she", "gnome-she" + K),
    ("24", "Klein: gnome, she + glasses", "gnome-she-glasses" + K), ("25", "Klein: kobold, she", "kobold-she" + K),
    ("26", "Klein: kobold, she + glasses", "kobold-she-glasses" + K), ("27", "Klein: satyr, she", "satyr-she" + K),
    ("28", "Klein: elf, he", "elf-he" + K),
    ("29", "FLUX 3: dwarf, he", "dwarf-he-sheet-refs-v8-raw.png"),
    ("30", "FLUX 3: dwarf, she + glasses", "dwarf-she-glasses-sheet-refs-v8-raw.png"),
    ("31", "Nano Banana 3: dwarf, he", "dwarf-he-sheet-refs-v8-nb3-raw.png"),
    ("32", "Nano Banana 3: dwarf, she + glasses", "dwarf-she-glasses-sheet-refs-v8-nb3-raw.png"),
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
im.save(D + "sample-sheet-v8.jpg", quality=88)
print(im.size)
