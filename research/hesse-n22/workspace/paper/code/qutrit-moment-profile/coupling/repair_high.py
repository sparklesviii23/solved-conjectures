"""Generate dense-grid proposals and admit only exactly verified rational profiles."""

import argparse
import json
from fractions import Fraction as F
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
TRY = HERE.parents[1]
ARCHIVE = TRY / "qutrit-075" / "verify_qutrit_075.pyz"


def convert(proposal, pad, *, lo=None, scale=10**12):
    v, ml, mh = (F(str(proposal[k])) for k in ("v", "ml", "mh"))
    P = [F(j, 3 * (len(proposal["P"]) - 1)) for j in range(len(proposal["P"]))]
    if any(abs(exact - F(str(x))) > F(1, 10**12)
           for exact, x in zip(P, proposal["P"], strict=True)):
        P = [F(round(F(str(x)) * scale), scale) for x in proposal["P"]]
        P[0], P[-1] = F(0), F(1, 3)
    S = [F(round(F(str(x)) * scale), scale) for x in proposal["S"]]
    S[0], S[-1] = ml, (3 / (1 - v) - 2) * mh
    if lo is not None:
        ml = lo
        S[0] = min(S[0], ml)
    values = [round(F(str(x)) * scale) for x in proposal["coefs"]]
    n = len(proposal["nodes"])
    assert len(values) == 5 * n + 3
    table = [values[5*i:5*i+5] for i in range(n)]
    for row in table:
        row[0] -= round(pad * scale)
    return dict(
        v=str(v), ml=str(ml), mh=str(mh),
        P=list(map(str, P)), S=list(map(str, S)), nodes=proposal["nodes"],
        values=table, scale=scale,
        multipliers=list(map(str, (F(values[-3], scale), F(values[-2], scale),
                                   F(round(F(str(proposal["polar"])) * scale), scale)))),
    )


def accept(path, lo=None):
    sys.path.insert(0, str(ARCHIVE))
    from slope import verify

    proposal = json.loads(path.read_text())
    for numerator in (10, 0, 20, 30, 40, 50, 60):
        pad = F(numerator, 10**6)
        candidate = convert(proposal, pad, lo=lo)
        try:
            verified = verify(candidate)
        except (ArithmeticError, AssertionError, KeyError) as error:
            print("Rejected slope", pad, error, flush=True)
            continue
        candidate["checker"] = "slope"
        target = HERE / ("high_" + "_".join(map(str, verified)).replace("/", "-") + ".json")
        target.write_text(json.dumps(candidate, separators=(",", ":")) + "\n")
        return target
    return None


