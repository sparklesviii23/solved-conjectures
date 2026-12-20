# (c) 2026 Vlad-Andrei Pomirleanu
"""Assess signs and support on the validation registers at the actual selection cadence."""

from pathlib import Path
import numpy as np
from omega.runtime import setup
from theta.model import prepare
from theta.config import Config
from pilots import begin, record
from pilot_charts import charts
from grouping import grouped
from inputs import read
from register import CALIBRATION
import sys


def main(name, base):
    o = setup("metal")
    results = {}
    for task in ("R1", "Scratch"):
        cfg = Config()
        file = Path(base) / (task + "_Theta-Net_0")
        trial = read(file / "result.json")
        assert trial["split"] == "val" and trial["lock"] is None
        w = o.convert(dict(np.load(file / "weights.npz")))
        prior = read(CALIBRATION)["by_task"][task]["logit"]
        rows = []
        for r in grouped(task, "val"):
            b = prepare(r["entries"][0], task, cfg)
            cell = charts(o, w, b, prior, cfg, r, task)
            cell["seams"] = int(b["weld"].sum()) // 2
            rows.append(cell)
        results[task] = dict(observations=rows, weights=trial["weights"])
    record(name, dict(candidates=results))


if __name__ == "__main__":
    begin()
    main(sys.argv[1], sys.argv[2])
