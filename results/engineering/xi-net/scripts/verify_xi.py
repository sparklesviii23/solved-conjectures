# (c) 2026 Vlad-Andrei Pomirleanu
"""Replay the locked experiment from its evidence directory."""

import argparse, json, os, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    os.chdir(ROOT)
    sys.dont_write_bytecode = True
    sys.path[:0] = [
        str(ROOT / p)
        for p in ("scripts", "src", "base/src", "base/protocol", "controls", "analysis")
    ]
    os.environ.setdefault("OMEGA_INPUT", str(ROOT.parent / "kbc-net/data/jobs"))
    os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache/mpl"))
import numpy as np
from protect import check, digest


def read(path):
    def invalid(x):
        raise ValueError("Nonfinite constant")

    def pairs(items):
        d = dict(items)
        if len(d) != len(items):
            raise ValueError("Repeated field")
        return d

    return json.loads(Path(path).read_text(), parse_constant=invalid, object_pairs_hook=pairs)


def require(condition):
    if not condition:
        raise ValueError("Invalid evidence")


def verify_matrix(record, ref):
    z = np.asarray(record["matrix"])
    mass = np.asarray(record["mass"])
    require(z.shape == ref.shape and mass.shape == (len(z),))
    error = float(abs(z - ref).max())
    require(error < 1e-6 and np.max(abs(mass - z.sum(1))) < 1e-6)
    return error, max(float(mass.max()), float(z.sum(1).max()))


def encode(x):
    return json.dumps(x, indent=2, sort_keys=True, allow_nan=False) + "\n"


def reproduce(path, content, write):
    path = Path(path)
    if write:
        tmp = path.with_suffix(path.suffix + ".tmp")
        tmp.write_text(content)
        tmp.replace(path)
    if path.read_text() != content:
        raise ValueError(f"Different content in {path}")


def precheck():
    from phase import accepted
    from holdout import metadata
    from lineage import build
    from release_gate import files
    from account import verify
    from integrity import check_text, injections
    from audit import training, diagnostics

    require(__debug__ and check() == read("results/start.json"))
    require(accepted() == read("results/phase1.json"))
    require(build() == read("protocol/lineage.json"))
    require(metadata(True)[0] == read("protocol/scratch.json"))
    require(training()["chords"] > 0 and diagnostics()["validation"])
    result = verify(read("results/modal_ledger.json"), read("protocol/previous.json"))
    print(
        json.dumps(
            dict(
                jobs=result,
                source_count=len(files()),
                text=check_text(),
                injections=len(injections(False)),
            ),
            indent=2,
        )
    )


def replay(write):
    from release_gate import AUTHOR, files, verify_local
    from integrity import check_text, check_plots, injections, public_files
    from holdout import build as archive
    from lineage import build
    from measurements import collect
    from criteria import verdicts
    from audit import diagnostics, frozen_splits
    from phase import accepted
    from account import verify
    from figures import generate
    from report import render

    if not __debug__:
        raise ValueError("Enable assertion checks")
    lock = verify_local()
    require(
        read("results/xi_code_lock/manifest.json")
        == dict(author=AUTHOR, sha256=lock, files=len(files()))
    )
    require(build() == read("protocol/lineage.json"))
    initial = read("results/start.json")
    require(initial == check() == read("results/end.json"))
    require(archive(True)["lock"] == lock)
    phase = accepted()
    require(read("results/phase1.json") == phase)
    cfg = read("protocol/acceptance.json")
    ledger = read("results/modal_ledger.json")
    costs = verify(ledger, read("protocol/previous.json"), True)
    require(
        set(j["phase"] for j in ledger["jobs"])
        == {p.parent.name for p in Path("results").glob("*/plan.json")}
    )
    data = collect(lock)
    data["frozen_splits"] = frozen_splits()
    decisions = verdicts(data)
    failures = diagnostics()
    for name, obj in [
        ("measurements", data),
        ("verdicts", dict(author=AUTHOR, criteria=decisions)),
        ("development", dict(author=AUTHOR, **failures)),
    ]:
        reproduce("results/" + name + ".json", encode(obj), write)
    # Use the same JSON ordering for both publication and independent regeneration.
    view = read("results/measurements.json")
    require(view == data)
    if write:
        generate(view, phase, cfg)
    graphics = check_plots()
    if not write:
        with tempfile.TemporaryDirectory(dir=".cache") as path:
            generate(view, phase, cfg, path)
            if graphics != check_plots(Path(path)):
                raise ValueError("Figure reconstruction differs")
    text = check_text()
    protected = sum(initial[k][0] for k in ("SHA256SUMS", "protected.sha256")) + len(
        [k for k in initial if k in ("A", "D", "R1", "R2")]
    )
    require(protected == 663)
    status = dict(
        author=AUTHOR,
        lock=lock,
        files=len(files()),
        rejected=injections(True),
        protected=protected,
        preceding=len(initial["omega2"]),
        figures=graphics,
        cost=costs,
        text=text,
        measurements=len(data["files"]),
        raw_sha256={
            str(p): digest(p)
            for p in sorted(Path("results").rglob("*"))
            if p.is_file()
            and p.suffix in (".json", ".log", ".npz", ".txt")
            and p.name != "verification.json"
        },
    )
    reproduce("results/verification.json", encode(status), write)
    report = render(data, phase, decisions, failures, ledger, status)
    reproduce("RESULTS_XI.md", report, write)
    require(check_text() == text and verify_local() == lock)
    seal = Path("RELEASE.sha256")
    inventory = "".join(
        f"{digest(p)}  {p.as_posix()}\n" for p in sorted(public_files()) if p != seal
    )
    if not write:
        for path in ("MATHEMATICS_XI.md", "handoff.md", "research.md"):
            require(AUTHOR in Path(path).read_text())
    reproduce(seal, inventory, write)
    passed = sum(v["verdict"] == "PASS" for v in decisions)
    print(
        json.dumps(
            dict(
                pass_count=passed,
                fail_count=len(decisions) - passed,
                lock=lock,
                plots=len(graphics),
                rejected=len(status["rejected"]),
                measurements=len(data["files"]),
                protected=protected,
                preceding=status["preceding"],
                cost=costs,
                text=text,
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--precheck", action="store_true")
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--final", action="store_true")
    args = p.parse_args()
    if args.precheck:
        precheck()
    else:
        replay(args.write)
