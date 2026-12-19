# Mock, round 5/6: the book's closing page with a figure where the quill stands, in the dark page's light ink.
# Shows what filled dark glasses do there (a line drawing does not invert; a filled lens turns into a light disc).
from PIL import Image, ImageOps, ImageDraw
D = "/mnt/project-files/assets/generations/hero-doodles-v1/"
shot = Image.open("/mnt/user-data/uploads/37d5fe25-image.png").convert("RGB")
bg = shot.getpixel((100, 600))
reg = shot.crop((0, 400, shot.width, 900)); m = ImageOps.grayscale(reg).point(lambda v: 255 if v > 90 else 0)
bx = m.getbbox(); quill = (bx[0], bx[1] + 400, bx[2], bx[3] + 400)
ink = (239, 236, 228)
def page(doodle, height):
    p = shot.copy(); d = ImageDraw.Draw(p)
    d.rectangle((quill[0] - 10, quill[1] - 10, quill[2] + 10, quill[3] + 10), fill=bg)
    im = Image.open(doodle).convert("RGB")
    a = ImageOps.invert(ImageOps.grayscale(im))
    w = im.width * height // im.height
    a = a.resize((w, height), Image.LANCZOS)
    cx = (quill[0] + quill[2]) // 2; bottom = quill[3] + 20
    p.paste(Image.new("RGB", (w, height), ink), (cx - w // 2, bottom - height), a)
    return p
outs = [page(D + f, 430) for f in ["kobold-she-glasses-v6-wizard.png", "gnome-he-glasses-v6-wizard.png",
                                   "satyr-she-v6-wizard.png", "elf-she-v5-wizard.png"]]
h = 1500
sheet = Image.new("RGB", (len(outs) * 1290 + 60 * (len(outs) - 1), h), (40, 40, 40))
for i, p in enumerate(outs):
    sheet.paste(p.crop((0, 300, 1290, 300 + h)), (i * (1290 + 60), 0))
sheet = sheet.resize((sheet.width // 2, sheet.height // 2), Image.LANCZOS)
sheet.save(D + "mock-closing-page-v5.jpg", quality=90)
print(sheet.size)
