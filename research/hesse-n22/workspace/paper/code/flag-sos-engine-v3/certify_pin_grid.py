"""Rationalize and replay the 20 negative pinned probes at visibility 13/20."""

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
import gzip
import json

from pinned_diagnostic import HERE, run_solver
from model_v3 import build_model
from pinned_grid import V, MODE, grid, replay
from verify_flag_sos_v2 import VerificationError, check_certificate, rationalized_dual

def certify(executable, box):
    model = build_model(V, MODE, box)
    metrics, _, dual = run_solver(executable, V, MODE, box)
    proposal = {"v":str(V), "stage":MODE, **dual}
    last_error = None
    for digits in (14, 17, 20, 24):
        exact = rationalized_dual(proposal, model, digits)
        try:
            margin = check_certificate(exact, model).margin
            return {"box":[[str(lo),str(hi)] for lo,hi in box], "margin":str(margin),
                    "certificate":exact, "numeric":metrics}
        except VerificationError as error:
            last_error = error
    raise last_error


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("solver")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=6) as threads:
        cases = list(threads.map(lambda box: certify(args.solver, box), grid(V)))
    document = {"format":"flag-sos-v3-pinned-grid-1", "v":str(V), "cases":cases}
    summary = replay(document)
    with gzip.open(HERE / "pinned_grid_13_20.json.gz", "wt", compresslevel=9) as stream:
        json.dump(document, stream, separators=(",",":"))
    (HERE / "pinned_grid_13_20_summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(summary)


if __name__ == "__main__":
    main()
