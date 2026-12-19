"""Bakes the hero doodles for the page: every figure in the page's pencil, light and dark, 396 px high.

    python3 -I bake.py <figures dir> <out dir>

A figure is a transparent PNG in one ink, its alpha the pencil's weight (cut9.py). The page tints nothing
(as the chapter drawings, tools/mapgen/chapter.ts), so each is written twice: `light/<name>.webp` in the
light page's `ink-2` and `dark/<name>.webp` in the dark page's. On the dark page a filled shape would glow,
so for the figures named in DARK_FILLS the big filled shapes (dark lenses) are turned inside out there: the
fill is left to the page, the rim and the glint are drawn.
"""
import os, sys
from PIL import Image, ImageChops, ImageFilter

HEIGHT = 396                       # the tallest the page draws one (132 pt) at the phone's 3x
INK = {"light": (0x47, 0x50, 0x5F), "dark": (0xB4, 0xBA, 0xC6)}   # nat20-app Theme.xcassets `ink-2`
DARK_FILLS = ("kobold-he-", "kobold-she-")


def fills(alpha):
    """The inside of the big filled shapes, less a rim: closed over thin glints, then cut back."""
    solid = alpha.point(lambda a: 255 if a >= 150 else 0)
    closed = solid.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    core = closed.filter(ImageFilter.MinFilter(21))
    return core.filter(ImageFilter.MaxFilter(15))


def bake(src, out):
    for name in sorted(os.listdir(src)):
        if not name.endswith(".png"):
            continue
        stem = name[:-4].split("-", 1)[1] if name[:2].isdigit() else name[:-4]
        alpha = Image.open(os.path.join(src, name)).convert("RGBA").getchannel("A")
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


if __name__ == "__main__":
    bake(sys.argv[1], sys.argv[2])
