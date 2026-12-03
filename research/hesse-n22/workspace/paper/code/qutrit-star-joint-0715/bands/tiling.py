"""Run a bounded staggered-mesh diagnostic across the original open trace band."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seconds", type=int, default=45)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--refine", action="store_true")
    args = parser.parse_args()
    endpoints = [F(k,100) for k in range(32,65,4)] + [F(33,50)]
    bands = list(zip(endpoints,endpoints[1:]))
    if args.refine:
        focus = ((F(8,25),F(9,25)), (F(14,25),F(3,5)),
                 (F(3,5),F(16,25)), (F(16,25),F(33,50)))
        bands = [(a,b) for l,h in focus
                 for a,b in ((l,(l+h)/2),((l+h)/2,h))]
    dimension, grid = ("10", "160") if args.refine else ("6", "80")
    traces = "10" if args.refine else "7"
    reports = HERE / ("tiling/refined" if args.refine else "tiling")
    reports.mkdir(parents=True,exist_ok=True)
    certificates = reports / "exact"

    def run(band):
        left, right = band
        label = f"{float(left):.2f}-{float(right):.2f}"
        command = [sys.executable,"-B","-m","bands.refit",str(left),str(right),dimension,traces,
                   "--grid",grid,"--row-floor","0","--pair-floor","0.00002",
                   "--count-limit","1800","--output",str(certificates)]
        try:
            status = subprocess.run(command,cwd=HERE.parent,stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT,text=True,timeout=args.seconds)
            output = status.stdout
            result = next((line for line in reversed(output.splitlines())
                           if line.startswith(("Verified signed-STAR", "result ", "The problem is infeasible."))), None)
            detail = result or f"exit {status.returncode} before a proposal result"
        except subprocess.TimeoutExpired as error:
            output = (error.stdout or b"").decode(errors="replace")
            detail = f"hit {args.seconds}s time limit"
        (reports / f"{label}.log").write_text(output)
        print(f"{label} {detail}", flush=True)
        return f"{label} {detail}"

    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        summary = list(pool.map(run,bands))
    (reports / "summary.txt").write_text("\n".join(summary)+"\n")


if __name__ == "__main__":
    main()
