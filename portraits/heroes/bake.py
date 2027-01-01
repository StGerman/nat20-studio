"""Bakes the hero doodles for the page: every figure in the page's pencil, light and dark, 396 px high.

    python3 -I bake.py <figures dir> <out dir>

Every hero is drawn at one stature, STATURE px from crown to sole, with the soles on the picture's lower edge: a
raised sword or branch goes into the room above and never makes its hero smaller. `sizes.tsv` says how tall each
hero is drawn in the figure (references/hero-doodles/scripts/size35.py measures it).

A figure is a transparent PNG in one ink, its alpha the pencil's weight (cut9.py). The page tints nothing
(as the chapter drawings, tools/mapgen/chapter.ts), so each is written twice: `light/<name>.webp` in the
light page's `ink-2` and `dark/<name>.webp` in the dark page's. On the dark page a filled shape would glow,
so for the figures named in DARK_FILLS the big filled shapes (dark lenses) are turned inside out there: the
fill is left to the page, the rim and the glint are drawn.
"""
import csv, os, shutil, sys
from PIL import Image, ImageChops, ImageFilter

HEIGHT = 396                       # the tallest the page draws one (132 pt) at the phone's 3x
STATURE = 322                      # the tallest thing raised over a head still fits above it
SIDE = 6                           # white left and right of the ink
INK = {"light": (0x47, 0x50, 0x5F), "dark": (0xB4, 0xBA, 0xC6)}   # nat20-app Theme.xcassets `ink-2`
DARK_FILLS = ("kobold-he-", "kobold-she-")
OWN = {"bren": "human-he-fighter"} # a character with a figure by their own name (Bren's card named no pronouns then): the one their portrait shows


def fills(alpha):
    """The inside of the big filled shapes, less a rim: closed over thin glints, then cut back."""
    solid = alpha.point(lambda a: 255 if a >= 150 else 0)
    closed = solid.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    core = closed.filter(ImageFilter.MinFilter(21))
    return core.filter(ImageFilter.MaxFilter(15))


def bake(src, out):
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sizes.tsv")) as f:
        drawn = {row["figure"]: int(row["stature"]) for row in csv.DictReader(f, delimiter="\t")}
    for name in sorted(os.listdir(src)):
        if not name.endswith(".png"):
            continue
        stem = name[:-4].split("-", 1)[1] if name[:2].isdigit() else name[:-4]
        alpha = Image.open(os.path.join(src, name)).convert("RGBA").getchannel("A")
        box = alpha.point(lambda v: 255 * (v > 40)).getbbox()
        scale = STATURE / drawn[stem]
        size = max(1, round((box[2] - box[0]) * scale)), max(1, round((box[3] - box[1]) * scale))
        assert size[1] <= HEIGHT, f"{stem} is {size[1]} px high: lower STATURE"
        for theme, ink in INK.items():
            a = alpha
            if theme == "dark" and stem.startswith(DARK_FILLS):
                inside = fills(alpha)
                a = Image.composite(ImageChops.invert(alpha), alpha, inside)
            page = Image.new("L", (size[0] + 2 * SIDE, HEIGHT))
            page.paste(a.crop(box).resize(size, Image.LANCZOS), (SIDE, HEIGHT - size[1]))
            im = Image.merge("RGBA", [Image.new("L", page.size, c) for c in ink] + [page])
            os.makedirs(os.path.join(out, theme), exist_ok=True)
            im.save(os.path.join(out, theme, stem + ".webp"), quality=88, method=4, exact=True)
    for who, stem in OWN.items():
        for theme in INK:
            shutil.copyfile(os.path.join(out, theme, stem + ".webp"), os.path.join(out, theme, who + ".webp"))


if __name__ == "__main__":
    bake(sys.argv[1], sys.argv[2])
