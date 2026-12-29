#!/usr/bin/env python3
"""Builds the photocopied chart and the true rates behind it.

  make_scan.py            redraw the scan from true_curves.json
  make_scan.py SEED       search for new curves, then draw

Not run by the graders (the scan is committed). Needs numpy, scipy,
matplotlib and pillow.

The curves are random but must pass fairness rules, so a careful person can
follow every line: lines cross at a clear angle, no third line runs through a
crossing, and lines are well apart at the start and at each reading date.
"""
import io, json, sys
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

HERE = Path(__file__).resolve().parent
BRANCHES = ["Bomet", "Garissa", "Kericho", "Kisii", "Kitale", "Kitengela", "Machakos", "Nakuru", "Nyeri", "Thika"]
W, H, TOP = 9.6, 6.75, 16.0            # plot size in inches, top of y axis in %
T = np.linspace(0, 48, 1201)           # months since December 2020
READ = {"2021": 12, "2022": 24, "2023": 36, "2024": 48}
MIN_ANGLE, MIN_CLEAR, MIN_GAP = 14.0, 0.24, 0.42   # degrees, % points, % points


def curve(rng):
    y = rng.uniform(5.5, 9.5) + rng.uniform(-.06, .06) * (T - 24)
    for per in (rng.uniform(40, 80), rng.uniform(22, 36), rng.uniform(15, 22)):
        y = y + rng.uniform(.7, 1.0) * (per / 17) * np.sin(2 * np.pi * T / per + rng.uniform(0, 2 * np.pi))
    return y


def ok_with(y, others):
    if y.min() < .8 or y.max() > 14.8: return False
    idx = [0] + [int(round(m / 48 * 1200)) for m in READ.values()]
    sy = np.gradient(y, T) * (H / TOP) / (W / 48)
    for o in others:
        d = y - o
        if np.abs(d[idx]).min() < MIN_GAP: return False
        cr = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]
        so = np.gradient(o, T) * (H / TOP) / (W / 48)
        for c in cr:
            if abs(np.degrees(np.arctan(sy[c]) - np.arctan(so[c]))) < MIN_ANGLE: return False
        near = np.abs(d) < .18                       # close only while crossing
        for k in np.where(near)[0]:
            if len(cr) == 0 or np.abs(cr - k).min() > 45: return False
    lines = others + [y]
    for i in range(len(lines)):
        for j in range(i):
            d = lines[i] - lines[j]
            for c in np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0]:
                for k, z in enumerate(lines):
                    if k not in (i, j) and abs(z[c] - lines[i][c]) < MIN_CLEAR: return False
    return True


def search(seed):
    rng = np.random.default_rng(seed)
    while True:
        lines, tries = [], 0
        while len(lines) < len(BRANCHES) and tries < 6000:
            tries += 1
            y = curve(rng)
            if ok_with(y, lines): lines.append(y)
        if len(lines) == len(BRANCHES): break
    order = rng.permutation(len(BRANCHES))
    return {b: [round(float(v), 3) for v in lines[order[i]][::10]] for i, b in enumerate(BRANCHES)}


def draw(curves, out):
    fig = plt.figure(figsize=(11.7, 8.27), dpi=200)
    ax = fig.add_axes([1.35 / 11.7, .75 / 8.27, W / 11.7, H / 8.27])
    for b, v in curves.items():
        ax.plot(np.linspace(0, 48, len(v)), v, color="0.12", lw=1.15)
        ax.annotate(b, (0, v[0]), xytext=(-6, 0), textcoords="offset points", ha="right", va="center", fontsize=9)
    ax.set_xlim(0, 48); ax.set_ylim(0, TOP); ax.set_yticks(range(0, 17, 2)); ax.yaxis.tick_right()
    ax.set_yticks(range(17), minor=True); ax.grid(axis="y", which="both", color="0.72", lw=.5)
    ax.set_xticks(list(range(0, 49, 12)), ["Dec 2020", "Dec 2021", "Dec 2022", "Dec 2023", "Dec 2024"])
    ax.grid(axis="x", color="0.72", lw=.5); ax.set_axisbelow(True)
    ax.set_title("Kifaru Ridge Credit   |   Board pack, page 9   |   Loans more than 30 days late, % of branch portfolio", fontsize=10)
    b = io.BytesIO(); fig.savefig(b, format="png"); plt.close(fig)
    g = np.asarray(Image.open(b).convert("L").rotate(.5, fillcolor=255, resample=Image.BICUBIC), float)
    h, w = g.shape; rng = np.random.default_rng(5); y, x = np.mgrid[0:h, 0:w].astype(float)
    g = map_coordinates(g, [y + 8 * np.sin(2 * np.pi * x / w * 1.2 + .5), x + 4 * np.sin(2 * np.pi * y / h * .8)], order=1, mode="nearest")
    g = gaussian_filter(g, .8)
    g = 255 - (255 - g) * .85 - 12 - 20 * (x / w) ** 4 + rng.normal(0, 7, g.shape)
    Image.fromarray(np.clip(g, 0, 255).astype("uint8")).save(out, quality=75)


if __name__ == "__main__":
    p = HERE / "true_curves.json"
    if len(sys.argv) > 1: p.write_text(json.dumps(search(int(sys.argv[1]))) + "\n")
    draw(json.loads(p.read_text()), HERE.parent / "environment" / "data" / "board_pack_p9_photocopy.jpg")
