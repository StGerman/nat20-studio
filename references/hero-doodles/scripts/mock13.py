# Mock, sample v13: five of the new figures as drawn (nothing pushed by code) on the dark closing page beside the quill,
# and the same five on light paper under it, at the size the page shows them.
from PIL import Image, ImageOps, ImageDraw, ImageFont
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
shot = Image.open("/mnt/user-data/uploads/37d5fe25-image.png").convert("RGB")
bg = shot.getpixel((100, 600))
reg = shot.crop((0, 400, shot.width, 900)); m = ImageOps.grayscale(reg).point(lambda v: 255 if v > 90 else 0)
bx = m.getbbox(); quill = (bx[0], bx[1] + 400, bx[2], bx[3] + 400)
INK, PAPER, DARK = (239, 236, 228), (244, 240, 230), (28, 28, 32)
def page(doodle, height):
    p = shot.copy()
    if doodle is None:
        return p
    ImageDraw.Draw(p).rectangle((quill[0] - 10, quill[1] - 10, quill[2] + 10, quill[3] + 10), fill=bg)
    a = Image.open(doodle).getchannel("A"); w = a.width * height // a.height; a = a.resize((w, height), Image.LANCZOS)
    cx = (quill[0] + quill[2]) // 2; bottom = quill[3] + 20
    p.paste(Image.new("RGB", (w, height), INK), (cx - w // 2, bottom - height), a)
    return p
COLS = [("the quill", None), ("106 elf, barbarian", "106-elf-he-barbarian"), ("104 orc, wizard", "104-orc-he-wizard"),
        ("108 dwarf, fighter", "108-dwarf-he-fighter"), ("110 tiefling, cleric", "110-tiefling-he-cleric"), ("107 elf, cleric", "107-elf-he-cleric")]
W, GAP, h, LIGHT = 1290, 60, 1150, 620
sheet = Image.new("RGB", (len(COLS) * W + GAP * (len(COLS) - 1), h + 110 + LIGHT), (40, 40, 40))
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 64); dr = ImageDraw.Draw(sheet)
for i, (cap, file) in enumerate(COLS):
    x = i * (W + GAP)
    sheet.paste(page(D + "v13/cut/" + file + ".png" if file else None, 430).crop((0, 330, W, 330 + h)), (x, 110))
    dr.text((x + 40, 20), cap, fill=(230, 230, 230), font=f)
    dr.rectangle((x, h + 130, x + W, h + 110 + LIGHT), fill=PAPER)
    if file:
        a = Image.open(D + "v13/cut/" + file + ".png").getchannel("A"); w = a.width * 430 // a.height; a = a.resize((w, 430), Image.LANCZOS)
        sheet.paste(Image.new("RGB", (w, 430), DARK), (x + W // 2 - w // 2, h + 130 + (LIGHT - 20 - 430) // 2), a)
sheet = sheet.resize((sheet.width // 3, sheet.height // 3), Image.LANCZOS)
sheet.save(D + "mock-closing-page-v13.jpg", quality=90); print(sheet.size)
