# (c) 2026 Vlad-Andrei Pomirleanu
"""Bidirectional arithmetic probes before enrollment."""

from pilots import begin, record
from compare import fit, run, ENGINES, MODES, CASES
from omega.parity import compare
from inputs import read
import numpy as np
from pathlib import Path
import sys


def probe(name, repeat):
    path = Path(".cache") / name
    path.mkdir()
    fit(path)
    for device in ENGINES:
        for mode in MODES:
            run(path, device, mode, repeat)
    rows = []
    for mode in MODES:
        for case in CASES:
            get = lambda d: dict(np.load(path / f"{mode}_{d}_{case}.npz"))
            values = {k: get(k) for k in ENGINES}
            sig = {
                d: read(path / f"{mode}_{d}.json")["records"][case]["signatures"] for d in ENGINES
            }
            worst = 0.0
            for src in ENGINES:
                for dst in ENGINES:
                    if src == dst:
                        continue
                    r = compare(values[src], values[dst])
                    err = max(r["outputs"].values())
                    g = r["max_gradient"]
                    rows.append(
                        dict(
                            mode=mode,
                            case=case,
                            src=src,
                            dst=dst,
                            output=err,
                            gradient=g,
                            outputs=r["failed_outputs"],
                            parameters=r["failed_gradients"],
                            max_parameter=max(r["gradients"], key=r["gradients"].get),
                            max_output=max(r["outputs"], key=r["outputs"].get),
                            identical=len(set(sig[src])) == 1,
                            passed=r["pass_strict"],
                        )
                    )
                    worst = max(worst, g, err)
            print("maximum", mode, case, "%.4g" % worst, flush=True)
    record(name, dict(training=read(path / "fit.json"), repeats=repeat, comparisons=rows))


if __name__ == "__main__":
    begin()
    probe(sys.argv[1], int(sys.argv[2]))
