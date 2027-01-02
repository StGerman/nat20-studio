#!/usr/bin/env python3
"""Bakes the ground of a place into one picture (nat20-table CON-159, MAP-100).

    python3 tools/ground/bake.py worlds/wend mill_yard [--scale 0.25]

It reads the place's record for the frame of its model and `places/ground/<sheet>.json` for what
lies where, and writes `places/ground/<sheet>.webp`, 30 pixels to a foot. The sheet has no light,
no shadow and nothing that stands: the app draws those. The same files always give the same
picture, and no tile repeats: grass is quilted from two painted swatches, and every stone is a
polygon of its own.

What a ground file says: `seed`, `base` (`grass`, `earth`, or `dark` for a room, which is clear
past its floor: the app puts the room's own dark there) and `areas`, drawn in
order:
  earth   `outline_ft`; `stones` from 0 (none) to 1 (paved); `worn_ft`, the paths feet have swept
  road    `line_ft`, `width_ft`
  water   `line_ft`, `width_ft`
  sea     `outline_ft`, open water up to a straight edge
  chain   `line_ft`, an iron chain lying there, link by link
  ditch   `line_ft`, `width_ft`, a wet ditch
  boards  `outline_ft`, a floor of boards that run north, `board_ft` wide
  flour   `outline_ft`, `share` of it white
  floor   `outline_ft`, `stones`: beaten earth in a room, straight to its walls
  pit     `at_ft`, `radius_ft`: a dark hole, or `water` standing in it
  mud     `outline_ft`, the sea's floor at low water, with pools
  straw   `outline_ft`, `share`: straw trodden into a floor
  leaves  `line_ft`, `width_ft`, fallen leaves, thickest along the line
  cut     `outline_ft`, that piece of the place's painted `plan`, laid where it is
Points are [east, north] in feet, as in the place record.

Needs numpy, opencv-python, scipy and shapely.
"""

import argparse
import json
import math
from pathlib import Path

import cv2
import numpy as np
from scipy.spatial import ConvexHull
from shapely.geometry import LineString, Point, Polygon

PX_PER_FT = 30
SEA_FT = 32  # how wide one copy of the sea is, here and in the app
SWATCHES = Path(__file__).parent / "swatches"
EARTH = (158, 184, 201)  # colours are BGR, as OpenCV keeps them
GRASS = (167, 186, 186)
IRON = (112, 118, 124)
DARK = (15, 19, 23)
BOARD = (120, 146, 164)
FLOUR = (222, 232, 238)
LEAVES = ((92, 138, 184), (84, 122, 160), (110, 156, 190), (96, 134, 142), (80, 108, 170))
INK = (58, 68, 80)
STONES = np.array(
    [[158, 182, 199], [172, 194, 208], [146, 170, 189], [165, 180, 188],
     [182, 201, 212], [150, 166, 176], [140, 163, 185], [176, 190, 196]], np.float32)


def noise(h, w, size, seed, octaves=3):
    """Smooth noise from 0 to 1 with blobs about `size` pixels wide."""
    rng, out, amp = np.random.default_rng(seed), np.zeros((h, w), np.float32), 1.0
    for _ in range(octaves):
        cells = rng.random((max(2, int(h / size) + 3), max(2, int(w / size) + 3))).astype(np.float32)
        out += amp * cv2.resize(cells, (w, h), interpolation=cv2.INTER_CUBIC)
        size, amp = max(size / 2, 1), amp / 2
    return (out - out.min()) / (out.max() - out.min())


def seam(error):
    """The cheapest way from top to bottom through an overlap's error."""
    cost = error.copy()
    for i in range(1, len(cost)):
        left = np.r_[1e18, cost[i - 1, :-1]]
        right = np.r_[cost[i - 1, 1:], 1e18]
        cost[i] += np.minimum(np.minimum(left, cost[i - 1]), right)
    path = np.zeros(len(cost), int)
    path[-1] = cost[-1].argmin()
    for i in range(len(cost) - 2, -1, -1):
        start = max(0, path[i + 1] - 1)
        path[i] = start + cost[i, start:path[i + 1] + 2].argmin()
    return path


