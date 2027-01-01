"""Recompute HS.33 in a clean directory, or inspect only the supplied jet."""
from argparse import ArgumentParser
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def run(folder, script, *args):
    print("Running", script, *args, flush=True)
    subprocess.run([sys.executable, "-sEB", str(ROOT / script), *map(str, args)],
                   check=True, cwd=folder)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4, help="parallel local jet workers")
    parser.add_argument("--quick", action="store_true",
                        help="assume the supplied return jet, skip all ODE verification")
    args = parser.parse_args()
    if args.workers <= 0:
        parser.error("--workers must be positive")
    with tempfile.TemporaryDirectory(prefix="hs33-") as tmp:
        folder = Path(tmp)
        run(folder, "test_polar.py")
        if args.quick:
            print("Conditional check only. The supplied ODE jet is assumed.", flush=True)
            run(folder, "check.py", ROOT / "jet33.json")
            return
        shutil.copyfile(ROOT / "rows.json", folder / "rows.json")
        run(folder, "plan.py", 33, 42, 288, "1e-44")
        run(folder, "build.py", 33, args.workers, 3)
        run(folder, "compose.py", 33, "1e-49", 102)
        run(folder, "check_events.py", 33)
        run(folder, "finish.py", 33)
        run(folder, "verify.py", "jet33.json")


if __name__ == "__main__":
    main()
