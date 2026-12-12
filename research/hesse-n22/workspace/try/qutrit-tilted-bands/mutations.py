"""Rejection tests for scalar, matrix and coverage errors."""

import sys, json, copy, io, contextlib
from pathlib import Path
from fractions import Fraction as F

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from verify import coverage, checker, verify_sos


def reject(label, f, *args):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            f(*args)
    except (AssertionError, ArithmeticError):
        print("Rejected", label, flush=True)
        return
    raise AssertionError("Accepted " + label)


def main():
    checker.STARDATA[0] = here / "rule.json"
    cert = json.loads((here / "co7_1e.json").read_text())
    # First coordinate multiplies the identity and cancels in cyclic centering.
    _, generators = verify_sos.GE.class_generators(2)
    assert not any(generators[0].values())
    print("Control: coordinate 0 has identically zero Gram polynomial")
    for i in [1, -1]:
        a = copy.deepcopy(cert)
        a["x"][i] = str(F(a["x"][i]) + F(1, 10**6))
        reject("rule coordinate " + str(i), verify_sos.verify, a)
    for x in [-1, 1]:
        a = copy.deepcopy(cert)
        a["blocks"][0]["Q"][0][0][0] = str(x)
        reject("Gram diagonal " + str(x), verify_sos.verify, a)
    data = [
        json.loads(path.read_text()) for path in sorted((here / "bands").glob("*.json"))
    ]
    pieces = [tuple(F(d[k]) for k in ("v", "ml", "mh")) for d in data]
    coverage(pieces)
    for i in range(len(data)):
        try:
            coverage(pieces[:i] + pieces[i + 1 :])
        except AssertionError:
            continue
        raise AssertionError(i)
    print("Rejected all", len(data), "single band removals", flush=True)
    d = next(x for x in data if F(x["ml"]) == F(43, 100))
    for sign in (-1, 1):
        a = copy.deepcopy(d)
        for row in a["values"]:
            row[0] += sign * a["scale"]
        reject("row shift " + str(sign), checker.verify, a)
    a = copy.deepcopy(d)
    a["K"] = "0"
    reject("removal of Givens gain", checker.verify, a)
    a = copy.deepcopy(d)
    a["v"] = "3/4"
    reject("substitution of 3/4", checker.verify, a)


if __name__ == "__main__":
    main()
