import argparse
from pathlib import Path

from matplotlib.figure import Figure
import numpy as np


def trajectory(h, steps):
    points = [np.array([2., 1.])]
    for _ in range(steps):
        x, y = points[-1]
        points.append(points[-1] - h*np.array([x, 4*y]))
    return np.array(points)


def draw(field, points, limits, output):
    x0, x1, y0, y1 = limits
    if not (x0 < x1 and y0 < y1 and np.isfinite(points).all()):
        raise ValueError("Invalid bounds or coordinates")
    if np.any(points < [x0, y0]) or np.any(points > [x1, y1]):
        raise ValueError("Iteration outside plot")
    x, y = np.meshgrid(np.linspace(x0, x1, 301), np.linspace(y0, y1, 301))
    fig = Figure(figsize=(7, 5), layout="constrained")
    ax = fig.subplots()
    lines = ax.contour(x, y, np.ma.masked_invalid(field(x,y)), 12, cmap="viridis")
    ax.clabel(lines, fontsize=8)
    ax.plot(*points.T, "o-", color="#b54708", markersize=4, label="Iterates")
    ax.scatter(*points[0], marker="s", color="#172554", label="Start", zorder=4)
    ax.scatter(*points[-1], marker="*", s=120, color="#991b1b", label="End", zorder=5)
    ax.set(xlabel="x", ylabel="y", aspect="equal", xlim=(x0,x1), ylim=(y0,y1))
    ax.legend()
    with output.open("xb") as stream:
        fig.savefig(stream, format="svg")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    path = trajectory(0.4, 8)
    def energy(x, y):
        return (x*x+4*y*y)/2
    np.testing.assert_allclose(path[:, 1], (-0.6)**np.arange(9))
    np.testing.assert_allclose(abs(trajectory(0.5, 8)[:,1]), 1)
    assert np.all(np.diff(energy(*path.T)) < 0)
    draw(energy, path, (-2.2,2.2,-1.45,1.45), args.output)
    print("energy", energy(*path.T))
