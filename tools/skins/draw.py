#!/usr/bin/env python3
"""Draws the plain skins of a world's models (nat20-table MAP-101), so that no model is paid for them.

    python3 tools/skins/draw.py worlds/wend [--only barrel sack]

A stone wall, staves, sackcloth, a bin's lid and the like are drawn from noise and ink, in the brush
of `tools/ground/bake.py`. A cottage's wall, a door, a cart's wheel and a hedge with blackberries on it
are cut from or drawn over the painted skins that lie beside them, and a boat, a bed, a load of hay or
a slate roof from the painted plans of the places (MAP-102). `sea` is a swatch for the ground tool. The same call always gives the same
pictures. What they are laid on is `skins.json`'s business.

Needs what `tools/ground/bake.py` needs.
"""

import argparse
import json
import math
import sys
from pathlib import Path

import cv2
import numpy as np
from shapely.geometry import Polygon

sys.path.insert(0, str(Path(__file__).parent.parent / "ground"))
from bake import INK, STONES, noise, pen, wobble  # noqa: E402

WOOD = (112, 138, 158)  # colours are BGR, as OpenCV keeps them
CLOTH = (158, 182, 196)
GRAIN = (92, 158, 196)
FLOUR = (214, 226, 232)
IRON = (74, 78, 84)
DARK = (36, 42, 50)
MOSS = (74, 112, 104)


def wash(h, w, colour, seed, deep=.16):
    """One colour laid by a brush."""
    tone = 1 + deep * (noise(h, w, w / 2.5, seed, 4) - .5) + deep * .6 * (noise(h, w, w / 14, seed + 1, 3) - .5)
    return np.array(colour, np.float32) * tone[..., None]


def line(img, points, weight, colour=INK, strength=.8, closed=False):
    """A stroke of ink."""
    ink = np.zeros(img.shape[:2], np.uint8)
    at = [np.round(np.asarray(points, np.float64) * 8).astype(np.int32)]
    cv2.polylines(ink, at, closed, 255, max(1, round(weight)), cv2.LINE_AA, 3)
    a = (ink.astype(np.float32) / 255 * strength)[..., None]
    img[:] = img * (1 - a) + np.array(colour, np.float32) * a


def hand(a, b, rng, off=1.5, n=9):
    """A straight line as a hand draws it."""
    t = np.linspace(0, 1, n)[:, None]
    return np.array(a) * (1 - t) + np.array(b) * t + rng.normal(0, off, (n, 2)) * np.sin(math.pi * t) ** .5


def grains(img, mask, colour, size, rng, share=.9):
    """Grain or meal: small seeds in heaps."""
    h, w = img.shape[:2]
    for _ in range(int(mask.sum() / size ** 2 * share)):
        x, y = rng.random() * w, rng.random() * h
        if mask[int(y), int(x)] < .5:
            continue
        tone = np.array(colour, np.float32) * (1 + rng.normal(0, .12))
        cv2.ellipse(img, (int(x), int(y)), (max(1, round(size * .6)), max(1, round(size * .36))), rng.random() * 180, 0, 360,
                    [float(v) for v in tone], -1, cv2.LINE_AA)


def rubble(h, w, wide_ft, seed, tone=1.0):
    """A wall of rough stones in courses, `wide_ft` across; its two ends meet."""
    rng, k = np.random.default_rng(seed), w / wide_ft * 2
    img = wash(h * 2, w * 2, np.array((104, 118, 128)) * tone, seed)
    ink, low = np.zeros((h * 2, w * 2), np.uint8), 0.0
    while low < h * 2 / k:
        high, at = .5 + .35 * rng.random(), rng.random()
        end = at + wide_ft
        while end - at > .3:
            long = min(.7 + 1.3 * rng.random(), end - at)
            if end - at - long < .5:
                long = end - at
            dent = rng.random(4) * .09
            shape = Polygon([(at + dent[0], low), (at + long - dent[1], low + dent[2] * .5),
                             (at + long - dent[2], low + high), (at + dent[3], low + high - dent[0] * .5)])
            soft = .13
            stone = shape.buffer(-.035 - soft).buffer(soft, quad_segs=5)
            at += long
            if stone.is_empty or stone.geom_type != "Polygon":
                continue
            ring = wobble(stone, rng) * k
            colour = STONES.mean(0) + (STONES[rng.integers(len(STONES))] - STONES.mean(0)) * .9
            colour = [float(v) for v in colour * .92 * tone * (1 + rng.normal(0, .06))]
            turn = rng.bit_generator.state
            for over in (0, -w * 2):  # a stone over the edge goes on at the other end
                rng.bit_generator.state = turn
                p = np.round((ring + (over, 0)) * 8).astype(np.int32)
                cv2.fillPoly(img, [p], colour, cv2.LINE_AA, 3)
                pen(ink, p, rng, k / 34)
        low += high
    img *= (1 + .2 * (noise(h * 2, w * 2, k * .5, seed + 5, 4) - .5))[..., None]
    a = (ink.astype(np.float32) / 255 * .75)[..., None]
    return cv2.resize(img * (1 - a) + np.array(INK, np.float32) * a, (w, h), interpolation=cv2.INTER_AREA)


