"""Rationalize an inherited switched-planted proposal and replay it locally."""
import argparse
import json
from fractions import Fraction as F
from pathlib import Path

from joint.inherited import inherited


def rationalize(proposal, pad):
    old = json.loads(proposal.read_text())
    v, ml, mh = (F(str(old[k])) for k in ("v", "ml", "mh"))
    scale = 10**12
    knots = [F(k,3*(len(old["P"])-1)) for k in range(len(old["P"]))]
    if any(abs(a-F(str(b)))>F(1,scale) for a,b in zip(knots,old["P"],strict=True)):
        knots = [F(round(F(str(q))*scale),scale) for q in old["P"]]
        knots[0], knots[-1] = F(0), F(1,3)
    ss = [F(round(F(str(s))*scale),scale) for s in old["S"]]
    ss[0], ss[-1] = ml, (3/(1-v)-2)*mh
    eta = round(F(str(old["retention"]))*scale)
    rows = []
    for i in range(len(old["nodes"])):
        row = [round(F(str(x))*scale) for x in old["coefs"][7*i:7*i+7]]
        row[0] -= round(pad*scale)
        row[5] = max(row[5],eta-row[4])
        rows.append(row)
    mu, nu, _ = old["coefs"][-3:]
    factors = [str(F(round(F(str(a))*scale),scale)) for a in (mu,nu,old["polar"])]
    return {"v":str(v),"ml":str(ml),"mh":str(mh),"P":list(map(str,knots)),"S":list(map(str,ss)),
            "pinched":True,"switched":True,"local":True,"scale":scale,
            "tables":{"ordinary":{"nodes":old["nodes"],"values":rows}},
            "offsets":{"ordinary":"0"},"multipliers":[*factors,str(F(eta,scale))]}


def accept(proposal, pad):
    data = rationalize(proposal,pad)
    with inherited():
        from .band_checker import verify_profile
        try:
            checked = verify_profile(data)
        except (ArithmeticError, AssertionError, KeyError) as error:
            print("Rejected switched proposal", error)
            return
    out = Path(__file__).resolve().parent / "scoped"
    out.mkdir(exist_ok=True)
    name = "_".join(str(x).replace("/", "-") for x in checked)
    (out / f"{name}_switched.json").write_text(json.dumps(data,separators=(",",":"))+"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proposal", type=Path)
    parser.add_argument("--pad", type=F, default=F(15,10**6))
    args = parser.parse_args()
    accept(args.proposal,args.pad)


if __name__ == "__main__":
    main()