def fit(args):
    archived = TRY / "qutrit-075" / "transport" / "refit.py"
    source = archived.read_text()

    def change(old, new):
        nonlocal source
        assert source.count(old) == 1, old
        source = source.replace(old, new)

    change("np.linspace(0,1,101)[:,None]*xMax",
           "(1-np.linspace(1,0,grid+1)[:,None]**2)*xMax")
    change("for it in range(32):", "for it in range(100):")
    change("if mx<=.000015 and it:", "if mx<=.000002 and it:")
    change("if it==5:limit=min(.00014, max(-1,zz[-1]-.0008))", 
           "if it==5:limit=min(row_floor, max(-1,zz[-1]-.0008))")
    change("add(row,ct[a,b]+ax[a,b]*rx+ay[a,b]*ry-0.00004)",
           "add(row,ct[a,b]+ax[a,b]*rx+ay[a,b]*ry-pair_floor)")
    change("if len(bad)>3500:", "if len(bad)>count_limit:")
    change("rank=np.argpartition(-viol.ravel(),1200)[:1200]",
           "rank=np.argpartition(-viol.ravel(),count_limit//2)[:count_limit//2]")
    change("bad[rng.choice(len(bad),2000,replace=False)]",
           "bad[rng.choice(len(bad),count_limit//2,replace=False)]")
    if args.warm:
        change("fixed=set();zz=np.zeros(D);rng=np.random.default_rng(249)",
               """fixed=set();zz=np.zeros(D);rng=np.random.default_rng(249)
 warm_rows=dict(zip(map(tuple,warm['nodes']),np.reshape(warm['coefs'][:-3],(-1,5))))
 zz[:5*n]=np.concatenate([warm_rows[node] for node in nodes])
 zz[-4:]=[warm['polar'],*warm['coefs'][-3:]]
 prior=zz.copy()""")
        change("if it==5:limit=min(row_floor, max(-1,zz[-1]-.0008))",
               "limit=row_floor")
        change("bounds=([(-2,2)]*4+[(0,10)])*n+[(0,15),(-8,0),(-8,8),(limit,8)]",
               "bounds=warm_bounds(prior,n,limit)")
    if args.curvature:
        change("n=len(nodes);D=5*n+4", """n=len(nodes)
 drops=sorted({(k,js) for ip,js in cells for k in (ip,ip+1)})
 drop_index={key:5*n+h for h,key in enumerate(drops)}
 D=5*n+len(drops)+4""")
        change(" I3=basis(3);I2=basis(2)", """ for (ip,js),column in drop_index.items():
  add({5*idx[ip,js]+4:1,5*idx[ip,js+1]+4:-1,column:-1},0)
 I3=basis(3);I2=basis(2)""")
        change("[D-4,D-3,D-2,D-1]\n  mat=np.zeros((4,3,25))",
               "[D-4,D-3,D-2,D-1,drop_index[ip,js],drop_index[ip+1,js]]\n  mat=np.zeros((4,3,27))")
        change("mat[i,j,20:]=[", "mat[i,j,20:25]=[")
        change("  ct=np.einsum('ai,bj,ijk->abk',I3,I2,mat).reshape(-1,25)",
               """    mat[i,j,25:]=p*(sr-sl)*eta*(1-eta)/4*np.array([1-tau,tau])
  ct=np.einsum('ai,bj,ijk->abk',I3,I2,mat).reshape(-1,27)[:,[*range(24),25,26,24]];keys=[*keys[:24],*keys[25:]]""")
        # Compute the cell width inside the current row loop.
        change("p*(sr-sl)*eta", "p*(S[js+1]-S[js])*eta")
        change("np.r_[zz[:-4],zz[-3:]]", "np.r_[zz[:5*n],zz[-3:]]")
        if not args.warm:
            change("bounds=([(-2,2)]*4+[(0,10)])*n+[(0,15),(-8,0),(-8,8),(limit,8)]",
                   "bounds=([(-2,2)]*4+[(0,10)])*n+[(0,10)]*len(drops)+[(0,15),(-8,0),(-8,8),(limit,8)]")
    if args.monotonic:
        change(" ip,js=np.array(nodes).T;pp=P[ip];ss=S[js]",
               """ for ip,js in cells:
  for k in (ip,ip+1):
   add({5*idx[k,js]+4:1,5*idx[k,js+1]+4:-1},0)
 ip,js=np.array(nodes).T;pp=P[ip];ss=S[js]""")
    # The corner where both upper bounds are active can be interior to the
    # overlap interval. Adding a staggered overlap mesh exposes that corner.
    if args.p_power != 1 or args.s_power != 1:
        change("P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1);maxs=len(S)",
               "P=np.linspace(0,1,npb+1)**p_power/3; "
               "S=ml*(mh*R/ml)**(np.linspace(0,1,nsb+1)**s_power); maxs=len(S)")

    def warm_bounds(prior, n, limit):
        base = ([(-2,2)]*4+[(0,10)])*n
        direct = [*base, (0,15),(-8,0),(-8,8)]
        points = [*prior[:5*n], *prior[-4:-1]]
        anchored = [(max(a, point-args.perturb), min(b, point+args.perturb))
                    for (a,b), point in zip(direct, points, strict=True)]
        return [*anchored[:5*n], *([(0, 10)]*(len(prior)-5*n-4)),
                *anchored[5*n:], (limit, 8)]

    environment = {
        "__file__": str(archived), "__name__": "archived_refit",
        "grid": args.grid, "row_floor": args.row_floor,
        "pair_floor": args.pair_floor, "count_limit": args.count_limit,
        "p_power": args.p_power, "s_power": args.s_power,
        "warm": json.loads(args.warm.read_text()) if args.warm else None,
        "warm_bounds": warm_bounds,
    }
    exec(compile(source, str(archived), "exec"), environment)
    out = HERE / "proposals"
    out.mkdir(exist_ok=True)
    environment["__file__"] = str(out / archived.name)
    v, lo, hi = map(float, (args.visibility, args.left, args.right))
    environment["fit"](v, lo, hi, args.p_cells, args.s_cells)
    path = out / f"fit_{v}_{lo}_{hi}.json"
    if path.exists():
        accept(path, F(args.left))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    fitter = sub.add_parser("fit")
    fitter.add_argument("visibility")
    fitter.add_argument("left")
    fitter.add_argument("right")
    fitter.add_argument("p_cells", type=int)
    fitter.add_argument("s_cells", type=int)
    fitter.add_argument("--grid", type=int, default=240)
    fitter.add_argument("--row-floor", type=float, default=0.00014)
    fitter.add_argument("--pair-floor", type=float, default=0.00005)
    fitter.add_argument("--count-limit", type=int, default=5000)
    fitter.add_argument("--monotonic", action="store_true")
    fitter.add_argument("--curvature", action="store_true")
    fitter.add_argument("--warm", type=Path)
    fitter.add_argument("--perturb", type=float, default=0.02)
    fitter.add_argument("--p-power", type=float, default=1)
    fitter.add_argument("--s-power", type=float, default=1)
    converter = sub.add_parser("accept")
    converter.add_argument("proposal", type=Path)
    converter.add_argument("--left", type=F)
    args = parser.parse_args()
    if args.command == "fit":
        fit(args)
    elif accept(args.proposal, args.left) is None:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