def stones_up(courses, wide, seed):
    """A strip of dressed stones one over the other, every second course jointed in its middle; it goes round a well."""
    rng, h = np.random.default_rng(seed), 112 * courses
    img, ink = wash(h, wide, (100, 112, 120), seed), np.zeros((h, wide), np.uint8)
    for i in range(courses):
        for a, b in ((0, wide),) if i % 2 == 0 else ((-wide / 2, wide / 2), (wide / 2, wide * 1.5)):
            stone = Polygon([(a + 5, 112 * i + 5), (b - 5, 112 * i + 5), (b - 5, 112 * i + 107), (a + 5, 112 * i + 107)])
            p = np.round(wobble(stone.buffer(-14).buffer(14), rng) * 8).astype(np.int32)
            colour = (STONES.mean(0) + (STONES[rng.integers(len(STONES))] - STONES.mean(0)) * .6) * .95
            cv2.fillPoly(img, [p], [float(v) for v in colour], cv2.LINE_AA, 3)
            pen(ink, p, rng, 1.8)
    img *= (1 + .2 * (noise(h, wide, 40, seed + 5, 4) - .5))[..., None]
    a = (ink.astype(np.float32) / 255 * .75)[..., None]
    return img * (1 - a) + np.array(INK, np.float32) * a


def boards(h, w, n, seed, colour=WOOD, across=False):
    """`n` boards side by side, with their grain."""
    if across:
        return boards(w, h, n, seed, colour).transpose(1, 0, 2).copy()
    rng, img = np.random.default_rng(seed), wash(h, w, colour, seed)
    for i in range(n):
        a, b = round(w * i / n), round(w * (i + 1) / n)
        img[:, a:b] *= 1 + rng.normal(0, .06)
        for _ in range(4):
            x = a + (b - a) * (.12 + .76 * rng.random())
            y = rng.random() * h * .6
            line(img, hand((x, y), (x + rng.normal(0, 2), y + h * (.2 + .4 * rng.random())), rng, 1.2), w / 260, strength=.35)
        if i:
            line(img, hand((a, 0), (a, h), rng, .7), w / 130)
    return img


def rim(img, weight, strength=.85):
    h, w = img.shape[:2]
    d = weight / 2
    line(img, [(d, d), (w - d, d), (w - d, h - d), (d, h - d)], weight, strength=strength, closed=True)
    return img


def box_top(h, w, fill, seed):
    """An open bin from above: a frame of boards with what it holds inside."""
    rng, img, edge = np.random.default_rng(seed), boards(h, w, 3, seed), round(min(h, w) * .13)
    inside = np.zeros((h, w), np.float32)
    inside[edge:h - edge, edge:w - edge] = 1
    img = img * (1 - inside[..., None]) + np.array(fill, np.float32) * .82 * inside[..., None]
    if fill is FLOUR:
        heap = wash(h, w, FLOUR, seed + 1, .22)
        img = img * (1 - inside[..., None]) + heap * inside[..., None]
    else:
        grains(img, inside, fill, min(h, w) / 46, rng, 1.4)
    shade = np.clip(1 - .5 * np.exp(-(np.arange(h)[:, None] - edge) / (edge * .9)), 0, 1) * np.ones((h, w))
    img *= np.where(inside > 0, shade, 1)[..., None]
    for d in (0, edge):
        line(img, [(d, d), (w - d, d), (w - d, h - d), (d, h - d)], w / 110, closed=True)
    return img


def round_top(n, seed, kind):
    """A barrel's lid, or a sack's open mouth, seen from above."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:n, 0:n]
    far = np.hypot(x - n / 2, y - n / 2) / (n / 2)
    if kind == "barrel":
        img = boards(n, n, 5, seed, (104, 128, 148))
        img[far > .86] = np.array(IRON, np.float32)
        for r in (.86, .99):
            cv2.circle(img, (n // 2, n // 2), round(n / 2 * r), INK, max(1, n // 90), cv2.LINE_AA)
        return img
    img = wash(n, n, CLOTH, seed)
    wave = .62 + .05 * np.sin(np.arctan2(y - n / 2, x - n / 2) * 5 + 1)
    for _ in range(26):
        a = rng.random() * 2 * math.pi
        r0, r1 = .68 + .08 * rng.random(), .82 + .16 * rng.random()
        p = [(n / 2 * (1 + r * math.cos(a)), n / 2 * (1 + r * math.sin(a))) for r in (r0, r1)]
        line(img, hand(*p, rng, 1), n / 150, strength=.5)
    mouth = (far < wave).astype(np.float32)
    img = img * (1 - mouth[..., None]) + np.array(GRAIN, np.float32) * .8 * mouth[..., None]
    grains(img, mouth, GRAIN, n / 44, rng, 1.5)
    edge = [(n / 2 * (1 + r * math.cos(a)), n / 2 * (1 + r * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 60)
            for r in (.62 + .05 * math.sin(a * 5 + 1),)]
    line(img, edge, n / 90, closed=True)
    return img


def barrel(seed):
    """One stave of a barrel, with its two hoops."""
    img = boards(384, 64, 1, seed, (100, 126, 148))
    for at in (.1, .3, .7, .9):
        a, b = round(384 * (at - .025)), round(384 * (at + .025))
        img[a:b] = wash(b - a, 64, IRON, seed + 3, .3)
        for y in (a, b):
            line(img, [(0, y), (64, y)], 2)
    line(img, [(1, 0), (1, 384)], 2)
    line(img, [(63, 0), (63, 384)], 2)
    return img


def sack(seed):
    """A strip of a full sack's side."""
    rng, img = np.random.default_rng(seed), wash(320, 128, CLOTH, seed, .22)
    for _ in range(7):
        x, y = rng.random() * 128, rng.random() * 220
        line(img, hand((x, y), (x + rng.normal(0, 22), y + 40 + 60 * rng.random()), rng, 4), 2, strength=.42)
    line(img, hand((0, 6), (128, 6), rng, 2), 4)
    img *= np.linspace(1.06, .78, 320)[:, None, None]
    return img


