"""Generate and independently replay a narrowly targeted lower continuation."""
import argparse
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
from joint.inherited import inherited
from bands.continuation import candidate

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[2] / "qutrit-moment-profile"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=F)
    parser.add_argument("right", type=F)
    parser.add_argument("p_cells", type=int)
    parser.add_argument("s_cells", type=int)
    parser.add_argument("--grid", type=int, default=160)
    parser.add_argument("--p-power", type=float, default=1)
    parser.add_argument("--s-power", type=float, default=1)
    parser.add_argument("--pair-floor", type=float, default=0.00002)
    parser.add_argument("--row-floor", type=float, default=0.00001)
    parser.add_argument("--warm", type=Path)
    parser.add_argument("--perturb", type=float, default=0.2)
    parser.add_argument("--count-limit", type=int, default=3500)
    args = parser.parse_args()
    args.visibility, args.monotonic, args.curvature = F(143,200), False, True
    spec = importlib.util.spec_from_file_location("archived_repair", PRIOR / "coupling/repair_high.py")
    archived = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(archived)
    archived.HERE = HERE

    def accept(path, lo):
        proposal = json.loads(path.read_text())
        with inherited():
            from bands.band_checker import verify_profile

            for pad in (0, 5, 10):
                base = archived.convert(proposal, F(pad, 10**6), lo=lo)
                for pinched, local in ((False, False), (True, True)):
                    table = candidate(base, args.left, args.right, pinched=pinched, local=local)
                    try:
                        v, ml, mh, scope = verify_profile(table)
                    except (ArithmeticError, AssertionError) as error:
                        print("Rejected", pad, pinched, local, str(error), flush=True)
                    else:
                        name = "_".join(str(x).replace("/", "-") for x in (v, ml, mh, scope))
                        (HERE / f"{name}.json").write_text(json.dumps(table, separators=(",", ":"))+"\n")
                        return
    archived.accept = accept
    if args.warm:
        proposal = json.loads(args.warm.read_text())
        rows = {tuple(node): proposal["coefs"][5*i:5*i+5]
                for i, node in enumerate(proposal["nodes"])}
        original = tuple(rows)
        for i in range(args.p_cells+1):
            for j in range(args.s_cells+1):
                if (i,j) not in rows:
                    closest = min(original, key=lambda node: (node[0]-i)**2+(node[1]-j)**2)
                    rows[i,j] = rows[closest]
        proposal["nodes"] = list(rows)
        proposal["coefs"] = [q for row in rows.values() for q in row]+proposal["coefs"][-3:]
        args.warm = HERE / f"warm-{args.right.numerator}-{args.right.denominator}.json"
        args.warm.write_text(json.dumps(proposal))
    archived.fit(args)


if __name__ == "__main__":
    main()
