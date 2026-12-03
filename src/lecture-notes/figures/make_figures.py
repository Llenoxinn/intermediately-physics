"""Generates the matplotlib figures used by the lecture notes.

Run:  python make_figures.py   (writes PDFs next to this script)
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
EQ = "#1f5fa8"      # equipotentials: blue, dashed (as on the slides)
FL = "#c4561a"      # field lines: orange/red
plt.rcParams.update({"font.size": 9, "font.family": "serif", "mathtext.fontset": "cm"})


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight")
    plt.close(fig)


def point_charge():
    fig, ax = plt.subplots(figsize=(3.4, 3.4))
    for r in (0.5, 0.8, 1.2, 1.7, 2.3):
        ax.add_patch(plt.Circle((0, 0), r, fill=False, ls="--", color=EQ, lw=1.1))
    for th in np.linspace(0, 2 * np.pi, 13)[:-1]:
        ax.annotate("", xy=(2.6 * np.cos(th), 2.6 * np.sin(th)),
                    xytext=(0.15 * np.cos(th), 0.15 * np.sin(th)),
                    arrowprops=dict(arrowstyle="-|>", color=FL, lw=1.0))
    ax.plot(0, 0, "o", ms=9, color="#d9534f")
    ax.text(0, 0, "+", ha="center", va="center", color="white", fontsize=8, weight="bold")
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2.8, 2.8); ax.set_aspect("equal"); ax.axis("off")
    save(fig, "equi_point.pdf")


def trace(charges, start, n=2500, h=0.01, bound=(3.2, 2.2)):
    """Trace a field line from `start` along E (charges = [(q, x, y), ...])."""
    pts = [start]; p = np.array(start, float)
    for _ in range(n):
        E = np.zeros(2)
        for q, cx, cy in charges:
            d = p - np.array([cx, cy]); r = np.hypot(*d)
            if r < 0.12 and q < 0:
                return np.array(pts)
            E += q * d / r**3
        E /= np.hypot(*E)
        p = p + h * E
        pts.append(p.copy())
        if abs(p[0]) > bound[0] or abs(p[1]) > bound[1]:
            break
    return np.array(pts)


def arrow_on(ax, line, frac=0.5):
    i = max(1, min(len(line) - 2, int(len(line) * frac)))
    ax.annotate("", xy=line[i + 1], xytext=line[i],
                arrowprops=dict(arrowstyle="-|>", color=FL, lw=0.9))


def dipole(sign2=-1, name="equi_dipole.pdf"):
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    x = np.linspace(-3, 3, 400); y = np.linspace(-2, 2, 300)
    X, Y = np.meshgrid(x, y)
    a = 1.0
    r1 = np.hypot(X - a, Y); r2 = np.hypot(X + a, Y)
    V = 1 / r1 + sign2 / r2          # +1 at x=+a, sign2 at x=-a
    levels = [-3, -2, -1.2, -0.6, -0.25, 0.25, 0.6, 1.2, 2, 3]
    ax.contour(X, Y, np.clip(V, -6, 6), levels=levels, colors=EQ, linestyles="--", linewidths=1.0)
    charges = [(1.0, a, 0.0), (float(sign2), -a, 0.0)]
    for t in np.linspace(0, 2 * np.pi, 15)[:-1]:
        line = trace(charges, (a + 0.13 * np.cos(t), 0.13 * np.sin(t)))
        ax.plot(line[:, 0], line[:, 1], color=FL, lw=0.9)
        arrow_on(ax, line, 0.3)
    ax.plot([a], [0], "o", ms=8, color="#d9534f"); ax.text(a, 0, "+", color="white", ha="center", va="center", fontsize=7, weight="bold")
    ax.plot([-a], [0], "o", ms=8, color="#1f77b4"); ax.text(-a, 0, "$-$", color="white", ha="center", va="center", fontsize=7, weight="bold")
    ax.set_xlim(-3, 3); ax.set_ylim(-2, 2); ax.set_aspect("equal"); ax.axis("off")
    save(fig, name)


def plates():
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    ax.add_patch(plt.Rectangle((-0.12, -1.6), 0.12, 3.2, color="#444"))
    ax.add_patch(plt.Rectangle((4.0, -1.6), 0.12, 3.2, color="#444"))
    for y in np.linspace(-1.4, 1.4, 8):
        ax.text(-0.45, y, "+", ha="center", va="center", color="#d9534f", fontsize=9)
        ax.text(4.55, y, "$-$", ha="center", va="center", color="#1f5fa8", fontsize=9)
        ax.annotate("", xy=(3.95, y), xytext=(0.05, y), arrowprops=dict(arrowstyle="-|>", color=FL, lw=0.9))
    volts = [100, 75, 50, 25, 0]
    for i, v in enumerate(volts):
        x = 0.0 + i * 1.0
        ax.plot([x, x], [-1.5, 1.5], ls="--", color=EQ, lw=1.1)
        ax.text(x, 1.7, f"{v} V", ha="center", fontsize=9, color=EQ)
    ax.set_xlim(-0.9, 4.9); ax.set_ylim(-1.9, 2.1); ax.axis("off")
    save(fig, "equi_plates.pdf")


def conductor_equip():
    """Two equal like charges: equipotential lines 'peanut' shape."""
    fig, ax = plt.subplots(figsize=(4.4, 3.0))
    x = np.linspace(-3, 3, 400); y = np.linspace(-2, 2, 300)
    X, Y = np.meshgrid(x, y); a = 1.0
    V = 1 / np.hypot(X - a, Y) + 1 / np.hypot(X + a, Y)
    ax.contour(X, Y, V, levels=[0.7, 0.9, 1.2, 1.7, 2.6], colors=EQ, linestyles="--", linewidths=1.0)
    ax.plot([a, -a], [0, 0], "o", ms=8, color="#1f77b4")
    ax.text(a, 0, "$-$", color="white", ha="center", va="center", fontsize=7)
    ax.text(-a, 0, "$-$", color="white", ha="center", va="center", fontsize=7)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "equi_like.pdf")


if __name__ == "__main__":
    point_charge()
    dipole(-1, "equi_dipole.pdf")
    plates()
    conductor_equip()
    print("figures written to", HERE)
