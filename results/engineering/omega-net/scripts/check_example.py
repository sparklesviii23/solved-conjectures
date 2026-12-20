"""Replay the checkpoint through the prediction command without training files."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from collect import PLAN, ROOT, read, require
from lock import digest


def module_path(installed):
    if not installed:
        return os.pathsep.join(("src", "protocol"))
    from importlib.metadata import distribution

    from revision import VERSION, check, files

    import omega

    check(full=False)
    package = distribution("omega-net-geometry")
    root = Path(omega.__file__).resolve().parent
    require(package.version == VERSION, "installed version")
    require(root == Path(package.locate_file("omega")).resolve(), "installed import path")
    for p, data in files().items():
        if p.startswith("src/omega/"):
            require((root / Path(p).name).read_bytes() == data, "installed " + p)
    print("Verified installed version", VERSION, flush=True)
    return str(root.parent)


def invoke(*args, expected_error=None):
    env = dict(os.environ, PYTHONPATH=LIBRARY, PYTHONDONTWRITEBYTECODE="1")
    env.pop("OMEGA_INPUT", None)
    process = subprocess.run(
        [sys.executable, "-B", "scripts/predict.py", "--engine", ENGINE, *map(str, args)],
        env=env,
        text=True,
        capture_output=True,
        timeout=180,
        check=False,
    )
    if expected_error is not None:
        require(process.returncode != 0 and expected_error in process.stderr, expected_error)
        return None
    if process.returncode:
        raise RuntimeError(process.stderr)
    return process.stdout


def discrepancy(reference, measured):
    require(reference.shape == measured.shape and reference.ndim == 2, "output shape")
    require(reference.shape[1] == 3, "coordinate width")
    require(np.isfinite(reference).all() and np.isfinite(measured).all(), "finite coordinates")
    maximum = float(np.max(np.abs(reference)))
    difference = float(np.max(np.abs(measured.astype(np.float64) - reference)))
    if maximum == 0:
        require(difference == 0, "zero reference")
        return 0.0
    return difference / maximum


def check(directory):
    tolerance = read(PLAN / "acceptance.json")["parity"]["relative_error_strict"]
    manifest = read(ROOT / "locked-fit-m4/manifest.json")["references"]
    certificate = read(ROOT / "certificate.json")
    source = Path("references/observations.npz")
    require(digest(source) == certificate["observations"]["sha256"], "observations")
    require(manifest and manifest.keys() == certificate["references"].keys(), "sample coverage")
    predictions = {}
    maximum = 0.0
    with np.load(source, allow_pickle=False) as archive:
        for index, name in enumerate(sorted(manifest)):
            sample = Path(name).stem
            target = Path("example/references") / name
            require(digest(target) == manifest[name], "reference " + sample)
            with np.load(target, allow_pickle=False) as arrays:
                reference = arrays["X"]
            case = {k: archive[sample + "_" + k] for k in ("feats", "M", "chords")}
            # This input contains only the whitelisted arrays.
            path = directory / name
            np.savez(path, **case)
            csv = directory / (sample + ".csv")
            invoke("--input", path, "--output", csv)
            require(csv.read_text().splitlines()[0] == "x,y,z", "coordinate header")
            coords = np.loadtxt(csv, dtype=np.float32, delimiter=",", skiprows=1)
            raw = invoke("--sample", sample)
            again = np.array(json.loads(raw), dtype=np.float32)
            require(np.array_equal(again, coords), "input paths and numeric formats " + sample)
            error = discrepancy(reference, coords)
            require(error < tolerance, f"{sample} relative coordinate error {error}")
            maximum = max(maximum, error)
            predictions[sample] = coords.tolist()
            if index == 0:
                before = digest(csv)
                invoke("--input", path, "--output", csv, expected_error="FileExistsError")
                require(digest(csv) == before, "exclusive output file")
                invalid = directory / "invalid.npz"
                rejected = directory / "invalid.csv"
                case["feats"] = case["feats"].astype(np.float32, copy=True)
                case["feats"][0, 0] = np.nan
                np.savez(invalid, **case)
                invoke(
                    "--input", invalid, "--output", rejected, expected_error="finite input arrays"
                )
                require(not rejected.exists(), "no invalid prediction")
    print(
        f"{ENGINE.upper()} fitted prediction passed {len(manifest)} input pairs. Max relative coordinate error {maximum:.9g}."
    )
    print("JSON and CSV match at FP32. Nonfinite input and output replacement were rejected.")

    return predictions


def receipt(engine, predictions):
    """Recompute all metrics from the emitted coordinates and the reference arrays."""
    from distribution import EXPECTED

    reference = read(ROOT / "locked-fit-m4/manifest.json")["references"]
    require(set(predictions) == {Path(k).stem for k in reference}, "prediction coverage")
    tolerance = read(PLAN / "acceptance.json")["parity"]["relative_error_strict"]
    metrics = {}
    for name in sorted(reference):
        sample = Path(name).stem
        coords = np.array(predictions[sample], dtype="<f4")
        require(coords.tolist() == predictions[sample], sample + " FP32 values")
        target = Path("example/references") / name
        require(digest(target) == reference[name], "reference " + sample)
        with np.load(target, allow_pickle=False) as arrays:
            base = arrays["X"]
        error = discrepancy(base, coords)
        require(error < tolerance, sample + " coordinate limit")
        metrics[sample] = {
            "relative_error": error,
            "coordinate_sha256": hashlib.sha256(coords.tobytes()).hexdigest(),
            "bit_identical": coords.tobytes() == base.astype("<f4").tobytes(),
        }
    return {
        "engine": engine,
        "wheel": EXPECTED.name,
        "wheel_sha256": digest(EXPECTED),
        "predict_sha256": digest(Path("scripts/predict.py")),
        "check_sha256": digest(Path(__file__)),
        "input_sha256": digest(Path("references/observations.npz")),
        "weights_sha256": digest(Path("example/weights.npz")),
        "tolerance": tolerance,
        "max_relative_error": max(m["relative_error"] for m in metrics.values()),
        "metrics": metrics,
        "predictions": predictions,
    }


def installed_records():
    engines = ("cpu", "mlx", "metal")
    folder = ROOT / "installed"
    require(
        set(folder.glob("*.json")) == {folder / (e + ".json") for e in engines}, "installed records"
    )
    records = {}
    for engine in engines:
        data = read(folder / (engine + ".json"))
        require(data == receipt(engine, data["predictions"]), "installed " + engine)
        records[engine] = {k: v for k, v in data.items() if k != "predictions"}
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--installed", action="store_true")
    parser.add_argument("--engine", choices=("cpu", "mlx", "metal", "cuda"), default="cpu")
    parser.add_argument(
        "--record", type=Path, help="Record installed predictions in a new JSON file"
    )
    options = parser.parse_args()
    if options.record and not options.installed:
        parser.error("--record requires --installed")
    LIBRARY = module_path(options.installed)
    ENGINE = options.engine
    with tempfile.TemporaryDirectory() as work:
        predictions = check(Path(work))
    if options.record:
        data = receipt(ENGINE, predictions)
        with options.record.open("x", encoding="utf-8") as file:
            json.dump(data, file, sort_keys=True, allow_nan=False, separators=(",", ":"))
            file.write("\n")
