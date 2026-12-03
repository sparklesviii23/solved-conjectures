#!/usr/bin/env python3
"""Measure exact remaining factorization defects in a pinned primal witness."""

from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.with_name("flag-sos-engine-v2")))

from model_v2 import canonical, moment_name
from model_v3 import base_model


def defects(document):
    model = base_model(Fraction(document["v"]), document["mode"])
    moments = {name: Fraction(value) for name, value in document["certificate"]["moments"].items()}
    results = []
    for name, monomial in model["monomials"].items():
        labels = {label for _, *indices in monomial for label in indices}
        if len(labels) < 2:
            continue
        first, *others = sorted(labels)
        for size in range(len(others)):
            for group in combinations(others, size):
                left, right = [], []
                subset = {first, *group}
                for term in monomial:
                    support = set(term[1:])
                    if support <= subset:
                        left.append(term)
                    elif support.isdisjoint(subset):
                        right.append(term)
                    else:
                        break
                else:
                    factors = tuple(sorted(moment_name(canonical(tuple(side))) for side in (left, right)))
                    if all(factor in moments for factor in factors):
                        a, b = factors
                        defect = moments[name] - moments[a] * moments[b]
                        scale = model["bounds"][a] * model["bounds"][b]
                        if defect:
                            results.append((name, a, b, defect, abs(defect) / scale))
    return sorted(set(results), key=lambda row: (-row[-1], *row[:3]))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("primal", type=Path)
    parser.add_argument("--top", type=int, default=10)
    args = parser.parse_args()
    document = json.loads(args.primal.read_text())
    print(f"{document['mode']} v={document['v']}")
    for joint, a, b, defect, scale in defects(document)[:args.top]:
        print(f"{joint} - ({a})({b}) = {defect} "
              f"(~{float(defect):.9g}, normalized {float(scale):.9g})")


if __name__ == "__main__":
    main()