def quilt(swatches, h, w, block, overlap, seed, tries=60):
    """Image quilting (Efros and Freeman, 2001): blocks that agree at their edges, cut where the
    eye sees it least."""
    rng, step = np.random.default_rng(seed), block - overlap
    out = np.zeros((h + block, w + block, 3), np.float32)
    thin = (slice(None, None, 4), slice(None, None, 4))
    for y in range(0, h, step):
        for x in range(0, w, step):
            best = None
            for _ in range(tries):
                s = swatches[rng.integers(len(swatches))]
                i, j = rng.integers(s.shape[0] - block), rng.integers(s.shape[1] - block)
                piece, error = s[i:i + block, j:j + block], 0.0
                if x:
                    error += ((out[y:y + block, x:x + overlap][thin] - piece[:, :overlap][thin]) ** 2).sum()
                if y:
                    error += ((out[y:y + overlap, x:x + block][thin] - piece[:overlap][thin]) ** 2).sum()
                if best is None or error < best[0]:
                    best = (error, piece)
                if not x and not y:
                    break
            piece, mask = best[1], np.ones((block, block), np.float32)
            if x:
                cut = seam(((out[y:y + block, x:x + overlap] - piece[:, :overlap]) ** 2).sum(2))
                mask[:, :overlap] = np.arange(overlap)[None] >= cut[:, None]
            if y:
                cut = seam(((out[y:y + overlap, x:x + block] - piece[:overlap]) ** 2).sum(2).T)
                mask[:overlap] = np.minimum(mask[:overlap], (np.arange(overlap)[None] >= cut[:, None]).T)
            mask = (cv2.GaussianBlur(mask, (0, 0), 1.1) if x or y else mask)[..., None]
            spot = out[y:y + block, x:x + block]
            spot[:] = spot * (1 - mask) + piece * mask
    return out[:h, :w]


