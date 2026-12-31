#!/usr/bin/env python3
"""Replay the dyadic enumeration. Use --full for both P1 cross-checks."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import os
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
CXX = os.environ.get("CXX", "c++")
# Published counts of fixed points of H^p for prime p, checked against
# Graham, data/whole-plane.txt. For p=37, test the Galias--Tucker value.
EXPECTED = {3: 2, 5: 2, 7: 30, 11: 156, 13: 418, 17: 2824, 19: 6918,
            23: 44392, 29: 717462, 31: 1818338, 37: 29576766}


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def run(*args, **kw):
    return sp.check_output(args, cwd=HERE, text=True, **kw)


def integer_row(row):
    fields = row.split()
    names = "period dyadic nodes linear_steps retries pruned rejected strict ties".split()
    require(fields[::2] == names and len(fields) == 2*len(names), row)
    data = dict(zip(names, map(int, fields[1::2])))
    p = data["period"]
    require(data["dyadic"] == 46 and data["ties"] == 2, row)
    require(min(data.values()) >= 0 and data["nodes"] % 2 == 1, row)
    require(data["strict"] * p + 2 == EXPECTED[p], row)
    return data


def directed_row(out, count):
    rows = out.splitlines()
    require(len(rows) == 5 and "slice" not in rows[0], out)
    labels = rows[2].split()
    require(labels[::2] == ["p", "strict", "ambiguous", "rejected", "pruned"], out)
    p, strict, ambiguous, rejected, pruned = map(int, labels[1::2])
    require((p, strict, ambiguous) == (37, count, 2), out)
    result = dict(zip(rows[1].split(), rows[3].split()))
    for key in ["sinks", "unproved", "edge", "cut", "dropped", "in_empty", "arb"]:
        require(int(result[key]) == 0, out)
    require(int(result["period"]) == 37 and int(result["nodes"]) > 0, out)
    require(int(result["found"]) == int(result["saddles"]) == strict+ambiguous+rejected, out)
    return int(result["nodes"])


def verify(work, full):
    compiler = run(CXX, "--version").splitlines()[0]
    print(compiler)
    binary = work / "dyadic"
    run(CXX, "-std=c++20", "-O3", "dyadic.cpp", "-o", binary)
    for p in EXPECTED:
        row = run(binary, str(p)).strip()
        print(row, flush=True)
        data = integer_row(row)
        require(data["period"] == p, "wrong period")
    count = data["strict"]
    print(f"Period 37 cycles {count}. Fixed points of H^37 {37*count+2}.")
    for mode in ("MAXIMUM", "MINIMUM"):
        record = directed_row((HERE / (mode + ".txt")).read_text(), count)
        if full:
            other = work / mode
            run(CXX, "-std=c++17", "-O3", "-fno-fast-math", "-frounding-math",
                "-ffp-contract=off", "-D" + mode, "extrema.cpp", "-o", other)
            ops = run(other, "selftest", "20000")
            checks = run(sys.executable, "-I", "p1-selftest.py", input=ops)
            require("all correct" in checks and len(ops.splitlines()) >= 160000, "arithmetic")
            print(mode, checks.splitlines()[-1], flush=True)
            out = run(other, "7", "5", "3", "10", "37", "37")
            nodes = directed_row(out, count)
            print(f"{mode} replay {nodes} nodes. Saved run {record} nodes.", flush=True)
        else:
            print(f"{mode} saved run {record} nodes. Use --full to recompute.")
    print("PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help=__doc__)
    with TemporaryDirectory() as work:
        verify(Path(work), parser.parse_args().full)
