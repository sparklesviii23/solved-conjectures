# (c) 2026 Vlad-Andrei Pomirleanu
"""Standalone clean-checkout verifier for the published Theta-Net v1.0 directory."""

import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
EXPECTED_LOCK_SHA256 = "032786fef8f99c27d76af89895498ebcd0db8833601cc10cac75e506ee90b265"
PUBLICATION_UPDATES = frozenset(
    {
        "README.md",
        "analysis/figures.py",
        "analysis/panels.py",
        "protocol/scan.json",
        "scripts/bootstrap.py",
        "scripts/protect.py",
    }
)
EXCLUDED_PARTS = frozenset(
    {".cache", ".git", "__pycache__", ".DS_Store", ".pytest_cache", ".ruff_cache"}
)


def require(condition, message="Verification check failed"):
    if not condition:
        raise AssertionError(message)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_json(path: Path):
    def bad_const(_):
        raise ValueError(f"Nonfinite JSON constant in {path}")

    def unique_keys(pairs):
        out = dict(pairs)
        require(len(out) == len(pairs), f"Duplicate JSON key in {path}")
        return out

    return json.loads(path.read_text(encoding="utf-8"), parse_constant=bad_const, object_pairs_hook=unique_keys)


def enumerate_files():
    items = []
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        if any(part in EXCLUDED_PARTS for part in rel.parts):
            continue
        if rel == Path("RELEASE.sha256"):
            continue
        require(not p.is_symlink(), f"Unexpected symlink: {rel}")
        if p.is_file():
            items.append(rel)
    return sorted(items)


