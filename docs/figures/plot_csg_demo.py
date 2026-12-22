"""Render the ASCII output of csg_demo as a figure.

Usage:
    csg_demo > demo_out.txt
    python docs/figures/plot_csg_demo.py demo_out.txt docs/figures/csg_demo.png
"""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, Rectangle

src, out = sys.argv[1], sys.argv[2]
lines = open(src).read().splitlines()[3:]          # skip the 3 point queries
rows = [l.ljust(100)[:100] for l in lines if l.strip() != "" or len(l) == 100][:60]
assert len(rows) == 60, len(rows)
grid = np.array([[c == "X" for c in r] for r in rows])[::-1]   # program prints top row first
nx, ny = 100, 60
x1, x2, y1, y2 = -1.0, 1.0, -1.6, 1.6
xs = np.linspace(x1, x2, nx); ys = np.linspace(y1, y2, ny)
dx = (x2 - x1) / (nx - 1); dy = (y2 - y1) / (ny - 1)

fig, ax = plt.subplots(figsize=(4.6, 6.2), dpi=160)
ax.imshow(grid, origin="lower", cmap=ListedColormap(["#ffffff", "#2a5ca8"]),
          extent=(x1 - dx/2, x2 + dx/2, y1 - dy/2, y2 + dy/2), interpolation="nearest")
ref = dict(fill=False, lw=0.9, ls="--", ec="#6b6b6b")
ax.add_patch(Circle((0, 0), 1.06, **ref)); ax.add_patch(Circle((0, 0), 0.65, **ref))
ax.add_patch(Rectangle((-1, -1), 2, 2, **ref)); ax.add_patch(Rectangle((-0.1, -1.5), 0.2, 3.0, **ref))
ax.set_aspect("equal"); ax.set_xlim(x1 - dx/2, x2 + dx/2); ax.set_ylim(y1 - dy/2, y2 + dy/2)
ax.set_xlabel("x"); ax.set_ylabel("y")
for s in ax.spines.values(): s.set_color("#9a9a9a")
ax.tick_params(colors="#444444", labelsize=8)
ax.set_title("((Circle ∩ Rectangle) ∪ Rectangle) − Circle\n"
             "inside() sampled on the 100×60 grid of csg_demo", fontsize=9, color="#222222")
fig.text(0.5, 0.015, "blue: inside   dashed: primitive outlines (reference)", ha="center",
         fontsize=7.5, color="#444444")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(out); print("inside cells:", int(grid.sum()), "of", grid.size)
