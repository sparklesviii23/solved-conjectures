"""Fit with the inherited staggered mesh, then perform rational acceptance."""
import argparse
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from joint.inherited import inherited
from .continuation import candidate

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[1] / "qutrit-moment-profile"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=F)
    parser.add_argument("right", type=F)
    parser.add_argument("p_cells", type=int)
    parser.add_argument("s_cells", type=int)
    parser.add_argument("--grid", type=int, default=160)
    parser.add_argument("--row-floor", type=float, default=0.00001)
    parser.add_argument("--pair-floor", type=float, default=0.00001)
    parser.add_argument("--count-limit", type=int, default=3500)
    parser.add_argument("--warm", type=Path)
    parser.add_argument("--perturb", type=float, default=0.04)
    parser.add_argument("--p-power", type=float, default=1)
    parser.add_argument("--s-power", type=float, default=1)
    parser.add_argument("--proposal", type=Path)
    parser.add_argument("--pads", nargs="+", type=F, default=[10,0,20,5,15,30,40],
                        help="affine pads in units of 10^-6 for exact acceptance")
    parser.add_argument("--pinched", action="store_true")
    parser.add_argument("--local", action="store_true")
    parser.add_argument("--normal", action="store_true")
    parser.add_argument("--fit-normal", action="store_true")
    parser.add_argument("--output", type=Path, default=HERE / "cert")
    args = parser.parse_args()
    args.visibility, args.monotonic, args.curvature = F(143, 200), False, True
    spec = importlib.util.spec_from_file_location("archived_repair", PRIOR / "coupling" / "repair_high.py")
    archived = importlib.util.module_from_spec(spec)
    if args.fit_normal or args.warm:
        text = Path(spec.origin).read_text()
        if args.warm:
            # The archived warm mode resets the floor each iteration, which
            # defeats the fitter's own fallback when that floor is infeasible.
            target = '"limit=row_floor")'
            assert text.count(target) == 1
            text = text.replace(target, '"if it==0:limit=row_floor")')
        if args.fit_normal:
            from .normal_sampling import add_normal_faces
            target = "    source = archived.read_text()"
            assert text.count(target) == 1
            text = text.replace(target, "    source = add_normal_faces(archived.read_text())")
            archived.add_normal_faces = add_normal_faces
            args.normal = True
        exec(compile(text,spec.origin,"exec"),archived.__dict__)
    else:
        spec.loader.exec_module(archived)
    archived.HERE = HERE

    def exact_accept(path, lo):
        proposal = json.loads(path.read_text())
        with inherited():
            from .band_checker import verify_profile
            for pad in args.pads:
                base = archived.convert(proposal, F(pad)/10**6, lo=lo)
                data = candidate(base, args.left, args.right, pinched=args.pinched, local=args.local)
                if args.normal:
                    data["normal"] = True
                try:
                    v, ml, mh, scope = verify_profile(data)
                except (ArithmeticError, AssertionError) as error:
                    print("Rejected exact pad", pad, str(error), flush=True)
                    continue
                name = "_".join(str(x).replace("/", "-") for x in (v, ml, mh, scope))
                args.output.mkdir(parents=True, exist_ok=True)
                (args.output / (name + ".json")).write_text(json.dumps(data, separators=(",", ":")) + "\n")
                return True
        return False

    archived.accept = exact_accept
    if args.proposal is not None:
        exact_accept(args.proposal, args.left)
        return
    if args.warm is None:
        archived.fit(args)
        return
    warm = json.loads(args.warm.read_text())
    rows = {tuple(node): warm["coefs"][5*i:5*i+5] for i,node in enumerate(warm["nodes"])}
    original = tuple(rows)
    for i in range(args.p_cells+1):
        for j in range(args.s_cells+1):
            if (i,j) not in rows:
                # Interior cells can enter the physical domain when the trace band moves.
                # An existing nearby plane is a numerical start for a newly active node.
                nearest = min(original, key=lambda node: (node[0]-i)**2+(node[1]-j)**2)
                rows[i,j] = rows[nearest]
    warm["nodes"] = list(rows)
    warm["coefs"] = [z for row in rows.values() for z in row] + warm["coefs"][-3:]
    with TemporaryDirectory() as directory:
        args.warm = Path(directory) / "warm.json"
        args.warm.write_text(json.dumps(warm))
        archived.fit(args)


if __name__ == "__main__":
    main()
