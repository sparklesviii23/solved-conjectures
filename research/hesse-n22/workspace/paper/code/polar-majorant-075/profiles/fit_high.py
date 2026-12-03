"""Run targeted high-trace fits using the archived proposal engine."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("visibility", type=float)
    parser.add_argument("left", type=float)
    parser.add_argument("right", type=float)
    parser.add_argument("p_cells", type=int)
    parser.add_argument("s_cells", type=int)
    parser.add_argument("--p-power", type=float, default=1)
    parser.add_argument("--s-power", type=float, default=1)
    parser.add_argument("--monotonic", action="store_true")
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    archived = here.parents[1] / "qutrit-075" / "transport" / "refit.py"
    source = archived.read_text()
    knot_declaration = "P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1);maxs=len(S)"
    assert source.count(knot_declaration) == 1
    source = source.replace(
        knot_declaration,
        "P=np.linspace(0,1,npb+1)**p_power/3; "
        "S=ml*(mh*R/ml)**(np.linspace(0,1,nsb+1)**s_power); maxs=len(S)",
    )
    if args.monotonic:
        first_pair_grid = " ip,js=np.array(nodes).T;pp=P[ip];ss=S[js]"
        assert source.count(first_pair_grid) == 1
        source = source.replace(
            first_pair_grid,
            """ for ip,js in cells:
  for k in (ip,ip+1):
   add({5*idx[k,js]+4:1,5*idx[k,js+1]+4:-1},0)
""" + first_pair_grid,
        )
    environment = {
        "__file__": str(archived),
        "__name__": "archived_refit",
        "p_power": args.p_power,
        "s_power": args.s_power,
    }
    exec(compile(source, str(archived), "exec"), environment)
    # The inherited fitter uses its own location for proposals. Keep new files here.
    environment["__file__"] = str(here / archived.name)
    environment["fit"](args.visibility, args.left, args.right, args.p_cells, args.s_cells)


if __name__ == "__main__":
    main()
