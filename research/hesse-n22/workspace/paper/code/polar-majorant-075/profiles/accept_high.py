"""Round high-trace proposals and retain only intervals checked exactly."""
import json
import sys
from fractions import Fraction
from pathlib import Path

F = Fraction
HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / "qutrit-075" / "verify_qutrit_075.pyz"


def accept(file):
    sys.path.insert(0, str(ARCHIVE))
    from conditional import verify as verify_conditional
    from slope import verify as verify_slope

    proposal = json.loads(file.read_text())
    v, lo, hi = [F(str(proposal[k])) for k in ("v", "ml", "mh")]
    scale = 10**10
    P = [F(j, 3 * (len(proposal["P"]) - 1)) for j in range(len(proposal["P"]))]
    if any(abs(F(str(knot)) - exact) > F(1, 10**12) for knot, exact in zip(proposal["P"], P, strict=True)):
        P = [F(round(knot * scale), scale) for knot in proposal["P"]]
        P[0], P[-1] = F(0), F(1, 3)
    S = [F(round(x * scale), scale) for x in proposal["S"]]
    S[0], S[-1] = lo, (3 / (1 - v) - 2) * hi
    count = len(proposal["nodes"])
    values = [round(x * scale) for x in proposal["coefs"]]
    assert len(values) == 5 * count + 3
    for pad in map(F, ("1/30000", "1/16000", "1/10000", "1/8000", "1/25000", "1/50000")):
        table = [values[5 * i:5 * i + 5] for i in range(count)]
        for row in table:
            row[0] -= round(pad * scale)
        multipliers = [values[-3], values[-2], round(proposal["polar"] * scale)]
        data = dict(
            v=str(v), ml=str(lo), mh=str(hi), P=list(map(str, P)), S=list(map(str, S)),
            nodes=proposal["nodes"], values=table, scale=scale,
            multipliers=[str(F(n, scale)) for n in multipliers],
        )
        for checker, verify in (("conditional", verify_conditional), ("slope", verify_slope)):
            try:
                verify(data)
            except (ArithmeticError, AssertionError) as exc:
                print("Rejected", checker, pad, str(exc)[:240], flush=True)
                continue
            data["checker"] = checker
            target = HERE / ("high_" + "_".join(map(str, (v, lo, hi))).replace("/", "-") + ".json")
            target.write_text(json.dumps(data, separators=(",", ":")) + "\n")
            return True
    return False


if __name__ == "__main__":
    for argument in sys.argv[1:]:
        if not accept(Path(argument)):
            print("No exact profile accepted", argument, flush=True)
