# Mock, round 9: six of the batch's figures as drawn (nothing pushed by code) on the dark closing page, beside the quill.
from PIL import Image, ImageOps, ImageDraw, ImageFilter, ImageFont
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
shot = Image.open("/mnt/user-data/uploads/37d5fe25-image.png").convert("RGB")
bg = shot.getpixel((100, 600))
reg = shot.crop((0, 400, shot.width, 900)); m = ImageOps.grayscale(reg).point(lambda v: 255 if v > 90 else 0)
bx = m.getbbox(); quill = (bx[0], bx[1] + 400, bx[2], bx[3] + 400)
ink = (239, 236, 228)
def page(doodle, height, boost):
    p = shot.copy()
    if doodle is None:
        return p
    d = ImageDraw.Draw(p)
    d.rectangle((quill[0] - 10, quill[1] - 10, quill[2] + 10, quill[3] + 10), fill=bg)
    a = ImageOps.invert(ImageOps.grayscale(Image.open(doodle).convert("RGB")))
    if boost:
        a = a.point(lambda v: max(0, min(255, int((v - 18) * 3.2)))).filter(ImageFilter.MaxFilter(3))
    w = a.width * height // a.height
    a = a.resize((w, height), Image.LANCZOS)
    cx = (quill[0] + quill[2]) // 2; bottom = quill[3] + 20
    p.paste(Image.new("RGB", (w, height), ink), (cx - w // 2, bottom - height), a)
    return p
COLS = [("the quill", None, False), ("101 kobold, she", "v9/mock-cuts/kobold-she-t5-fighter.png", False), ("43 dwarf, he", "v9/mock-cuts/dwarf-he-t6-barbarian.png", False), ("40 halfling, she", "v9/mock-cuts/halfling-she-t1-cleric.png", False), ("64 goliath, he", "v9/mock-cuts/goliath-he-t2-wizard.png", False), ("83 satyr, she", "v9/mock-cuts/satyr-she-t2-fighter.png", False), ("33 human, he", "v9/mock-cuts/human-he-t4-wizard.png", False)]
h = 1150
sheet = Image.new("RGB", (len(COLS) * 1290 + 60 * (len(COLS) - 1), h + 110), (40, 40, 40))
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 64)
dr = ImageDraw.Draw(sheet)
for i, (cap, file, boost) in enumerate(COLS):
    x = i * (1290 + 60)
    sheet.paste(page(D + file if file else None, 430, boost).crop((0, 330, 1290, 330 + h)), (x, 110))
    dr.text((x + 40, 20), cap, fill=(230, 230, 230), font=f)
sheet = sheet.resize((sheet.width // 3, sheet.height // 3), Image.LANCZOS)
sheet.save(D + "mock-closing-page-v9.jpg", quality=90)
print(sheet.size)
