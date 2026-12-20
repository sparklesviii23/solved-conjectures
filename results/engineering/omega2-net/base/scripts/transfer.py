"""Development control for a decrease in input size. No test cases are used."""

import argparse
import json

from omega import benchmark
from omega.runtime import load


def short_control(task):
    if task != "R1":
        raise ValueError(task)
    training = load(task)["train"]
    return dict(
        train=[x for x in training if x["N"] > 70], val=[x for x in training if x["N"] <= 70]
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=float, default=30)
    p.add_argument("--device", default="metal")
    args = p.parse_args()
    if args.seconds <= 0:
        p.error("Positive validation budget required")
    benchmark.load = short_control
    record = benchmark.run(args.device, "R1", 0, development=args.seconds)
    record["split"] = "development subset of R1 training with N at most 70"
    print(json.dumps(record, allow_nan=False))
