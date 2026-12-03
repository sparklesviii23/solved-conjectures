"""Run archived proposal routines into the current task's output directory."""
import argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASELINE = HERE.parents[1] / "qutrit-075"


def add_axial_profile(source):
    edits = (
        ("D=7*n+5", "D=8*n+5"),
        ("7*i+d", "8*i+d"),
        ("7*i+", "8*i+"),
        ("7*j+", "8*j+"),
        ("7*ident+", "8*ident+"),
        ("7*i[b]+", "8*i[b]+"),
        ("7*j[b]+", "8*j[b]+"),
        ("range(7)", "range(8)"),
        ("reshape(n,7)", "reshape(n,8)"),
        ("D=8*n+5", "D=8*n+5; axial=(1-v/.793253)/3"),
        ("(4,3,34)", "(4,3,38)"),
        ("reshape(-1,34)", "reshape(-1,38)"),
        ("mat[i,j,:28]", "mat[i,j,:32]"),
        ("mat[i,j,28:]", "mat[i,j,32:]"),
        ("-p*al*s]", "-p*al*s,-p*axial*(3+s*(1-3*p))]"),
        ("  row[D-5]=cost", "  row[8*i[b]+7]=row.get(8*i[b]+7,0)+xx0*t[b]*(axial+ry)\n"
         "  row[8*j[b]+7]=row.get(8*j[b]+7,0)+xx0*s[b]*(axial+rx)\n"
         "  row[D-5]=cost"),
        ("   row[D-5]=cost", "   row[8*i[b]+7]=row.get(8*i[b]+7,0)+xx0*t[b]*(axial+ry)\n"
         "   row[8*j[b]+7]=row.get(8*j[b]+7,0)+xx0*s[b]*(axial+rx)\n"
         "   row[D-5]=cost"),
        ("lam,rho,theta=zz", "lam,rho,theta,axis=zz"),
        ("if switch:\n   ex-=", "ex+=xx*(axis[j]*s*vx+axis[i]*t*vy)\n  if switch:\n   ex-="),
        ("(theta[i]*t+theta[j]*s)", "(theta[i]*t+theta[j]*s)+xx*axial*(axis[i]*t+axis[j]*s)"),
        (".005,.005,.005],D-5", ".005,.005,.005,.005],D-5"),
        ("10*use_plant)])", "10*use_plant),(0,10)])"),
        ("'switch' if switch else 'pinch'", "'axial'"),
    )
    # Match whole lines for the two indented insertion sites.
    edits = tuple(
        (f"\n{old}\n", f"\n{new}\n") if "row[D-5]" in old else (old, new)
        for old, new in edits
    )
    for old, new in edits:
        assert old in source, old
        source = source.replace(old, new)
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("method", choices=("refit", "plant", "axial"))
    parser.add_argument("visibility", type=float)
    parser.add_argument("left", type=float)
    parser.add_argument("right", type=float)
    parser.add_argument("p_cells", type=int)
    parser.add_argument("s_cells", type=int)
    parser.add_argument("--p-power", type=float, default=1)
    parser.add_argument("--s-power", type=float, default=1)
    args = parser.parse_args()
    path = (
        BASELINE / "transport" / "refit.py"
        if args.method == "refit"
        else BASELINE / "independent" / "fit_pinch.py"
    )
    source = path.read_text()
    knots = "P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1);maxs=len(S)"
    assert source.count(knots) == 1
    source = source.replace(
        knots,
        "P=np.linspace(0,1,npb+1)**p_power/3;"
        "S=ml*(mh*R/ml)**(np.linspace(0,1,nsb+1)**s_power);maxs=len(S)",
    )
    if args.method != "refit":
        source = source.replace("append_point(k,xx0,rx,ry,cost,True)", "append_point(k,xx0,rx,ry,cost)")
    if args.method == "axial":
        source = add_axial_profile(source)
    environment = {
        "__file__": str(path), "__name__": "archived_proposal",
        "p_power": args.p_power, "s_power": args.s_power,
    }
    exec(compile(source, str(path), "exec"), environment)
    environment["__file__"] = str(HERE / path.name)
    environment["here"] = HERE
    environment["fit"](
        args.visibility, args.left, args.right, args.p_cells, args.s_cells,
    )


if __name__ == "__main__":
    main()