def hearth_top(seed):
    """A cold hearth from above: a kerb of stones round old ash."""
    img = rubble(256, 512, 4.6, seed)
    inside = np.zeros((256, 512), np.float32)
    inside[62:194, 92:420] = 1
    soft = cv2.GaussianBlur(inside, (0, 0), 2)[..., None]
    img = img * (1 - soft) + wash(256, 512, (78, 84, 88), seed + 2, .7) * soft
    line(img, [(92, 62), (420, 62), (420, 194), (92, 194)], 5, closed=True)
    rng = np.random.default_rng(seed)
    for _ in range(5):
        x, y = 150 + 210 * rng.random(), 90 + 76 * rng.random()
        line(img, hand((x, y), (x + rng.normal(0, 50), y + rng.normal(0, 16)), rng, 2), 13, DARK, .9)
    return img


def millstone(seed):
    """Dressed stone with its furrows, four feet across."""
    rng, img = np.random.default_rng(seed), wash(512, 512, (150, 162, 168), seed, .2)
    img *= (1 + .14 * (noise(512, 512, 9, seed + 2) - .5))[..., None]
    for _ in range(70):
        x, y, a = rng.random() * 512, rng.random() * 512, rng.random() * math.pi
        line(img, hand((x, y), (x + 26 * math.cos(a), y + 26 * math.sin(a)), rng, 1), 2, strength=.32)
    return img


def boundary(seed):
    """An old stone, mossy on top; whatever was cut on it can't be read."""
    rng, img = np.random.default_rng(seed), wash(384, 256, (150, 160, 166), seed, .3)
    moss = np.clip((noise(384, 256, 60, seed + 3, 4) + np.linspace(.3, -.45, 384)[:, None] - .5) * 5, 0, 1)[..., None]
    img = img * (1 - moss * .85) + wash(384, 256, MOSS, seed + 4, .5) * moss * .85
    for _ in range(9):
        x, y = 50 + rng.random() * 150, 130 + rng.random() * 170
        line(img, hand((x, y), (x + rng.normal(0, 18), y + rng.normal(0, 18)), rng, 2), 3, strength=.3)
    return rim(img, 5)


def moss_top(seed):
    img = wash(256, 256, (140, 152, 158), seed, .3)
    moss = np.clip((noise(256, 256, 70, seed + 3, 4) - .32) * 5, 0, 1)[..., None]
    return rim(img * (1 - moss * .9) + wash(256, 256, MOSS, seed + 4, .5) * moss * .9, 5)


def lantern():
    """A lantern's side: an iron frame round a flame."""
    img = np.full((256, 192, 3), IRON, np.float32)
    y, x = np.mgrid[0:256, 0:192]
    glow = np.exp(-(((x - 96) / 50) ** 2 + ((y - 150) / 62) ** 2))[..., None]
    lit = np.array((70, 150, 236), np.float32) * (1 - glow) + np.array((176, 236, 255), np.float32) * glow
    img[44:226, 26:166] = lit[44:226, 26:166]
    line(img, [(96, 44), (96, 226)], 7, IRON, 1)
    return rim(img, 6)


def ladder(planks):
    """Two rails and their rungs; what is between them is clear."""
    wood, mask = cv2.resize(planks, (256, 1024)), np.zeros((1024, 256), np.uint8)
    for x in (30, 226):
        cv2.line(mask, (x, 0), (x, 1023), 255, 34)
    for y in range(70, 1024, 128):
        cv2.line(mask, (30, y), (226, y), 255, 24)
    ring = cv2.dilate(mask, np.ones((7, 7), np.uint8)) - mask
    out = wood.astype(np.float32)
    out[ring > 0] = INK
    return np.dstack([out, np.maximum(mask, ring)])


