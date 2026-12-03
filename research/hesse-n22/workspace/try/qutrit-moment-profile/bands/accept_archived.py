"""Rationalize and replay an archived-method planted-qubit proposal."""
import argparse
import sys
from fractions import Fraction
from pathlib import Path

from search_archived import BASELINE, HERE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--pad", type=Fraction, default=Fraction(1, 50000))
    parser.add_argument("--collect", action="store_true")
    args = parser.parse_args()
    script = BASELINE / "independent" / "round_profile.py"
    sys.path.insert(0, str(script.parent))
    environment = {"__file__": str(script), "__name__": "archived_acceptance"}
    declaration = "P=[str(F(i,3*(len(d['P'])-1))) for i in range(len(d['P']))]"
    code = script.read_text()
    assert code.count(declaration) == 1
    code = code.replace(
        declaration,
        "P=[str(F(round(p*scale),scale)) for p in d['P']]; P[0]='0'; P[-1]='1/3'",
    )
    exec(compile(code, str(script), "exec"), environment)
    environment["here"] = HERE
    environment["round_profile"](args.source, args.pad, collect=args.collect)


if __name__ == "__main__":
    main()
