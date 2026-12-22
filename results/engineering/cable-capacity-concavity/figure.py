"""Draws figure.pdf and figure.png: capacity minus the chord between two launch profiles. Needs numpy and matplotlib."""
import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

n, spans, c = 79, 12, 42846e-9          # 40 channels, 39 empty bins
x = np.linspace(-1, 1, n)
peak = 10**(.15*np.exp(-x**2/.02))      # 1.5 dB gain peak per amplifier
top = sorted(range(0, n, 2), key=lambda k: -peak[k])[:4]


def profile(weight):
    p = np.zeros(n); p[::2] = 100; p[top] = weight
    return p/p.sum()


def capacity(p, a):
    S, W = p.copy(), np.zeros(n)
    for _ in range(spans):
        S, W = S*a, (W + c)*a
        g = 1/(S.sum() + W.sum()); S, W = S*g, W*g
    return np.log2(1 + S/W).sum()/40


ink = "#222222"
plt.rcParams.update({"font.size": 9, "text.color": ink, "axes.labelcolor": ink, "axes.edgecolor": "#bbbbbb",
                     "xtick.color": ink, "ytick.color": ink})
fig, ax = plt.subplots(figsize=(5.6, 3.1), layout="constrained")
t = np.linspace(0, 1, 201); p, q = profile(40), profile(300)
for a, colour, style, name, at in ((np.ones(n), "#257de0", "-", "Flat gain", (.66, .055)),
                                   (peak, "#f47230", "--", "1.5 dB gain peak per amplifier", (.27, -.036))):
    y = np.array([capacity((1-s)*p + s*q, a) for s in t]); gap = y - ((1-t)*y[0] + t*y[-1])
    ax.plot(t, gap, color=colour, lw=2, ls=style, label=name); ax.text(*at, name)
    print(f"{name}: ends {y[0]:.4f} and {y[-1]:.4f}, middle {y[100]:.4f}, gap in the middle {gap[100]:+.4f} bits; smallest gap {gap.min():+.4f}")
ax.axhline(0, color="#777777", lw=1)
ax.set_ylim(-.04, .085); ax.set_xlabel("Position on the line from profile p (0) to profile q (1)")
ax.set_ylabel("Capacity minus chord\n(bits per channel, average)")
ax.legend(frameon=False, loc="upper right", fontsize=8)
ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color="#e8e8e8", lw=.6); ax.set_axisbelow(True)
fig.savefig("figure.pdf", metadata={"CreationDate": None}); fig.savefig("figure.png", dpi=200)