def bramble(hedge, seed):
    """The painted hedge with blackberries on it, black and a few still red."""
    big, rng = cv2.resize(hedge, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC), np.random.default_rng(seed)
    h, w = big.shape[:2]
    for _ in range(150):
        x, y = 20 + rng.random() * (w - 40), h * (.07 + .7 * rng.random())
        if big[int(y), int(x), 3] < 200:
            continue
        colour = (52, 50, 158) if rng.random() < .22 else (46, 32, 46)
        for _ in range(rng.integers(1, 4)):
            bx, by = int(x + rng.normal(0, 13)), int(y + rng.normal(0, 10))
            cv2.circle(big, (bx, by), 8, (26, 22, 28, 255), -1, cv2.LINE_AA)
            for a in range(6):
                at = (bx + round(3.6 * math.cos(a)), by + round(3.6 * math.sin(a)))
                cv2.circle(big, at, 3, (*colour, 255), -1, cv2.LINE_AA)
            cv2.circle(big, (bx - 3, by - 3), 1, (206, 196, 206, 255), -1, cv2.LINE_AA)
    return cv2.resize(big, (w * 3 // 4, h * 3 // 4), interpolation=cv2.INTER_AREA)


def wheel(mill_wheel):
    """The mill's wheel without its paddles is a cart's."""
    n = mill_wheel.shape[0]
    y, x = np.mgrid[0:n, 0:n]
    out = mill_wheel.copy()
    out[np.hypot(x - n / 2, y - n / 2) > n * .445, 3] = 0
    edge = round(n * .05)
    return cv2.resize(out[edge:n - edge, edge:n - edge], (256, 256), interpolation=cv2.INTER_AREA)


def piece(places, place, west, south, east, north):
    """That much of a place's painted plan, in the feet of its record."""
    plan = json.loads((places / f"{place}.json").read_text())["plans"][0]
    art, f = cv2.imread(str(places / "plans" / plan["file"])).astype(np.float32), plan["frame_ft"]
    k = art.shape[1] / (f["east_ft"] - f["west_ft"])
    x, y = (lambda e: round((e - f["west_ft"]) * k)), (lambda n: round((f["north_ft"] - n) * k))
    return art[y(north):y(south), x(west):x(east)]


def round_about(img, share=.1):
    """The same picture, a little narrower, whose left side goes on from its right one."""
    over = round(img.shape[1] * share)
    a = np.linspace(0, 1, over, dtype=np.float32)[None, :, None]
    out = img[:, :-over].copy()
    out[:, :over] = img[:, :over] * a + img[:, -over:] * (1 - a)
    return out


def sea(n, seed):
    """Deep water with a little wind on it; it goes on from itself on all four sides."""
    rng = np.random.default_rng(seed)
    wave = np.hypot(np.fft.fftfreq(n)[:, None] * n / 2.2, np.fft.fftfreq(n)[None] * n)
    cloud = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * np.exp(-(wave / 5) ** 2)).real
    img = np.array((122, 121, 109), np.float32) * (1 + .035 * (cloud / cloud.std()))[..., None]
    for i in range(46):
        x, y, long = rng.random() * n, rng.random() * n, n * (.06 + .16 * rng.random())
        t = np.linspace(0, 1, 14)
        bend = np.sin(t * math.pi * (1 + 2 * rng.random()) + rng.random() * 6) * n * .004
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                at = np.stack([x + dx + t * long, y + dy + bend], 1)
                line(img, at, n / 420, (172, 172, 162) if i % 3 else (84, 86, 82), .55)
    return img


def window():
    """Small panes behind a wooden frame."""
    img = rim(wash(192, 160, WOOD, 21), 4)
    for x in range(3):
        for y in range(3):
            pane = img[18 + y * 53:65 + y * 53, 16 + x * 44:56 + x * 44]
            pane[:] = rim(wash(*pane.shape[:2], (96, 92, 78), 30 + x + 3 * y, .5), 2)
    return img


def half_wheel(cart_wheel):
    """An inn's sign: the upper half of a wheel, painted red."""
    out = cart_wheel[:136].astype(np.float32)
    grey = out[..., :3].mean(2, keepdims=True) / 150
    out[..., :3] = np.array((62, 72, 150), np.float32) * grey
    return out


def bed_side(cart_wheel, n=(420, 180)):
    """Any side of a bed on four small wheels: a board, two posts, and air beneath."""
    wide, high = n
    out = np.zeros((high, wide, 4), np.float32)
    out[:86, :, :3], out[:86, :, 3] = (96, 128, 158), 255
    for x in (0, wide - 26):
        out[:128, x:x + 26, :3], out[:128, x:x + 26, 3] = (82, 112, 140), 255
    for y in (4, 44, 84):
        cv2.line(out, (0, y), (wide, y), (34, 44, 56, 255), 3, cv2.LINE_AA)
    wheel = cv2.resize(cart_wheel.astype(np.float32), (72, 72), interpolation=cv2.INTER_AREA)
    for x in (4, wide - 76):
        held = wheel[..., 3:] / 255
        out[high - 72:, x:x + 72] = out[high - 72:, x:x + 72] * (1 - held) + wheel * held
    return out


def under(top, share, side=(70, 94, 116)):
    """A slab's picture (the app's `thick_ft`): `top` in its upper `share`, and below it the slab's front."""
    high = round(top.shape[0] * (1 / share - 1))
    front = np.full((high, *top.shape[1:]), side, np.float32)
    front *= 1 - .45 * np.linspace(0, 1, high, dtype=np.float32)[:, None, None]
    cv2.line(front, (0, 2), (front.shape[1], 2), (34, 44, 56), 2, cv2.LINE_AA)
    return np.vstack([top.astype(np.float32), front])


def bars(n=12, size=(480, 360)):
    """The side of a cage: iron bars between two rails, and air."""
    wide, high = size
    out = np.zeros((high, wide, 4), np.float32)
    for i in range(n):
        x = round((i + .5) * wide / n)
        cv2.line(out, (x, 0), (x, high), (34, 40, 48, 255), 11, cv2.LINE_AA)
        cv2.line(out, (x - 2, 0), (x - 2, high), (92, 102, 112, 255), 3, cv2.LINE_AA)
    for y in (9, high // 2, high - 9):
        cv2.line(out, (0, y), (wide, y), (34, 40, 48, 255), 18, cv2.LINE_AA)
        cv2.line(out, (0, y - 3), (wide, y - 3), (84, 94, 104, 255), 5, cv2.LINE_AA)
    return out


def sheet(size=(260, 300), seed=5):
    """A sheet on a line: white linen with soft folds and a wavy hem."""
    wide, high = size
    rng, x = np.random.default_rng(seed), np.arange(wide, dtype=np.float32)
    fold = sum(np.sin(x / wide * 2 * np.pi * k + rng.random() * 6) / k for k in (2, 3, 5))
    down = np.linspace(0, 1, high, dtype=np.float32)[:, None]
    tone = 1 - .07 * (fold[None] * (.3 + .7 * down) + .6)
    out = np.dstack([tone * c for c in (222, 230, 234)] + [np.full((high, wide), 255, np.float32)]).astype(np.float32)
    hem = high - 12 + 7 * np.sin(x / wide * 2 * np.pi * 2.5)
    out[np.arange(high)[:, None] > hem[None], 3] = 0
    edge = np.stack([x, hem], 1).round().astype(np.int32)
    cv2.polylines(out, [edge], False, (78, 90, 100, 255), 3, cv2.LINE_AA)
    for at in (2, wide - 3):
        cv2.line(out, (at, 0), (at, int(hem[at])), (78, 90, 100, 255), 3, cv2.LINE_AA)
    return out


def drain_mouth(size=(300, 220)):
    """The mouth of a drain at the foot of a wall: dark, under an arch of stones."""
    wide, high = size
    out, mid = np.zeros((high, wide, 4), np.float32), (wide // 2, high)
    for i in range(9):
        a, b = 180 + i * 20 + 1, 180 + (i + 1) * 20 - 1
        ring = np.vstack([cv2.ellipse2Poly(mid, (146, 206), 0, a, b, 4), cv2.ellipse2Poly(mid, (100, 152), 0, a, b, 4)[::-1]])
        cv2.fillPoly(out, [ring], (*(float(c) * (1 + .06 * math.sin(i * 2.4)) for c in (140, 156, 166)), 255), cv2.LINE_AA)
        cv2.polylines(out, [ring], True, (44, 54, 64, 255), 4, cv2.LINE_AA)
    cv2.ellipse(out, mid, (100, 152), 0, 180, 360, (16, 20, 24, 255), -1, cv2.LINE_AA)
    return out


def grating(size=(300, 200)):
    """An iron grating in its frame, the dark behind it."""
    wide, high = size
    out = np.full((high, wide, 3), (26, 30, 34), np.float32)
    for x in range(18, wide, 33):
        cv2.line(out, (x, 0), (x, high), (96, 104, 112), 9, cv2.LINE_AA)
    for y in (6, high // 2, high - 6):
        cv2.line(out, (0, y), (wide, y), (112, 120, 128), 12, cv2.LINE_AA)
    return out


def boards_in_frames(planks, n, size, between):
    """Seen from above: `n` board tops side by side, each in its own outline."""
    wide, high = size
    out = np.full((high, wide, 3), between, np.float32)
    wood = cv2.resize(planks[..., :3].astype(np.float32), (high, high))
    for i in range(n):
        a, b = round(wide * (i / n + .015)), round(wide * ((i + 1) / n - .015))
        out[6:high - 6, a:b] = np.roll(wood, 37 * i, 1)[6:high - 6, :b - a] * (1 + .04 * (i - 1))
        cv2.rectangle(out, (a, 6), (b, high - 7), (40, 52, 66), 6, cv2.LINE_AA)
    return out


def plaster(n, seed):
    """Old limewash, patchy, with a few cracks."""
    cloud = noise(n, n, 90, seed)[..., None]
    out = np.array((188, 204, 212), np.float32) * (.86 + .2 * cloud)
    rng = np.random.default_rng(seed)
    for _ in range(5):
        at = rng.random(2) * n
        for _ in range(9):
            to = at + rng.normal((4, 14), 8)
            cv2.line(out, tuple(int(v) for v in at), tuple(int(v) for v in to), (120, 136, 146), 2, cv2.LINE_AA)
            at = to
    return out


def trestles(n=3, size=(600, 240)):
    """The front of a row of stalls: the boards' edge, and under it legs and air."""
    wide, high = size
    out = np.zeros((high, wide, 4), np.float32)
    for i in range(n):
        a, b = round(wide * (i / n + .02)), round(wide * ((i + 1) / n - .02))
        for x, lean in ((a + 22, -10), (b - 22, 10)):
            cv2.line(out, (x, 20), (x + lean, high), (44, 56, 70, 255), 17, cv2.LINE_AA)
            cv2.line(out, (x, 20), (x + lean, high), (92, 120, 146, 255), 10, cv2.LINE_AA)
        cv2.rectangle(out, (a, 0), (b, 34), (88, 116, 142, 255), -1)
        cv2.rectangle(out, (a, 0), (b, 34), (40, 52, 66, 255), 4, cv2.LINE_AA)
    return out


def turf(n, seed):
    """Turf on a roof: cut from our painted grass, laid with a brush and darkened; it repeats."""
    rng, img = np.random.default_rng(seed), wash(n, n, (92, 124, 122), seed, .3)
    img = (img + np.roll(img[::-1, ::-1], (n // 2, n // 2), (0, 1))) / 2
    blades = np.zeros((n, n), np.float32)
    for _ in range(n * 2):
        x, y, lean = rng.random() * n, rng.random() * n, rng.normal(0, 3)
        tone = (74, 104, 98) if rng.random() < .6 else (128, 158, 152)
        for dx in (-n, 0, n):
            for dy in (-n, 0, n):
                if -20 < x + dx < n + 20 and -20 < y + dy < n + 20:
                    line(img, [(x + dx, y + dy), (x + dx + lean, y + dy - 11)], 2, tone, .7)
    return img


def peat(h, w, seed):
    """A bank of peat as the spades left it: black, in cuts a spade wide."""
    rng, img = np.random.default_rng(seed), wash(h, w, (38, 48, 62), seed, .35)
    for row in range(3):
        top, low = h * row / 3, h * (row + 1) / 3
        line(img, hand((0, low), (w, low), rng, 2), 3, (22, 28, 36))
        for i in range(12):
            x = w * (i + (row % 2) * .5) / 12
            line(img, hand((x, top), (x + rng.normal(0, 2), low), rng, 1.5, 5), 3, (22, 28, 36))
            line(img, hand((x + 4, top + 3), (x + 4, low - 3), rng, 1.5, 5), 2, (70, 84, 100), .6)
    return img


def slab(h, w, seed, tone=(148, 158, 162)):
    """One old stone slab from above, worn, with a crack or two."""
    rng, img = np.random.default_rng(seed), wash(h, w, tone, seed, .3)
    for _ in range(3):
        x, y = rng.random() * w, rng.random() * h
        line(img, hand((x, y), (x + rng.normal(0, w * .2), y + rng.normal(0, h * .5)), rng, 3), 2, strength=.45)
    return rim(img, 4)


def carved_slab(seed=31):
    """The slab on the landing: bearers in a row with toothed poles, waves, three notches, under wet leaves."""
    h, w = 320, 640
    rng, img = np.random.default_rng(seed), slab(h, w, seed)
    for i in range(6):
        x = 210 + i * 62
        cv2.circle(img, (x, 118), 11, (96, 106, 112), 3, cv2.LINE_AA)
        line(img, [(x, 130), (x - 3, 186)], 5, strength=.6)
        for foot in (-14, 10):
            line(img, [(x - 3, 186), (x + foot, 226)], 4, strength=.6)
        line(img, [(x - 24, 150), (x + 38, 138)], 4, strength=.6)
        for tooth in range(5):
            line(img, [(x - 20 + tooth * 13, 149 - tooth * 2.5), (x - 20 + tooth * 13, 158 - tooth * 2.5)], 3, strength=.6)
    for i in range(3):
        cv2.rectangle(img, (150, 110 + i * 38), (168, 128 + i * 38), (62, 70, 76), -1, cv2.LINE_AA)
    for i in range(4):
        x = np.arange(28, 120, 6)
        line(img, np.stack([x, 90 + i * 44 + 8 * np.sin(x / 9)], 1), 4, strength=.6)
    broken = np.array([(w, 0), (w - 40, 0), (w - 62, 90), (w - 34, 160), (w - 58, 240), (w - 30, h), (w, h)], np.int32)
    cv2.fillPoly(img, [broken], (70, 84, 84), cv2.LINE_AA)
    line(img, broken[1:-1], 6)
    for i in range(430):
        # the leaves lie over the notches, the men and their poles; the waves, the broken edge and one pole's end are bare
        x, y, a = 138 + rng.random() * 392, rng.random() * h, rng.random() * 180
        if x > 470 and 110 < y < 190 or i > 400 and (x := rng.random() * w) < 0:
            continue
        tone = [(44, 84, 118), (52, 104, 140), (40, 66, 92)][rng.integers(3)]
        cv2.ellipse(img, (int(x), int(y)), (17, 8), a, 0, 360, tone, -1, cv2.LINE_AA)
        cv2.ellipse(img, (int(x), int(y)), (17, 8), a, 0, 360, INK, 2, cv2.LINE_AA)
    return img


def groove(seed=33):
    """A long stone with a groove down it, polished like the inside of a bowl; 4 feet by 74."""
    h, w = 1776, 96
    rng, img = np.random.default_rng(seed), wash(h, w, (146, 156, 160), seed, .3)
    x = (np.arange(w) + .5) / w * 2 - 1
    bowl = np.clip(1 - (x / .68) ** 2, 0, 1)
    shade = np.where(np.abs(x) < .68, .74 + .5 * bowl ** .8 + .1 * x, 1)
    img *= shade[None, :, None]
    for side in (.16, .84):
        line(img, hand((w * side, 0), (w * side, h), rng, 1.5, 40), 3)
    for at in range(0, h, 148):
        for a, b in ((0, .16), (.84, 1)):
            line(img, [(w * a, at), (w * b, at + 2)], 3)
    return img


def doorway(size=(200, 240), seed=35):
    """A hole in a bank where a door used to hang: two posts, a lintel and the dark."""
    wide, high = size
    out = np.zeros((high, wide, 4), np.float32)
    out[..., 3] = 255
    out[..., :3] = boards(high, wide, 5, seed, (74, 96, 112))
    cv2.rectangle(out, (30, 34), (wide - 30, high), (20, 24, 28, 255), -1)
    cv2.rectangle(out, (30, 34), (wide - 30, high + 8), (*INK, 255), 4, cv2.LINE_AA)
    return out[..., :3].copy()


def blanket(colour, band, seed, size=(200, 240)):
    """A blanket hung where a door used to hang, with the dark beside it."""
    wide, high = size
    img, rng = doorway(size, seed), np.random.default_rng(seed)
    x = np.arange(wide, dtype=np.float32)
    fold = 1 + .1 * np.sin(x / wide * 2 * np.pi * 3.2 + seed) + .05 * np.sin(x / wide * 2 * np.pi * 7)
    cloth = wash(high, wide, colour, seed, .2)
    for at in (.2, .72):
        cloth[int(high * at):int(high * at) + 16] = band
    cloth *= fold[None, :, None]
    edge = np.array([(22, 22), (wide - 40, 24), (wide - 58, high * .6), (wide - 44, high - 8), (26, high - 14)], np.int32)
    mask = np.zeros((high, wide), np.uint8)
    cv2.fillPoly(mask, [edge], 255, cv2.LINE_AA)
    img = img * (1 - mask[..., None] / 255.) + cloth * (mask[..., None] / 255.)
    line(img, edge, 4, closed=True)
    return img


def blue_doorway(seed=48):
    """The lowest house's doorway: no door, flakes of blue on the hinge side, chalk strokes up the post, the lowest washed off."""
    img, rng = doorway(seed=seed), np.random.default_rng(seed)
    for _ in range(26):
        x, y = rng.choice([8, 176]) + rng.random() * 16, rng.random() * 235
        cv2.ellipse(img, (int(x), int(y)), (5, 9), rng.random() * 180, 0, 360, (158, 126, 88), -1, cv2.LINE_AA)
    for i in range(2, 7):
        line(img, [(176, 210 - i * 26), (194, 208 - i * 26)], 4, (226, 232, 232), .95)
    return img


def hole(n=160):
    """A hole in a rock, cut out."""
    rng, out = np.random.default_rng(49), np.zeros((n, n, 4), np.float32)
    a = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    r = n * (.4 + rng.normal(0, .025, 16))
    edge = np.stack([n / 2 + r * np.cos(a), n / 2 + r * np.sin(a) * .8], 1).round().astype(np.int32)
    cv2.fillPoly(out, [edge], (20, 24, 28, 255), cv2.LINE_AA)
    cv2.polylines(out, [edge], True, (*INK, 255), 5, cv2.LINE_AA)
    return out


def heap(n=256, seed=50):
    """Dug earth in a heap."""
    rng, img = np.random.default_rng(seed), wash(n, n, (84, 112, 136), seed, .4)
    for _ in range(150):
        x, y, r, tint = rng.random() * n, rng.random() * n, 3 + rng.random() * 8, 1 + rng.normal(0, .12)
        cv2.ellipse(img, (int(x), int(y)), (int(r), int(r * .7)), 0, 0, 360, [float(v) * (tint) for v in (74, 98, 118)], -1, cv2.LINE_AA)
        cv2.ellipse(img, (int(x), int(y)), (int(r), int(r * .7)), 0, 20, 170, INK, 1, cv2.LINE_AA)
    return img


def net(size=(560, 240), seed=37):
    """A net between two posts: loops on a rope, and a belly that hangs to the ground."""
    wide, high = size
    out = np.zeros((high, wide, 4), np.float32)
    x = np.linspace(0, 1, 60)
    sag = 10 + 26 * np.sin(np.pi * x)
    for k in range(-high // 22, wide // 22 + 1):
        for turn in (1, -1):
            pts = np.array([(k * 22 + (t if turn > 0 else high - t), t) for t in range(0, high + 1, 8)], np.float32)
            cv2.polylines(out, [np.round(pts * 8).astype(np.int32)], False, (70, 92, 108, 255), 3, cv2.LINE_AA, 3)
    top = np.interp(np.arange(wide), x * wide, sag)
    out[np.arange(high)[:, None] < top[None], 3] = 0
    rope = np.round(np.stack([x * wide, sag], 1) * 8).astype(np.int32)
    cv2.polylines(out, [rope], False, (84, 120, 146, 255), 7, cv2.LINE_AA, 3)
    return out


def strapped_door():
    """A door for riding on: a bare one on its back, two straps nailed across."""
    img = np.rot90(painted_door((104, 130, 150), 47)).copy()
    h, w = img.shape[:2]
    for at in (.34, .6):
        y = int(h * at)
        cv2.rectangle(img, (0, y), (w, y + 20), (38, 48, 62), -1)
        line(img, [(0, y), (w, y), (w, y + 20), (0, y + 20)], 3, closed=True)
        for x in (12, w - 13):
            cv2.circle(img, (x, y + 10), 4, (120, 124, 126), -1, cv2.LINE_AA)
    return img


def heather(n=160, seed=54):
    """A bush of heather, gone brown with a little purple left."""
    rng, img = np.random.default_rng(seed), wash(n, n, (74, 86, 98), seed, .4)
    for _ in range(700):
        x, y = rng.random() * n, rng.random() * n
        tone = [(104, 78, 112), (92, 84, 104), (70, 92, 88), (58, 72, 84)][rng.integers(4)]
        line(img, [(x, y), (x + rng.normal(0, 3), y - 7)], 3, tone, .9)
    return img


def painted_door(colour, seed, knocker=False, size=(320, 150)):
    """A house door lying on its long side: boards, two ledges and somebody's paint, some of it gone."""
    wide, high = size
    rng, img = np.random.default_rng(seed), boards(high, wide, 5, seed, across=True)
    worn = np.clip((noise(high, wide, 36, seed + 1, 3) - .36) * 12, 0, 1)[..., None] * .86
    img = img * (1 - worn) + np.array(colour, np.float32) * (img.mean(2, keepdims=True) / img.mean()) * worn
    for at in (.16, .78):
        x = wide * at
        cv2.rectangle(img, (int(x), 8), (int(x) + 22, high - 8), [float(v) * .8 for v in colour], -1)
        line(img, [(x, 8), (x + 22, 8), (x + 22, high - 8), (x, high - 8)], 3, closed=True)
    if knocker:
        at = (round(wide * .5), round(high * .5))
        cv2.circle(img, at, 15, INK, 11, cv2.LINE_AA)
        cv2.circle(img, at, 15, (84, 186, 222), 6, cv2.LINE_AA)
    return rim(img, 6)


def main():
    args = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    args.add_argument("world", type=Path)
    args.add_argument("--only", nargs="*", help="these alone")
    args = args.parse_args()
    places = args.world / "places"
    folder = places / "skins"
    got = {p.stem: cv2.imread(str(p), cv2.IMREAD_UNCHANGED) for p in folder.glob("*.webp")}
    wall = got["mill-wall"]
    draw = {
        "rubble": lambda: rubble(512, 1024, 16, 3),
        "kerb": lambda: rubble(128, 256, 4, 5, 1.06),
        "kerb-stone": lambda: stones_up(1, 112, 13),
        "well-stone": lambda: stones_up(4, 112, 14),
        "board-wall": lambda: boards(512, 1024, 18, 15, (98, 120, 134)),
        "beam": lambda: boards(64, 512, 1, 16, (92, 108, 120), across=True),
        "barrel": lambda: barrel(1),
        "barrel-top": lambda: round_top(256, 2, "barrel"),
        "sack": lambda: sack(3),
        "sack-top": lambda: round_top(256, 4, "sack"),
        "grain-bins": lambda: np.concatenate([box_top(256, 320, GRAIN, 5 + i) for i in range(3)]),
        "flour-bin": lambda: box_top(256, 480, FLOUR, 6),
        "hearth-top": lambda: hearth_top(7),
        "millstone": lambda: millstone(8),
        "boundary-stone": lambda: boundary(9),
        "moss": lambda: moss_top(10),
        "lantern": lantern,
        "iron": lambda: rim(wash(64, 64, IRON, 11, .4), 3),
        "ladder": lambda: ladder(got["planks"]),
        "bramble": lambda: bramble(got["hedge"], 12),
        "cart-wheel": lambda: wheel(got["mill-wheel"]),
        "cottage-wall": lambda: wall[:, 818:1578],
        "cottage-side": lambda: wall[:, 200:840],
        "door": lambda: cv2.resize(wall[138:350, 1172:1302], None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC),
        "slates": lambda: round_about(piece(places, "halfway_yard", -40, 41, -18, 46.3)),
        "thatch": lambda: np.minimum(round_about(np.rot90(piece(places, "halfway_yard", 35.4, -3, 41.2, 19))), (128, 158, 176)),
        "stars": lambda: piece(places, "halfway_yard", -9.6, -7.8, 17.2, -3.4),
        "hay": lambda: piece(places, "halfway_yard", -35.8, 16.7, -28.7, 20.2),
        "wool": lambda: piece(places, "halfway_yard", -35.8, 8.2, -28.7, 12),
        "bed": lambda: piece(places, "halfway_yard", .8, 14, 4.7, 21.6),
        "bale": lambda: piece(places, "wendmouth_quay_gate", 21.7, -4.4, 25.1, -1.4),
        "long-boat": lambda: piece(places, "wendmouth_quay_gate", -16.5, -28, 13.5, -23.5),
        "town-wall": lambda: rubble(512, 1024, 16, 17, .9) * np.array((1.03, 1, .96), np.float32),
        "window": window,
        "half-wheel": lambda: half_wheel(got["cart-wheel"]),
        "cart-floor": lambda: np.rot90(got["planks"])[..., :3].astype(np.float32) * .62,
        "bed-side": lambda: bed_side(got["cart-wheel"]),
        "cot": lambda: under(piece(places, "larder_ward", -12.3, 33.3, -5.15, 36.4), .37),
        "cot-turned": lambda: under(piece(places, "larder_ward", -12.3, 33.3, -5.15, 36.4)[:, ::-1], .37),
        "bars": bars,
        "sheet": sheet,
        "drain-mouth": drain_mouth,
        "grating": grating,
        "trestles": trestles,
        "stall-top": lambda: boards_in_frames(got["planks"], 3, (600, 240), (150, 172, 186)),
        "small-boat": lambda: piece(places, "wendmouth_quay", 47.5, 16.9, 51.9, 28.3),
        "sailcloth": lambda: piece(places, "quarantine_yard_ground", 12, 3.2, 20.7, 9.2),
        "bin-lids": lambda: boards_in_frames(got["planks"], 3, (600, 240), (60, 84, 104)),
        "covered-load": lambda: under(piece(places, "quarantine_yard_ground", 13, 4.3, 19.8, 8.4), .39, (150, 172, 186)),
        "rope": lambda: np.full((8, 8, 3), (104, 142, 168), np.float32),
        "plaster": lambda: plaster(400, 3),
        "slate": lambda: np.pad(np.full((160, 100, 3), (74, 68, 62), np.float32), ((10, 10), (10, 10), (0, 0)), constant_values=110),
        "crate": lambda: under(piece(places, "beast_ship_hold", 10.9, -.6, 13.9, 2.1), .5),
        "turf": lambda: turf(384, 30),
        "peat": lambda: peat(256, 768, 32),
        "slab": lambda: slab(160, 300, 34),
        "step": lambda: under(slab(160, 372, 34), .43, (110, 122, 128)),
        "carved-slab": lambda: under(carved_slab(), .525, (110, 122, 128)),
        "groove": groove,
        "doorway": doorway,
        "blanket-red": lambda: blanket((84, 88, 134), (150, 176, 190), 36),
        "blanket-grey": lambda: blanket((132, 138, 136), (78, 84, 122), 40),
        "blue-doorway": blue_doorway,
        "blanket-low": lambda: blanket((84, 116, 146), (78, 84, 122), 51, (300, 200)),
        "hole": hole,
        "heap": heap,
        "post-stone": lambda: wash(64, 64, (140, 150, 156), 53, .3),
        "net": net,
        "door-red": lambda: painted_door((78, 82, 140), 44),
        "door-green": lambda: painted_door((98, 122, 96), 45),
        "door-blue": lambda: painted_door((146, 118, 84), 46, True),
        "door-bare": lambda: painted_door((104, 130, 150), 47),
        "door-strapped": strapped_door,
        "heather": heather,
        "embers": lambda: wash(64, 64, (60, 140, 240), 42, .9),
        "soup": lambda: rim(wash(64, 64, (70, 116, 150), 43, .3), 6),
        "sea": lambda: sea(960, 18),
    }
    for name in args.only or draw:
        out = (Path(__file__).parent.parent / "ground" / "swatches" if name == "sea" else folder) / f"{name}.webp"
        cv2.imwrite(str(out), np.clip(draw[name](), 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 86])
        print(f"{out}: {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
