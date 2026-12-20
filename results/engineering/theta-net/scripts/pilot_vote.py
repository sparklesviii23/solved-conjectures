# (c) 2026 Vlad-Andrei Pomirleanu
"""Combine fixed-state chart decisions without additional optimization or fitting."""

from pilots import begin, record
from inputs import read
from pilot_chains import pooled


def evaluate():
    base = "results/development/"
    states = read(base + "orientation01.json")["by_state"] | {
        "timed": read(base + "orientation60.json")["candidates"]
    }
    analysis = []
    for weight in (0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05, 0.06):
        for hand in (0.0, 0.01):
            results = {}
            for key, by_task in states.items():
                results[key] = {}
                for task, g in by_task.items():
                    rows = {"short": [], "medium": [], "val": []}
                    for z in g["observations"]:
                        near, coarse, raw, margin = z["features"]
                        score = near + weight * coarse + 0.18 * raw + hand * margin
                        q = z["signs"][int(score < 0.0)]
                        part = "val" if z["fold"] == -1 else "short" if z["n"] <= 85 else "medium"
                        rows[part].append(q)
                    results[key][task] = {part: pooled(v) for part, v in rows.items() if v}
            analysis.append(dict(angle=weight, hand=hand, states=results))
    record(
        "orientation02",
        dict(
            grid=analysis,
            explanation="Downweight the centroid vote. A repeated input with twelve realizations changed the validation fraction by twelve entries. Retain the distinct-input counts.",
        ),
    )


if __name__ == "__main__":
    begin()
    evaluate()
