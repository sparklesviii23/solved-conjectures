"""Continue an inherited table onto a nearby rational trace interval."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from joint.inherited import inherited

HERE = Path(__file__).resolve().parent


def candidate(source, ml, mh, *, pinched, credit=F(0), local=False, support_credit=F(0), trace_credit=F(0), rescale=False):
    v = F(source["v"])
    old = list(map(F, source["S"]))
    top = (3 / (1 - v) - 2) * mh
    new = old.copy()
    new[0] = min(new[0], ml)
    new[-1] = max(new[-1], top)
    if rescale:
        new = [ml+(top-ml)*(s-old[0])/(old[-1]-old[0]) for s in old]
    scale = source["scale"]
    mu, nu, charge = source["multipliers"]
    mu = str(F(mu) + support_credit)
    nu = str(F(nu) + trace_credit)
    return {"v": str(v), "ml": str(ml), "mh": str(mh),
            "P": source["P"], "S": list(map(str, new)),
            "scale": scale, "multipliers": [mu, nu, charge, "0"],
            "offsets": {"ordinary": "0"},
            "tables": {"ordinary": {"nodes": source["nodes"],
                                     "values": [[row[0] + round(credit * scale), *row[1:], 0, 0]
                                                for row in source["values"]]}},
            "pinched": pinched, "local": local}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("ml", type=F)
    parser.add_argument("mh", type=F)
    parser.add_argument("--pinched", action="store_true")
    parser.add_argument("--credit", type=F, default=F(0))
    parser.add_argument("--local", action="store_true")
    parser.add_argument("--support-credit", type=F, default=F(0))
    parser.add_argument("--trace-credit", type=F, default=F(0))
    parser.add_argument("--rescale", action="store_true")
    parser.add_argument("--output", type=Path, default=HERE / "cert")
    args = parser.parse_args()
    data = candidate(json.loads(args.source.read_text()), args.ml, args.mh, pinched=args.pinched, credit=args.credit, local=args.local,
                     support_credit=args.support_credit, trace_credit=args.trace_credit, rescale=args.rescale)
    with inherited():
        from .band_checker import verify_profile
        v, ml, mh, scope = verify_profile(data)
    label = "_".join(str(x).replace("/", "-") for x in (v, ml, mh, scope))
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / f"{label}.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
