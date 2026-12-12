"""Round one floating LP proposal and check it before saving."""

from pathlib import Path
from fractions import Fraction as F
import json, sys
import checker

root = Path(__file__).resolve().parent
checker.STARDATA[0] = root / "rule.json"


def run(file):
    d = json.loads(Path(file).read_text())
    v, ml, mh = [F(str(d[k])) for k in ["v", "ml", "mh"]]
    scale = 10**10
    P = [F(j, 3 * (len(d["P"]) - 1)) for j in range(len(d["P"]))]
    S = [F(round(x * scale), scale) for x in d["S"]]
    S[0] = ml
    S[-1] = (3 / (1 - v) - 2) * mh
    n = len(d["nodes"])
    values = [round(x * scale) for x in d["coefs"]]
    assert len(values) == 5 * n + 3
    for pad in [F(1, 32000), F(1, 16000), F(1, 10000), F(1, 50000), F(1, 200000)]:
        V = [values[5 * i : 5 * i + 5] for i in range(n)]
        for row in V:
            row[0] -= round(pad * scale)
        q = dict(
            v=str(v),
            ml=str(ml),
            mh=str(mh),
            P=list(map(str, P)),
            S=list(map(str, S)),
            nodes=d["nodes"],
            values=V,
            scale=scale,
            K=d["K"],
            multipliers=[
                str(F(i, scale))
                for i in [values[-3], values[-2], round(d["polar"] * scale)]
            ],
        )
        try:
            checker.verify(q)
        except (ArithmeticError, AssertionError, KeyError) as e:
            print("rejected", file, pad, type(e).__name__, str(e)[:100], flush=True)
            continue
        target = root / "bands" / Path(file).name
        target.parent.mkdir(exist_ok=True)
        target.write_text(json.dumps(q, separators=(",", ":")) + "\n")
        return True
    return False


if __name__ == "__main__":
    assert __debug__
    sys.exit(0 if run(sys.argv[1]) else 1)