class Sheet:
    """The picture being baked, and where a foot is on it."""

    def __init__(self, frame, seed, scale):
        self.frame, self.seed, self.k = frame, seed, PX_PER_FT * scale
        self.w = round((frame["east_ft"] - frame["west_ft"]) * self.k)
        self.h = round((frame["north_ft"] - frame["south_ft"]) * self.k)
        self.img = np.zeros((self.h, self.w, 3), np.float32)
        self.floor_is = None  # of a room: where its floor is, from 0 to 1

    def px(self, points):
        p = np.asarray(points, np.float64)
        return np.stack([(p[..., 0] - self.frame["west_ft"]) * self.k,
                         (self.frame["north_ft"] - p[..., 1]) * self.k], -1)

    def noise(self, size_ft, salt, octaves=3):
        return noise(self.h, self.w, size_ft * self.k, self.seed * 1000 + salt, octaves)

    def wash(self, colour, salt):
        """One colour laid by a brush: uneven, with the rims of dried puddles."""
        tone = 1 + .13 * (self.noise(14, salt, 4) - .5) + .07 * (self.noise(3, salt + 1, 4) - .5)
        for level, n in ((.52, salt + 2), (.6, salt + 3)):
            cloud = self.noise(10, n)
            tone *= 1 - .07 * np.exp(-((cloud - level) / .006) ** 2)
            tone *= 1 - .035 * (cloud > level)
        return np.array(colour, np.float32) * tone[..., None]

    def lay(self, layer, mask):
        self.img = self.img * (1 - mask[..., None]) + layer * mask[..., None]
        if self.floor_is is not None:
            self.floor_is = np.maximum(self.floor_is, mask)

    def grass(self):
        swatches = []
        for name in "ab":
            s = cv2.imread(str(SWATCHES / f"grass-{name}.jpg")).astype(np.float32)
            s = cv2.resize(s, None, fx=self.k / PX_PER_FT, fy=self.k / PX_PER_FT, interpolation=cv2.INTER_AREA)
            swatches += [s[::a, ::b] for a, b in ((1, 1), (-1, -1))]
        block, overlap = round(10 * self.k), round(3 * self.k)
        q = quilt(swatches, self.h, self.w, block, overlap, self.seed)
        # The swatches are dark and lively; under people and houses the grass steps back.
        q = (q - q.mean((0, 1))) * .75 + GRASS
        self.img = q + (self.noise(16, 4)[..., None] - .5) * 16

    def inside_ft(self, outline, salt):
        """How many feet each pixel lies inside an outline whose edge wanders a little."""
        mask = np.zeros((self.h, self.w), np.uint8)
        cv2.fillPoly(mask, [np.round(self.px(outline)).astype(np.int32)], 1)
        far = cv2.distanceTransform(mask, cv2.DIST_L2, 5) - cv2.distanceTransform(1 - mask, cv2.DIST_L2, 5)
        return far / self.k + (self.noise(2, salt) - .5) * 1.5 + (self.noise(11, salt + 7, 2) - .5) * 7

    def earth(self, area, n):
        salt = 100 * (n + 1)
        depth = self.inside_ft(area["outline_ft"], salt)
        edge = np.clip(depth * 3 + .5, 0, 1)
        self.lay(self.wash(EARTH, salt + 1), edge)
        if share := area.get("stones", 0):
            cloud = self.noise(7.7, salt + 11)
            # Stones stay in patches, and along the edge, where no cart rolls over them.
            near = np.exp(-np.maximum(depth, 0) / 3)
            keep = np.clip((cloud - np.quantile(cloud, 1 - share)) * 9, 0, 1)
            keep = np.maximum(keep, np.clip((near - .45) * 1.6, 0, 1) * .8) if share < 1 else keep * 0 + 1
            self.stones(area, depth, keep, salt)

    def stones(self, area, depth, keep, salt):
        rng = np.random.default_rng(self.seed * 1000 + salt + 20)
        paths = [LineString(p) for p in area.get("worn_ft", [])]
        x0, y0, x1, y1 = Polygon(area["outline_ft"]).bounds
        big = cv2.resize(self.img, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)
        ink = np.zeros(big.shape[:2], np.uint8)
        shade = ink.copy()
        mean = STONES.mean(0)
        for cell in cells((x0 - 2, y0 - 2, x1 + 2, y1 + 2), rng):
            shape = Polygon(cell)
            if not shape.is_valid or shape.area < .12:
                continue
            soft = min(.3, math.sqrt(shape.area) * .24)
            stone = shape.buffer(-.07 - soft).buffer(soft, quad_segs=5)
            if stone.is_empty or stone.geom_type != "Polygon":
                continue
            c = stone.centroid
            i, j = (int(v) for v in self.px((c.x, c.y)))
            if not (0 <= i < self.w and 0 <= j < self.h) or depth[j, i] < .6 or rng.random() > keep[j, i]:
                continue
            ring = wobble(stone, rng)
            p = np.round(self.px(ring) * 2 * 8).astype(np.int32)
            worn = max([0.0] + [1 - path.distance(Point(c)) / 5 for path in paths])
            colour = mean + (STONES[rng.integers(len(STONES))] - mean) * .8
            colour = colour * (1 + rng.normal(0, .024)) + worn * 9
            cv2.fillPoly(big, [p], [float(v) for v in colour], cv2.LINE_AA, 3)
            edge_shade(shade, p, stone.exterior.length * self.k * 2 * 8)
            pen(ink, p, rng, self.k / PX_PER_FT)
        big *= (1 - .10 * (cv2.GaussianBlur(shade, (0, 0), 1.2).astype(np.float32) / 255))[..., None]
        line = (ink.astype(np.float32) / 255 * .7)[..., None]
        big = big * (1 - line) + np.array(INK, np.float32) * line
        small = cv2.resize(big, (self.w, self.h), interpolation=cv2.INTER_AREA)
        tone = 1 + .10 * (self.noise(8.7, salt + 12) - .5)
        self.lay(small * tone[..., None], np.clip(depth * 3, 0, 1))

    def along(self, area, name):
        """A painted strip, `<name>.webp`, laid along a line: its left edge on the line's left."""
        strip = cv2.imread(str(SWATCHES / f"{name}.webp"), cv2.IMREAD_UNCHANGED).astype(np.float32)
        strip = np.concatenate([strip, strip[::-1]])  # mirrored, so that its ends meet
        period = strip.shape[0]
        strip = np.concatenate([strip, strip[:1]])  # and once more its first row, to blend the last one into
        line, width = smooth(np.asarray(area["line_ft"], np.float64)), area["width_ft"]
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        east = self.frame["west_ft"] + (xx + .5) / self.k
        north = self.frame["north_ft"] - (yy + .5) / self.k
        best, across, far = np.full((self.h, self.w), np.inf), 0 * east, 0 * east
        done = 0.0
        for (ax, ay), (bx, by) in zip(line[:-1], line[1:]):
            length = math.hypot(bx - ax, by - ay)
            dx, dy = (bx - ax) / length, (by - ay) / length
            t = (east - ax) * dx + (north - ay) * dy
            side = (east - ax) * dy - (north - ay) * dx
            off = np.hypot(side, t - np.clip(t, 0, length))
            near = off < best
            best = np.where(near, off, best)
            across, far = np.where(near, side, across), np.where(near, done + t, far)
            done += length
        per_ft = strip.shape[1] / width
        u = (across / width + .5) * strip.shape[1]
        v = np.mod(-far * per_ft, period)
        got = cv2.remap(strip, u.astype(np.float32), v.astype(np.float32), cv2.INTER_AREA,
                        borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        self.lay(got[..., :3], got[..., 3] / 255 * (best <= width / 2))

    def sea(self, area, n):
        tile = cv2.imread(str(SWATCHES / "sea.webp")).astype(np.float32)
        size = round(SEA_FT * self.k)
        tile = cv2.resize(tile, (size, size), interpolation=cv2.INTER_AREA)
        copies = (self.h // size + 1, self.w // size + 1, 1)
        self.lay(np.tile(tile, copies)[:self.h, :self.w], self.outline(area))

    def chain(self, area):
        """Iron links along a line, one flat, the next on its edge."""
        line, step = LineString(area["line_ft"]), .42
        for i in range(int(line.length / step)):
            a, b = (np.array(line.interpolate(max(0, i * step + d)).coords[0]) for d in (-.12, step + .12))
            (ax, ay), (bx, by) = self.px(a), self.px(b)
            at = (round((ax + bx) * 8), round((ay + by) * 8))  # in sixteenths of a pixel
            half = (round(math.hypot(bx - ax, by - ay) * 8), round((.15 if i % 2 else .05) * self.k * 16))
            turn = math.degrees(math.atan2(by - ay, bx - ax))
            for colour, weight in ((INK, .11), (IRON, .05)):
                cv2.ellipse(self.img, at, half, turn, 0, 360, colour,
                            max(1, round(weight * self.k)), cv2.LINE_AA, 4)


    def ditch(self, area, n):
        """A wet ditch: trodden edges, dark sides and a thread of water."""
        line = np.round(self.px(area["line_ft"]) * 8).astype(np.int32)
        for share, colour, strength in ((1, EARTH, .7), (.68, (96, 112, 120), .75), (.3, (150, 152, 142), .8)):
            mask = np.zeros((self.h, self.w), np.uint8)
            cv2.polylines(mask, [line], False, 255, max(1, round(area["width_ft"] * share * self.k)), cv2.LINE_AA, 3)
            soft = cv2.GaussianBlur(mask, (0, 0), .12 * area["width_ft"] * self.k).astype(np.float32) / 255
            soft = np.clip((soft + (self.noise(1.1, 100 * n + 17) - .5) * .5 - .25) * 5, 0, 1)
            self.lay(self.wash(colour, 100 * n + 18), soft * strength)

    def floor(self, area, n):
        """Beaten earth up to a room's walls, with flat stones showing through it."""
        salt, mask = 100 * n, self.outline(area)
        self.lay(self.wash((150, 172, 186), salt + 1), mask)
        cloud = self.noise(7, salt + 11)
        keep = np.clip((cloud - np.quantile(cloud, 1 - area["stones"])) * 9, 0, 1)
        self.stones(area, np.where(mask > .5, 5.0, -5.0), keep, salt)

    def mud(self, area, n):
        """Wet mud at low water, with water standing in its hollows."""
        mask, cloud = self.outline(area), self.noise(9, 100 * n + 5)
        self.lay(self.wash((120, 134, 140), 100 * n + 1), mask)
        pool = np.clip((cloud - np.quantile(cloud[mask > .5], .72)) * 40, 0, 1)
        self.lay(self.wash((126, 136, 132), 100 * n + 2), pool * mask)
        edge = cv2.morphologyEx((pool > .5).astype(np.float32), cv2.MORPH_GRADIENT, np.ones((3, 3)))
        self.lay(np.ones_like(self.img) * np.array(INK, np.float32), cv2.GaussianBlur(edge, (0, 0), 1) * mask * .8)

    def peat(self, area, n):
        """The floor of a peat cut: black, in long spade marks, with moss sliding back over its edges."""
        mask = np.clip((self.outline(area, .8) + (self.noise(1.6, 100 * n + 3) - .5) * .7 - .5) * 6 + .5, 0, 1)
        self.lay(self.wash((58, 74, 92), 100 * n + 1), mask)
        rows = np.mgrid[0:self.h, 0:self.w][0] / self.k + (self.noise(6, 100 * n + 5) - .5) * 1.2
        cut = np.clip(1 - np.abs(np.mod(rows, 1.7) - .85) / .07, 0, 1) * (self.noise(4, 100 * n + 6) > .42)
        self.lay(np.ones_like(self.img) * np.array((30, 38, 48), np.float32), cut * mask * .8)

    def hole(self, area, n):
        """A square hole, dark to its edge."""
        self.lay(self.wash((24, 30, 36), 100 * n + 1), self.outline(area))

    def pool(self, area, n):
        """Dark standing water, with an inked edge; an outline of more than four corners is rounded."""
        if len(area["outline_ft"]) > 4:
            edge = np.asarray(area["outline_ft"], np.float64)
            for _ in range(3):
                after = np.roll(edge, -1, 0)
                edge = np.stack([edge * .75 + after * .25, edge * .25 + after * .75], 1).reshape(-1, 2)
            area = {**area, "outline_ft": edge}
        mask = self.outline(area)
        self.lay(self.wash((104, 104, 94), 100 * n + 1), mask)
        line = [np.round(self.px(area["outline_ft"]) * 8).astype(np.int32)]
        edge = np.zeros((self.h, self.w), np.uint8)
        cv2.polylines(edge, line, True, 255, max(1, round(.12 * self.k)), cv2.LINE_AA, 3)
        self.lay(np.ones_like(self.img) * np.array(INK, np.float32), edge.astype(np.float32) / 255 * .8)

    def straw(self, area, n):
        """Loose straws over what is there, more of them the larger the `share`."""
        rng, pts = np.random.default_rng(self.seed * 1000 + n), np.array(area["outline_ft"], np.float64)
        (west, south), (east, north) = pts.min(0), pts.max(0)
        over = np.zeros((self.h, self.w, 4), np.float32)
        for _ in range(int((east - west) * (north - south) * 26 * area["share"])):
            x, y = self.px(np.array([west + (east - west) * rng.random(), south + (north - south) * rng.random()]))
            a, size = rng.random() * math.pi, self.k * (.3 + .5 * rng.random())
            ends = np.round(np.array([[x - math.cos(a) * size, y - math.sin(a) * size], [x + math.cos(a) * size, y + math.sin(a) * size]]) * 8)
            tone = 1 + rng.normal(0, .09)
            for colour, wide in ((INK, .11), ((134, 184, 208), .06)):
                cv2.polylines(over, [ends.astype(np.int32)], False, (*(c * tone for c in colour), 255), max(1, round(self.k * wide)), cv2.LINE_AA, 3)
        self.lay(over[..., :3], np.clip(over[..., 3] / 255, 0, 1) * self.outline(area))

    def leaves(self, area, n):
        """Fallen leaves, so that a tree is seen from straight above too."""
        rng, line = np.random.default_rng(self.seed * 1000 + n), LineString(area["line_ft"])
        half = area["width_ft"] / 2
        for _ in range(int((line.length + half) * half * 9)):
            at = np.array(line.interpolate(rng.random(), normalized=True).coords[0])
            turn, far = rng.random() * 2 * math.pi, half * abs(rng.normal(0, .5))
            x, y = self.px(at + far * np.array([math.cos(turn), math.sin(turn)]))
            size, a = self.k * (.2 + .16 * rng.random()), rng.random() * math.pi
            tip, side = np.array([math.cos(a), math.sin(a)]) * size, np.array([-math.sin(a), math.cos(a)]) * size * .45
            p = np.round((np.array([x, y]) + [tip, side, -tip * .8, -side]) * 8).astype(np.int32)
            colour = np.array(LEAVES[rng.integers(len(LEAVES))]) * (1 + rng.normal(0, .08))
            cv2.fillPoly(self.img, [p], [float(v) for v in colour], cv2.LINE_AA, 3)
            cv2.polylines(self.img, [p], True, INK, 1, cv2.LINE_AA, 3)

    def pit(self, area, n):
        x, y = self.px(area["at_ft"])
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        far = np.hypot(xx - x, yy - y) / self.k / area["radius_ft"]
        deep = (96, 104, 98) if area.get("water") else (26, 32, 38)
        tone = 1 - .45 * np.clip((yy - y) / self.k / area["radius_ft"] * -.5 + .5, 0, 1)
        self.lay(self.wash(deep, 100 * n + 1) * tone[..., None], np.clip((1 - far) * 12, 0, 1))

    def outline(self, area, soft_ft=.05):
        mask = np.zeros((self.h, self.w), np.uint8)
        cv2.fillPoly(mask, [np.round(self.px(area["outline_ft"]) * 8).astype(np.int32)], 255, cv2.LINE_AA, 3)
        return cv2.GaussianBlur(mask, (0, 0), max(.3, soft_ft * self.k)).astype(np.float32) / 255

    def boards(self, area, n):
        rng, wide = np.random.default_rng(self.seed * 1000 + n), area.get("board_ft", .9)
        big = cv2.resize(self.wash(BOARD, 100 * n + 1), None, fx=2, fy=2)
        k, ink = self.k * 2, np.zeros(big.shape[:2], np.uint8)
        pts = np.array(area["outline_ft"], np.float64)
        (west, south), (east, north) = pts.min(0), pts.max(0)

        def x(at):
            return (at - self.frame["west_ft"]) * k

        def y(at):
            return (self.frame["north_ft"] - at) * k

        def stroke(a, b, weight):
            t = np.linspace(0, 1, 9)[:, None]
            p = np.array(a) * (1 - t) + np.array(b) * t
            p[1:-1, 0] += rng.normal(0, .018 * k, 7)
            cv2.polylines(ink, [np.round(p * 8).astype(np.int32)], False, weight, max(1, round(k * .03)), cv2.LINE_AA, 3)

        for i in range(int((east - west) / wide) + 1):
            a, b = west + i * wide, min(west + (i + 1) * wide, east)
            low = south - rng.random() * 9
            while low < north:
                top = low + 7 + 6 * rng.random()
                spot = big[int(max(0, y(top))):int(max(0, y(low))), int(x(a)):int(x(b))]
                spot *= np.float32((1 + rng.normal(0, .05)) * (1 + rng.normal(0, .012, 3)))
                stroke((x(a), y(low)), (x(b), y(low)), 210)
                for nail in (.25, .75):
                    for end in (low + .22, top - .22):
                        cv2.circle(ink, (int(x(a + (b - a) * nail)), int(y(end))), max(1, round(k * .03)), 200, -1, cv2.LINE_AA)
                for _ in range(5):
                    gx, gy, long = a + (b - a) * (.15 + .7 * rng.random()), low + (top - low) * rng.random(), 1 + 3 * rng.random()
                    stroke((x(gx), y(gy)), (x(gx), y(min(gy + long, top))), 70)
                low = top
            stroke((x(a), y(south)), (x(a), y(north)), 235)
        line = (ink.astype(np.float32) / 255 * .7)[..., None]
        big = big * (1 - line) + np.array(INK, np.float32) * line
        self.lay(cv2.resize(big, (self.w, self.h), interpolation=cv2.INTER_AREA), self.outline(area))

    def flour(self, area, n):
        """Spilt flour: thick in some places, a dust in others, and swept by feet."""
        cloud = self.noise(5, 100 * n + 3, 5)
        thick = np.clip((cloud - np.quantile(cloud, 1 - area["share"])) * 5, 0, .8)
        speck = np.clip(self.noise(.35, 100 * n + 4, 3) * 1.7 - .25, 0, 1)
        self.lay(np.ones_like(self.img) * np.array(FLOUR, np.float32), thick * speck * self.outline(area, .8))

    def cut(self, area, places, record):
        """A piece of the place's own painted plan, at its own spot or `from_ft` [east, north] away from it."""
        plan = next(p for p in record["plans"] if p["file"] == area["plan"])
        art, f = cv2.imread(str(places / "plans" / plan["file"])).astype(np.float32), plan["frame_ft"]
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32)
        east = self.frame["west_ft"] + (xx + .5) / self.k
        north = self.frame["north_ft"] - (yy + .5) / self.k
        aside = area.get("from_ft", [0, 0])
        u = (east + aside[0] - f["west_ft"]) / (f["east_ft"] - f["west_ft"]) * art.shape[1] - .5
        v = (f["north_ft"] - north - aside[1]) / (f["north_ft"] - f["south_ft"]) * art.shape[0] - .5
        got = cv2.remap(art, u.astype(np.float32), v.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        self.lay(got * area.get("tone", 1), self.outline(area, area.get("soft_ft", .05)))


def smooth(line, times=4):
    """A line with its corners rounded off (Chaikin, 1974); a straight one stays as it is."""
    for _ in range(times if len(line) > 2 else 0):
        a, b = line[:-1], line[1:]
        cut = np.stack([a * .75 + b * .25, a * .25 + b * .75], 1).reshape(-1, 2)
        line = np.concatenate([line[:1], cut[1:-1], line[-1:]])
    return line


def cells(box, rng):
    """Stones of four sizes packed in a box: a power diagram, so that a big one keeps its room."""
    x0, y0, x1, y1 = box
    room, points, radii, grid, cell = (x1 - x0) * (y1 - y0), [], [], {}, 2.2
    big = noise(200, 320, 26, int(rng.integers(1 << 30)), 2)
    for size, (radius, per_ft2) in enumerate(((1.02, .175), (.8, .97), (.58, 3.1), (.44, 5.8))):
        for x, y, r in rng.random((int(room * per_ft2), 3)):
            if size == 0 and big[int(y * 199), int(x * 319)] < .45:
                continue
            x, y, r = x0 + x * (x1 - x0), y0 + y * (y1 - y0), radius * (.93 + .14 * r)
            gx, gy = int(x // cell), int(y // cell)
            around = (k for i in (-1, 0, 1) for j in (-1, 0, 1) for k in grid.get((gx + i, gy + j), ()))
            if any((x - points[k][0]) ** 2 + (y - points[k][1]) ** 2 < ((r + radii[k]) * .97) ** 2 for k in around):
                continue
            grid.setdefault((gx, gy), []).append(len(points))
            points.append((x, y))
            radii.append(r)
    p, r = np.array(points), np.array(radii)
    hull = ConvexHull(np.c_[p, (p ** 2).sum(1) - r ** 2])
    lower = hull.equations[:, 2] < 0
    eq = hull.equations[lower]
    corners = np.c_[-eq[:, 0] / eq[:, 2] / 2, -eq[:, 1] / eq[:, 2] / 2]
    of = {}
    for triangle, corner in zip(hull.simplices[lower], corners):
        for i in triangle:
            of.setdefault(int(i), []).append(corner)
    for i in sorted(of):
        c = np.array(of[i])
        c = c[np.argsort(np.arctan2(c[:, 1] - p[i, 1], c[:, 0] - p[i, 0]))]
        if len(c) >= 3 and np.abs(c - p[i]).max() < 3:
            yield c


def wobble(stone, rng, n=48):
    """The stone's outline as a hand draws it."""
    length, t = stone.exterior.length, np.linspace(0, 1, n, endpoint=False)
    ring = np.array([stone.exterior.interpolate(v * length).coords[0] for v in t])
    a, b, c = rng.random(3) * 2 * np.pi
    wave = np.sin(2 * np.pi * t * 3 + a) + .7 * np.sin(2 * np.pi * t * 5 + b) + .5 * np.sin(2 * np.pi * t * 8 + c)
    out = ring - [stone.centroid.x, stone.centroid.y]
    out /= np.linalg.norm(out, axis=1)[:, None] + 1e-6
    return ring + out * (.028 * min(1, length / 4) * wave)[:, None]


def edge_shade(shade, p, length):
    """A second coat of paint along a stone's lower right edge."""
    low = np.maximum(np.floor(p.min(0) / 8).astype(int) - 3, 0)
    high = np.minimum(np.ceil(p.max(0) / 8).astype(int) + 3, shade.shape[::-1])
    if (high <= low).any():
        return
    whole = np.zeros((high[1] - low[1], high[0] - low[0]), np.uint8)
    lit, at = whole.copy(), (p - low * 8).astype(np.int32)
    cv2.fillPoly(whole, [at], 255, cv2.LINE_AA, 3)
    cv2.fillPoly(lit, [at - np.int32([length * .018, length * .02])], 255, cv2.LINE_AA, 3)
    spot = shade[low[1]:high[1], low[0]:high[0]]
    spot[:] = np.maximum(spot, np.minimum(whole, 255 - lit))


def pen(ink, p, rng, scale):
    """The outline in ink: it breaks off here and there and changes its weight."""
    n, turn = len(p), rng.random() * 2 * np.pi
    weight = 1.6 + 1.5 * (.5 + .5 * np.sin(4 * np.pi * np.arange(n) / n + turn)) + rng.random() * .6
    for i in np.flatnonzero(rng.random(n) >= .03):
        a, b = (tuple(int(v) for v in q) for q in (p[i], p[(i + 1) % n]))
        cv2.line(ink, a, b, 255, max(1, round(weight[i] * scale)), cv2.LINE_AA, 3)


def main():
    args = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    args.add_argument("world", type=Path)
    args.add_argument("place")
    args.add_argument("--scale", type=float, default=1, help="a smaller sheet, for a look")
    args.add_argument("--out", type=Path, help="write it here instead")
    args = args.parse_args()
    places = args.world / "places"
    record = json.loads((places / f"{args.place}.json").read_text())
    model = record["model"]
    target = places / "ground" / model["ground"]
    says = json.loads(target.with_suffix(".json").read_text())
    sheet = Sheet(model["frame_ft"], says["seed"], args.scale)
    if says["base"] == "grass":
        sheet.grass()
    elif says["base"] == "dark":
        sheet.img[:] = DARK
        sheet.floor_is = np.zeros((sheet.h, sheet.w), np.float32)
    else:
        sheet.img = sheet.wash(EARTH, 1)
    for n, area in enumerate(says["areas"]):
        match area["kind"]:
            case "earth":
                sheet.earth(area, n)
            case "road" | "water" as strip:
                sheet.along(area, strip)
            case "chain":
                sheet.chain(area)
            case "sea" | "ditch" | "boards" | "flour" | "floor" | "leaves" | "pit" | "straw" | "mud" | "peat" | "pool" | "hole" as kind:
                getattr(sheet, kind)(area, n + 1)
            case "cut":
                sheet.cut(area, places, record)
            case other:
                raise SystemExit(f"areas.{n}: no such kind as {other}")
    out = args.out or target
    img = sheet.img if sheet.floor_is is None else np.dstack([sheet.img, np.minimum(sheet.floor_is, 1) * 255])
    cv2.imwrite(str(out), np.clip(img, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 82])
    print(f"{out}: {sheet.w} by {sheet.h}, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
