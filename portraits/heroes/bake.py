"""Bakes the hero doodles for the page: every figure in the page's pencil, light and dark, 396 px high.

    python3 -I bake.py <figures dir> <out dir>

A figure is a transparent PNG in one ink, its alpha the pencil's weight (cut9.py). The page tints nothing
(as the chapter drawings, tools/mapgen/chapter.ts), so each is written twice: `light/<name>.webp` in the
light page's `ink-2` and `dark/<name>.webp` in the dark page's. On the dark page a filled shape would glow,
so for the figures named in DARK_FILLS the big filled shapes (dark lenses) are turned inside out there: the
fill is left to the page, the rim and the glint are drawn.

It also cuts every figure's head and shoulders into `head/<name>.webp`, the picture in the middle of the
table's round code (nat20-app): a circle of the figure, HEAD px across, in the code's own ink, which is the
same on both pages because a code is always dark on light. Where each head is stands in heads.tsv: the
circle's centre and radius in pixels of the 396 px figure. A figure without a row there stops the bake.
"""
import csv, os, shutil, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter

HEIGHT = 396                       # the tallest the page draws one (132 pt) at the phone's 3x
INK = {"light": (0x47, 0x50, 0x5F), "dark": (0xB4, 0xBA, 0xC6)}   # nat20-app Theme.xcassets `ink-2`
DARK_FILLS = ("kobold-he-", "kobold-she-")
HEAD = 320                         # the code's middle is 84 pt on the Mac; the rest is for a bigger picture of it
HEAD_INK = (0x13, 0x18, 0x20)      # nat20-app's code ink
OWN = {"bren": "human-he-fighter"} # a character whose card names no pronouns: the figure their portrait shows


def fills(alpha):
    """The inside of the big filled shapes, less a rim: closed over thin glints, then cut back."""
    solid = alpha.point(lambda a: 255 if a >= 150 else 0)
    closed = solid.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    core = closed.filter(ImageFilter.MinFilter(21))
    return core.filter(ImageFilter.MaxFilter(15))


def circles():
    """Where each figure's head is: its circle's centre and radius, in pixels of the baked figure."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "heads.tsv")) as table:
        return {row["figure"]: tuple(int(row[k]) for k in "xyr") for row in csv.DictReader(table, delimiter="\t")}


def head(alpha, circle):
    """The figure's head and shoulders in a circle, cut from the full-size figure."""
    x, y, r = (v * alpha.height / HEIGHT for v in circle)
    alpha = alpha.point(lambda a: min(255, round(a * 1.25)))    # firmer: the code's own dots are solid ink
    cut = alpha.transform((HEAD, HEAD), Image.AFFINE, (2 * r / HEAD, 0, x - r, 0, 2 * r / HEAD, y - r), Image.BICUBIC)
    round4 = Image.new("L", (HEAD * 4, HEAD * 4), 0)
    ImageDraw.Draw(round4).ellipse((0, 0, HEAD * 4 - 1, HEAD * 4 - 1), fill=255)
    cut = ImageChops.multiply(cut, round4.resize((HEAD, HEAD), Image.LANCZOS))
    return Image.merge("RGBA", [Image.new("L", cut.size, c) for c in HEAD_INK] + [cut])


def bake(src, out):
    heads = circles()
    os.makedirs(os.path.join(out, "head"), exist_ok=True)
    for name in sorted(os.listdir(src)):
        if not name.endswith(".png"):
            continue
        stem = name[:-4].split("-", 1)[1] if name[:2].isdigit() else name[:-4]
        alpha = Image.open(os.path.join(src, name)).convert("RGBA").getchannel("A")
        head(alpha, heads[stem]).save(os.path.join(out, "head", stem + ".webp"), quality=88, method=4, exact=True)
        for theme, ink in INK.items():
            a = alpha
            if theme == "dark" and stem.startswith(DARK_FILLS):
                inside = fills(alpha)
                a = Image.composite(ImageChops.invert(alpha), alpha, inside)
            w = max(1, round(a.width * HEIGHT / a.height))
            small = a.resize((w, HEIGHT), Image.LANCZOS)
            im = Image.merge("RGBA", [Image.new("L", small.size, c) for c in ink] + [small])
            os.makedirs(os.path.join(out, theme), exist_ok=True)
            im.save(os.path.join(out, theme, stem + ".webp"), quality=88, method=4, exact=True)
    for who, stem in OWN.items():
        shutil.copyfile(os.path.join(out, "head", stem + ".webp"), os.path.join(out, "head", who + ".webp"))


if __name__ == "__main__":
    bake(sys.argv[1], sys.argv[2])