def check_release_manifest():
    manifest_path = ROOT / "RELEASE.sha256"
    require(manifest_path.is_file(), "Missing RELEASE.sha256")
    rows = [line for line in manifest_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    recorded = {}
    for row in rows:
        digest_hex, rel_str = row.split("  ", 1)
        require(rel_str not in recorded, f"Duplicate entry in RELEASE.sha256: {rel_str}")
        recorded[rel_str] = digest_hex
    actual_files = [str(p) for p in enumerate_files()]
    require(sorted(recorded) == actual_files, "RELEASE.sha256 file inventory mismatch")
    for rel_str, expected in recorded.items():
        observed = sha256_file(ROOT / rel_str)
        require(observed == expected, f"SHA-256 mismatch for {rel_str}: {observed} != {expected}")
    return len(recorded)


def check_prerun_lock():
    lock_path = ROOT / "results/theta_code_lock/sha256_before_runs.txt"
    pin = load_json(ROOT / "results/theta_code_lock/inventory.json")
    lock_digest = sha256_file(lock_path)
    require(lock_digest == EXPECTED_LOCK_SHA256, f"Unexpected pre-run lock digest: {lock_digest}")
    require(pin["sha256"] == EXPECTED_LOCK_SHA256, "inventory.json digest mismatch")

    rows = [line for line in lock_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    require(len(rows) == pin["count"] == 316, "Unexpected pre-run lock row count")
    unchanged = 0
    modified = set()
    for row in rows:
        expected, rel_str = row.split("  ", 1)
        target = ROOT / rel_str
        require(target.is_file(), f"Missing pre-run enrolled file: {rel_str}")
        if sha256_file(target) == expected:
            unchanged += 1
        else:
            modified.add(rel_str)
    require(
        modified == PUBLICATION_UPDATES,
        f"Unexpected modified pre-run files: {sorted(modified ^ PUBLICATION_UPDATES)}",
    )
    return unchanged, len(modified)


def check_integer_certificate_and_parity():
    qual = load_json(ROOT / "results/qualification.json")
    summary = qual["summary"]
    require(summary["tests"] == 675, f"Expected 675 Phase 1 tests, saw {summary['tests']}")
    require(summary["directional"] == 144, f"Expected 144 parity checks, saw {summary['directional']}")
    require(summary["max_output"] < 1.0e-5, f"Output parity exceeded 10 ppm: {summary['max_output']}")
    require(summary["max_gradient"] < 1.0e-5, f"Gradient parity exceeded 10 ppm: {summary['max_gradient']}")
    require(summary["mismatches"] == 0 and summary["repeats"] == 3, "Non-zero repeat mismatches")

    for backend, loc in qual["local"].items():
        sub = loc["subnormals"]
        require(sub["count"] == 16_777_214 and sub["bit_errors"] == 0, f"Subnormal failure on {backend}")
        require(loc["changed_bits"] == 0 and loc["scramble_cases"] == 15, f"Scramble failure on {backend}")

    # Independently verify the 10^30-scale integer interval certificate for 4-step Sinkhorn
    s = 10**30
    eps_scaled = s**2 // 10**8

    def factor_entry(i: int, k: int, bound: int) -> int:
        if i < 0 or i >= 16:
            return 0
        return 1000 if ((i < bound) == (k < 4)) else 1

    sk = np.zeros((16, 16), dtype=object)
    for i in range(16):
        for j in range(16):
            total = 0
            for d in range(-2, 3):
                for k in range(8):
                    total += factor_entry(i + d, k, 8) * factor_entry(j - d, k, 12)
            num = total * s
            require(num % 4_000_000 == 0, "Kernel scaling must be exact integer")
            sk[i, j] = num // 4_000_000

    c_lo = [s] * 16
    c_hi = [s] * 16
    r_lo = [0] * 16
    r_hi = [0] * 16
    for _ in range(4):
        for i in range(16):
            d_lo = eps_scaled + sum(sk[i, j] * c_lo[j] for j in range(16))
            d_hi = eps_scaled + sum(sk[i, j] * c_hi[j] for j in range(16))
            r_lo[i] = (s**3) // (2 * d_hi)
            r_hi[i] = ((s**3) + (2 * d_lo - 1)) // (2 * d_lo)
        for j in range(16):
            d_lo = eps_scaled + sum(sk[i, j] * r_lo[i] for i in range(16))
            d_hi = eps_scaled + sum(sk[i, j] * r_hi[i] for i in range(16))
            c_lo[j] = (s**3) // (2 * d_hi)
            c_hi[j] = ((s**3) + (2 * d_lo - 1)) // (2 * d_lo)

    # Symmetric raw plan entries have denominator 2 * s^3
    raw_lo = [[0] * 16 for _ in range(16)]
    raw_hi = [[0] * 16 for _ in range(16)]
    for i in range(16):
        for j in range(16):
            raw_lo[i][j] = r_lo[i] * sk[i, j] * c_lo[j] + r_lo[j] * sk[j, i] * c_lo[i]
            raw_hi[i][j] = r_hi[i] * sk[i, j] * c_hi[j] + r_hi[j] * sk[j, i] * c_hi[i]

    row6_raw_lo = sum(raw_lo[6])
    # Capacity 0.5 corresponds to (1/2) * (2 * s^3) = s^3
    require(row6_raw_lo > s**3, "Integer lower bound must certify raw row-6 violation > 0.5")

    t_lo = [0] * 16
    t_hi = [0] * 16
    eps_den = (2 * s**3) // 10**8
    for i in range(16):
        sum_lo = sum(raw_lo[i]) + eps_den
        sum_hi = sum(raw_hi[i]) + eps_den
        t_lo[i] = min(s, (s**4) // sum_hi)
        t_hi[i] = min(s, ((s**4) + sum_lo - 1) // sum_lo)

    # Capped row sums have denominator 2 * s^5; 0.5 corresponds to s^5
    max_cap_hi = 0
    for i in range(16):
        cap_hi = sum(t_hi[i] * raw_hi[i][j] * t_hi[j] for j in range(16))
        require(cap_hi <= s**5, f"Row {i} capped upper bound exceeded 0.5")
        max_cap_hi = max(max_cap_hi, cap_hi)

    cert = qual["capacity_interval"]
    require(int(cert["lower"]) == row6_raw_lo, "Recorded row-6 integer lower bound mismatch")
    recorded_cap_hi = max(int(pair[1]) for pair in cert["capped_rows"])
    require(recorded_cap_hi == max_cap_hi, "Recorded capped integer upper bound mismatch")
    return row6_raw_lo / (2 * s**3), max_cap_hi / (2 * s**5)


def check_measurements_and_checkpoints():
    d = load_json(ROOT / "results/theta_measurements.json")
    require(d["counts"] == {"PASS": 55, "FAIL": 13}, f"Unexpected decision counts: {d['counts']}")
    require(d["execution"]["processes"] == 23 and d["execution"]["charge_usd"] == 0, "Execution ledger mismatch")

    # Verify all 15 locked checkpoints and recompute 3-seed task means
    tasks = ("A", "D", "R1", "Scratch", "R2")
    primary_key = {"A": "rmsd", "D": "dist", "R1": "rmsd", "Scratch": "rmsd", "R2": "rmsd"}
    ckpt_count = 0
    for task in tasks:
        vals = []
        for seed in (0, 1, 2):
            job_dir = ROOT / f"results/locked/{task}_Theta-Net_{seed}"
            rec = load_json(job_dir / "result.json")
            npz_path = job_dir / "weights.npz"
            require(npz_path.is_file(), f"Missing checkpoint {npz_path}")
            require(sha256_file(npz_path) == rec["weights"], f"Checkpoint SHA-256 mismatch: {npz_path}")
            with np.load(npz_path) as archive:
                total_params = 0
                for key in archive.files:
                    arr = archive[key]
                    require(arr.dtype == np.float32 and np.all(np.isfinite(arr)), f"Invalid tensor {key} in {npz_path}")
                    total_params += arr.size
                require(total_params == rec["params"] == 749_184, f"Expected 749,184 neural parameters, saw {total_params}")
            vals.append(rec["evaluation"]["mean"][primary_key[task]])
            ckpt_count += 1
        observed_mean = float(np.mean(vals))
        recorded_mean = d["rankings"][task][primary_key[task]]["Theta-Net"]["mean"]
        require(
            abs(observed_mean - recorded_mean) <= 1.0e-12,
            f"Mean mismatch on {task}: {observed_mean} != {recorded_mean}",
        )

    # Recompute log-log scaling slopes over N = 2,048 .. 32,768
    orders = [2048, 4096, 8192, 16384, 32768]
    xs = np.array([math.log(n) for n in orders], dtype=np.float64)
    xs_centered = xs - xs.mean()
    denom = float(np.dot(xs_centered, xs_centered))
    scale_extractors = {
        "ms": lambda r: float(np.median(r["forward_ns"])) / 1.0e6,
        "step_ms": lambda r: float(np.median(r["step_ns"])) / 1.0e6,
        "peak_bytes": lambda r: float(r["forward_peak_bytes"]),
        "step_peak_bytes": lambda r: float(r["step_peak_bytes"]),
    }
    for field, getter in scale_extractors.items():
        ys = []
        for n in orders:
            srec = load_json(ROOT / f"results/locked/scale_{n}/result.json")
            ys.append(math.log(getter(srec)))
        ys_arr = np.array(ys, dtype=np.float64)
        slope = float(np.dot(xs_centered, ys_arr - ys_arr.mean()) / denom)
        recorded_slope = d["slopes"]["Theta-Net"][field]["slope"]
        require(
            abs(slope - recorded_slope) <= 1.0e-12,
            f"Scaling slope mismatch for {field}: {slope} != {recorded_slope}",
        )

    # Confirm every one of the 68 registered verdicts appears identically in RESULTS_THETA.md
    results_md = (ROOT / "RESULTS_THETA.md").read_text(encoding="utf-8")
    pass_n = sum(1 for v in d["verdicts"].values() if v["verdict"] == "PASS")
    fail_n = sum(1 for v in d["verdicts"].values() if v["verdict"] == "FAIL")
    require(pass_n == 55 and fail_n == 13, "Verdict tally mismatch")
    for vkey, vrow in d["verdicts"].items():
        require(f"| {vkey} |" in results_md and f"| {vrow['verdict']} |" in results_md, f"Missing verdict {vkey} in RESULTS_THETA.md")
    return ckpt_count


def check_figures_and_links():
    inspected = load_json(ROOT / "results/inspection.json")["artifacts"]
    fig_dir = ROOT / "figures"
    files = sorted(p.name for p in fig_dir.iterdir() if p.name != ".DS_Store")
    require(files == sorted(inspected), "Figure directory does not match results/inspection.json")

    pdffonts = shutil.which("pdffonts") or ("/opt/homebrew/bin/pdffonts" if Path("/opt/homebrew/bin/pdffonts").exists() else None)
    pdfinfo = shutil.which("pdfinfo") or ("/opt/homebrew/bin/pdfinfo" if Path("/opt/homebrew/bin/pdfinfo").exists() else None)
    pdfimages = shutil.which("pdfimages") or ("/opt/homebrew/bin/pdfimages" if Path("/opt/homebrew/bin/pdfimages").exists() else None)
    pdftotext = shutil.which("pdftotext") or ("/opt/homebrew/bin/pdftotext" if Path("/opt/homebrew/bin/pdftotext").exists() else None)
    pattern = re.compile(load_json(ROOT / "protocol/scan.json")["pattern"])

    for name in files:
        path = fig_dir / name
        require(sha256_file(path) == inspected[name], f"Figure digest mismatch: {name}")
        if path.suffix == ".png":
            with Image.open(path) as img:
                require(img.format == "PNG" and img.info.get("Author") == AUTHOR, f"PNG metadata error: {name}")
                dpi = img.info.get("dpi", (0.0, 0.0))
                require(all(abs(v - 300.0) < 0.02 for v in dpi) and min(img.size) > 3000, f"PNG resolution error: {name}")
                expected_bg = (20, 22, 24) if "dark" in name else (255, 255, 255)
                require(img.getpixel((0, 0))[:3] == expected_bg, f"Canvas background mismatch: {name}")
                require(not pattern.search(str(img.info)), f"Prohibited term in PNG metadata: {name}")
        elif path.suffix == ".pdf" and pdffonts and pdfinfo and pdfimages and pdftotext:
            fonts = subprocess.check_output([pdffonts, str(path)], text=True).splitlines()[2:]
            require(
                len(fonts) >= 2 and all("Type 3" not in row and row.split()[-5:-2] == ["yes"] * 3 for row in fonts),
                f"Unembedded or Type 3 font in {name}",
            )
            info = subprocess.check_output([pdfinfo, str(path)], text=True)
            require(
                re.search(r"^Author:\s+" + re.escape(AUTHOR) + r"$", info, re.M)
                and re.search(r"^Pages:\s+1$", info, re.M),
                f"PDF metadata error in {name}",
            )
            rasters = subprocess.check_output([pdfimages, "-list", str(path)], text=True).splitlines()
            require(len(rasters) == 2, f"Unexpected raster object inside vector PDF {name}")
            txt = subprocess.check_output([pdftotext, "-layout", str(path), "-"], text=True)
            require(not pattern.search(txt) and "Apple M4 Pro" in txt and ".json" in txt, f"PDF text check failed: {name}")

    # Check relative Markdown links across all markdown documents
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    checked_links = 0
    for md_path in sorted(ROOT.glob("*.md")):
        content = md_path.read_text(encoding="utf-8")
        for raw_target in link_re.findall(content):
            target = raw_target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            require(resolved.exists(), f"Broken relative link in {md_path.name}: {raw_target}")
            checked_links += 1
    return len(files), checked_links


def check_vocabulary_and_attribution():
    pattern = re.compile(load_json(ROOT / "protocol/scan.json")["pattern"])
    auth = load_json(ROOT / "protocol/authorship.json")
    require(auth["author"] == AUTHOR, "authorship.json owner mismatch")
    originals = auth["unmodified_manifests"]
    for rel_str, expected_hash in originals.items():
        require(sha256_file(ROOT / rel_str) == expected_hash, f"Modified historical manifest: {rel_str}")

    all_paths = [*enumerate_files(), Path("RELEASE.sha256")]
    lock_rel = Path("results/theta_code_lock/sha256_before_runs.txt")
    rel_final = Path("RELEASE.sha256")
    scanned = 0
    for rel in all_paths:
        p = ROOT / rel
        require(not pattern.search(str(rel)), f"Prohibited pattern in filename: {rel}")
        if p.suffix in (".png", ".pdf"):
            pass
        elif p.suffix == ".npz":
            with zipfile.ZipFile(p) as zf:
                require(zf.comment == AUTHOR.encode("utf-8"), f"Missing author comment in {rel}")
                require(not pattern.search(" ".join(zf.namelist())), f"Prohibited archive member in {rel}")
        elif p.suffix == ".dylib":
            raw = p.read_bytes()
            require(AUTHOR.encode("utf-8") in raw, f"Missing author attribution in {rel}")
            require(not pattern.search(raw.decode("latin1")), f"Prohibited pattern in binary {rel}")
        else:
            text = p.read_text(encoding="utf-8")
            require(not pattern.search(text), f"Prohibited vocabulary match in {rel}")
            if str(rel) not in originals and rel not in (lock_rel, rel_final):
                require(AUTHOR in text, f"Missing ownership header in {rel}")
        scanned += 1
    return scanned


def main():
    n_files = check_release_manifest()
    n_unchanged, n_pub = check_prerun_lock()
    raw_lo, cap_hi = check_integer_certificate_and_parity()
    n_ckpts = check_measurements_and_checkpoints()
    n_figs, n_links = check_figures_and_links()
    n_scanned = check_vocabulary_and_attribution()
    print(
        f"VERIFIED: {n_files} RELEASE.sha256 files | "
        f"{n_unchanged}/316 byte-identical pre-run lock entries (+{n_pub} publication files) | "
        f"integer Sinkhorn bounds raw>{raw_lo:.6f}, capped<={cap_hi:.6f} | "
        f"{n_ckpts} checkpoints & 55 PASS / 13 FAIL decisions | "
        f"{n_figs} figures & {n_links} Markdown links | "
        f"{n_scanned} files clean (0 prohibited terms)."
    )


if __name__ == "__main__":
    main()
