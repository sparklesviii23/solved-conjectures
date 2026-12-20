# (c) 2026 Vlad-Andrei Pomirleanu
"""Replay local arithmetic, gradient and identity tests on one backend."""

import json, subprocess, sys
from pathlib import Path
from phase import sources, evaluate


def run(engine):
    root = Path("results")
    stamp = sources()
    for path in ("components", "inherited"):
        (root / path).mkdir(exist_ok=True)

    def command(path, *args):
        with path.open("w") as out:
            subprocess.run([sys.executable, "-B", *args], stdout=out, check=True)

    for folder, label in (("base/tests", "inherited"), ("tests", "components")):
        path = root / label / (engine + ".log")
        command(path, "-m", "pytest", "-p", "no:cacheprovider", "-q", folder, "--engine", engine)
        print(engine, label, path.read_text().splitlines()[-1], flush=True)
    for label in ("gate", "duality"):
        command(root / (label + "_" + engine + ".json"), "-m", label, engine)
    for mode in ("initial", "fitted"):
        command(
            root / "components" / (mode + "_" + engine + ".log"), "-m", "compare", engine, mode, "3"
        )
    if stamp != sources():
        raise ValueError("Source changed during qualification")
    (root / "components" / (engine + ".json")).write_text(json.dumps(stamp, indent=2) + "\n")
    r = evaluate(engine, engine)
    print(
        engine,
        "strict",
        max(x["gradient"] for k in ("initial", "fitted") for x in r[k].values()),
        flush=True,
    )


if __name__ == "__main__":
    for engine in sys.argv[1:] or ("metal", "cpu", "mlx"):
        run(engine)
