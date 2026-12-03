"""Retest the archived lower profile after a localized high-trace charge adjustment."""
from fractions import Fraction as F
from pathlib import Path
from bands.continuation import candidate
from joint.inherited import inherited
import json
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "qutrit-moment-profile/coupling/high_143-200_3887-12500_8-25.json"


def main():
    ml, mh, credit = map(F, sys.argv[1:])
    data = candidate(json.loads(SOURCE.read_text()), ml, mh, pinched=True, local=True)
    table = data["tables"]["ordinary"]
    last = len(data["S"])-1
    for (i, j), numbers in zip(table["nodes"], table["values"], strict=True):
        if j == last:
            numbers[0] -= round(credit * data["scale"])
    with inherited():
        from bands.band_checker import verify_profile
        v, ml, mh, scope = verify_profile(data)
    name = "_".join(str(x).replace("/", "-") for x in (v, ml, mh, scope))
    (HERE / f"{name}.json").write_text(json.dumps(data, separators=(",", ":"))+"\n")


if __name__ == "__main__":
    main()
