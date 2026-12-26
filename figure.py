"""Two reset menus approximating the continuous mixture."""

import json
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "text.color": "#16304A",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#8DA1AF",
        "axes.labelcolor": "#16304A",
        "xtick.color": "#254960",
        "ytick.color": "#254960",
    }
)
fig, (left, right) = plt.subplots(1, 2, figsize=(8.8, 3.15), layout="constrained")
trials = json.load(open("trial.json"))
a = np.linspace(1, 7, 900)
x = np.linspace(0, 5, 900)
left.plot(
    a, 1 - 1 / a**2, color="#536879", ls="--", alpha=0.85, lw=1.7, label="Continuous"
)
right.axhline(0, color="#536879", ls="--", alpha=0.85, lw=1.7)
for key, c in [("2", "#A9461D"), ("4", "#00685E")]:
    s, w = np.array(trials[key]).T / 1.0e8
    w = w / w.sum()
    left.step(
        np.r_[1, s, 7],
        np.r_[0, np.cumsum(w), 1],
        where="post",
        color=c,
        lw=2,
        label=key + " rates",
    )
    q = sum(b * (1 + x * p / 2) * np.exp((1 - p) * x) for b, p in zip(w, s))
    right.plot(x, q - 1, color=c, lw=2)
for ax, title, xlabel in zip(
    (left, right),
    ("A    Distribution of √rate", "B    Relative success error"),
    ("Rate parameter  s", "Target distance  x"),
):
    ax.grid(axis="y", color="#E0E8EB")
    ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=int(ax == right)))
    ax.set_title(title, pad=10)
    ax.set_xlabel(xlabel)
left.set_xlim(1, 7)
right.set_xlim(0, 5)
left.legend(frameon=False, loc="lower right")
fig.savefig("search.png", dpi=225)
