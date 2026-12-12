"""Full exact replay from any directory. Run python3 -IS verify.py [workers]."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from pathlib import Path
import tempfile, sys, json, contextlib, io

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import checker, verify_sos

if not __debug__:
    raise RuntimeError("Assertions are required")
v = F(18, 25)


def coverage(pieces):
    reach = F(11, 100)
    assert reach <= 1 / (3 / (1 - v) - 2)
    for target, l, h, *_ in sorted(pieces):
        assert target == v and l <= reach and l < h <= 1, (target, l, h, reach)
        reach = max(reach, h)
    assert reach == 1, reach


def check(args):
    star, band = args
    checker.STARDATA[0] = star
    with contextlib.redirect_stdout(io.StringIO()):
        return checker.verify(json.loads(band.read_text()))


def replay(workers):
    with tempfile.TemporaryDirectory() as work:
        star = Path(work) / "star.json"
        cert = json.loads((here / "co7_1e.json").read_text())
        assert len(cert["x"]) == 358 and cert["DMAX"] == 7
        verify_sos.verify(cert, star)
        assert json.loads(star.read_text()) == json.loads(
            (here / "rule.json").read_text()
        )
        files = sorted((here / "bands").glob("*.json"))
        coverage(
            [
                tuple(F(d[k]) for k in ("v", "ml", "mh"))
                for d in (json.loads(f.read_text()) for f in files)
            ]
        )
        results = []
        with ProcessPoolExecutor(max_workers=workers) as pool:
            for r in pool.map(check, [(star, f) for f in files]):
                results.append(r)
                print("Verified", *r[:3], "cells", r[3], "vertices", r[4], flush=True)
        coverage(results)
        print(
            "Band count",
            len(results),
            "total cells",
            sum(r[3] for r in results),
            "total pair vertices",
            sum(r[4] for r in results),
        )
        print(
            "Exact coverage [11/100,1] at 18/25. Smaller positive m is excluded by binary tests."
        )


if __name__ == "__main__":
    replay(int(sys.argv[1]) if len(sys.argv) > 1 else 4)
