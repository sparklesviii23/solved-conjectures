"""Probe exact one-body laws with the cost-overlap spectral localizers."""

from argparse import ArgumentParser
from decimal import Decimal
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess

from single_draw import augment, pbox
from model_v3 import build_model
from solve_v2 import solver_input
from spectral_diagnostic import contact_geometry, cost_overlap_rows
from verify_flag_sos_v2 import VerificationError, check_primal, project_primal


def law_model(v, mode, law, contact=False):
    box = pbox(law)
    model = build_model(v, mode, box)
    blocks = cost_overlap_rows(model, law)
    equalities = {}
    if contact:
        equalities, more_blocks = contact_geometry(model, law)
        blocks.update(more_blocks)
    model = {**model, "blocks":{**model["blocks"], **blocks},
             "equalities":{**model["equalities"], **equalities}}
    return augment(model, law)[0]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("solver")
    parser.add_argument("visibility", type=F)
    parser.add_argument("law", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--contact", action="store_true")
    args = parser.parse_args()
    law = [{name:F(value) for name,value in row.items()}
           for row in json.loads(args.law.read_text())]
    model = law_model(args.visibility, "full", law, args.contact)
    completed = subprocess.run([args.solver,"--ipm"], input=solver_input(model,180,1e-11),
                               capture_output=True, text=True, check=True)
    rows = iter(completed.stdout.splitlines())
    results = next(rows)
    print(args.visibility, results)
    if results.split()[0] != "feasible":
        return
    moments = {name:Decimal(next(rows).split()[1]) for name in model["bounds"]}
    cert = project_primal({"moments":moments},model,args.visibility,"full")
    try:
        check_primal(cert,model)
    except VerificationError as error:
        print("Numerical feasibility only:", error)
        return
    print("exact primal")
    if args.output:
        args.output.write_text(json.dumps({"format":"flag-sos-v3-spectral-law-primal-1",
                                           "v":str(args.visibility), "mode":"full", "contact":args.contact,
                                           "law":json.loads(args.law.read_text()),
                                           "certificate":cert})+"\n")


if __name__ == "__main__":
    main()
