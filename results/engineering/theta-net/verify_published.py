#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Standalone clean-checkout verifier for the published Theta-Net (v1.0 & v2.0) directory."""

import hashlib
import json
import math
import re
import shutil
import subprocess
import zipfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
EXPECTED_V2_LOCK_SHA256 = "3b417a0d233b3e731fe6d37b7fa102584d2902758d9c634432b3cf28fb0ad310"
EXPECTED_V1_LOCK_SHA256 = "032786fef8f99c27d76af89895498ebcd0db8833601cc10cac75e506ee90b265"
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
EXCLUDED_PARTS = frozenset({".cache", ".git", "__pycache__", ".DS_Store", ".pytest_cache", ".ruff_cache"})
V2_SLUGS = (
    "fig1_v2_scaling_262k",
    "fig2_large_ribbon_multigrid",
    "fig3_twelve_model_accuracy",
    "fig4_parity_determinism",
)
V1_SLUGS = (
    "fig1_lineage_pareto",
    "fig2_teichmuller_contacts",
    "fig3_public_geometry",
    "fig4_scaling_parity",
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
    actual_files = [p.as_posix() for p in enumerate_files()]
    require(sorted(recorded) == actual_files, "RELEASE.sha256 file inventory mismatch")
    for rel_str, expected in recorded.items():
        observed = sha256_file(ROOT / rel_str)
        require(observed == expected, f"SHA-256 mismatch for {rel_str}: {observed} != {expected}")
    return len(recorded)


def check_prerun_locks():
    lock_v2 = ROOT / "results/theta_v2_code_lock/sha256_before_runs.txt"
    pin_v2 = load_json(ROOT / "results/theta_v2_code_lock/inventory.json")
    require(sha256_file(lock_v2) == EXPECTED_V2_LOCK_SHA256, "Unexpected v2 pre-run lock digest")
    require(pin_v2["sha256"] == EXPECTED_V2_LOCK_SHA256 and pin_v2["count"] == 623, "v2 inventory.json mismatch")

    rows = [line for line in lock_v2.read_text(encoding="utf-8").splitlines() if line.strip()]
    require(len(rows) == 623, "Unexpected v2 pre-run lock row count")
    unchanged = 0
    modified = set()
    for row in rows:
        expected, rel_str = row.split("  ", 1)
        target = ROOT / rel_str
        require(target.is_file(), f"Missing v2 pre-run enrolled file: {rel_str}")
        if sha256_file(target) == expected:
            unchanged += 1
        else:
            modified.add(rel_str)
    require(
        modified == PUBLICATION_UPDATES,
        f"Unexpected modified v2 pre-run files: {sorted(modified ^ PUBLICATION_UPDATES)}",
    )

    lock_v1 = ROOT / "results/theta_code_lock/sha256_before_runs.txt"
    pin_v1 = load_json(ROOT / "results/theta_code_lock/inventory.json")
    require(sha256_file(lock_v1) == EXPECTED_V1_LOCK_SHA256 and pin_v1["count"] == 316, "Archival v1 lock mismatch")
    return unchanged, len(modified)


def check_integer_certificates_and_parity():
    qual = load_json(ROOT / "results/qualification.json")
    summary = qual["summary"]
    require(summary["tests"] == 1428, f"Expected 1,428 Phase 1 tests, saw {summary['tests']}")
    require(summary["directional"] == 168, f"Expected 168 parity checks, saw {summary['directional']}")
    require(summary["max_output"] < 1.0e-5, f"Output parity exceeded 10 ppm: {summary['max_output']}")
    require(summary["max_gradient"] < 1.0e-5, f"Gradient parity exceeded 10 ppm: {summary['max_gradient']}")
    require(summary["mismatches"] == 0 and summary["repeats"] == 3, "Non-zero repeat mismatches")

    for backend, loc in qual["local"].items():
        sub = loc["subnormals"]
        require(sub["count"] == 16_777_214 and sub["bit_errors"] == 0, f"Subnormal failure on {backend}")
        require(loc["changed_bits"] == 0 and loc["scramble_cases"] >= 18, f"Scramble failure on {backend}")
        v2_loc = loc["v2"]
        require(v2_loc["word_errors"] == 0 and v2_loc["stream_bits"] == 0, f"Bit drift on {backend}")
        require(v2_loc["stream_gradient"] < 1.0e-6 and v2_loc["reverse_gradient"] < 1.0e-6, f"Adjoint drift on {backend}")
        require(v2_loc["rank"]["minimum"] >= 2040 and v2_loc["rank"]["product"]["exact_lower"] >= 2032, f"Rank bound on {backend}")

    cap = qual["capacity_interval"]
    raw_denom = int(cap["denominator"])
    raw_row6_lo = int(cap["lower"])
    require(cap["row"] == 6 and raw_row6_lo * 2 > raw_denom, "Raw Sinkhorn integer lower bound failed to prove > 0.5")
    cap_denom = int(cap["capped_denominator"])
    max_capped_hi = max(int(bounds[1]) for bounds in cap["capped_rows"])
    require(max_capped_hi * 2 <= cap_denom, "Capped Sinkhorn integer upper bound exceeded 0.5")
    return raw_row6_lo / raw_denom, max_capped_hi / cap_denom


def check_measurements_and_checkpoints():
    d = load_json(ROOT / "results/theta_v2_measurements.json")
    require(d["lock"]["sha256"] == EXPECTED_V2_LOCK_SHA256, "Measurement lock mismatch")
    require(d["restore"] == {"changed": 0, "checkpoints": 34, "predictions": 3883}, "v2 replay mismatch")

    v2_ckpts = sorted((ROOT / "results/locked").glob("*Theta-Net v2*/weights.npz"))
    v1_ckpts = sorted((ROOT / "results/locked").glob("*Theta-Net_[012]/weights.npz"))
    require(len(v2_ckpts) == 15 and len(v1_ckpts) == 15, f"Expected 15 v2 + 15 v1 checkpoints, saw {len(v2_ckpts)}, {len(v1_ckpts)}")

    a_rmsd = d["rankings"]["A"]["rmsd"]["Theta-Net v2"]
    a_agr = d["rankings"]["A"]["agreement"]["Theta-Net v2"]
    d_dist = d["rankings"]["D"]["dist"]["Theta-Net v2"]
    r1_rmsd = d["rankings"]["R1"]["rmsd"]["Theta-Net v2"]
    r2_rmsd = d["rankings"]["R2"]["rmsd"]["Theta-Net v2"]
    r2_bond = d["rankings"]["R2"]["bond"]["Theta-Net v2"]
    require(a_rmsd["rank"] == 1 and math.isclose(a_rmsd["mean"], 4.2124404, rel_tol=1e-6), "Benchmark A RMSD mismatch")
    require(a_agr["mean"] >= 0.490, "Benchmark A agreement mismatch")
    require(d_dist["rank"] == 1 and math.isclose(d_dist["mean"], 0.23037, rel_tol=1e-4), "Falsifier D mismatch")
    require(r1_rmsd["rank"] == 1 and r2_rmsd["rank"] == 1 and r2_bond["rank"] == 1, "Public rank mismatch")
    require(d["contacts"]["Scratch_grouped"]["Theta-Net v2"]["hits"] == 67, "R1-Scratch hit count mismatch")
    require(d["funnels"]["Scratch"]["group"]["reached"]["hits"] == 4, "Dipole survivor count mismatch")
    require(d["funnels"]["Scratch"]["group"]["via_weld"]["hits"] == 18, "Weld survivor count mismatch")
    require("262144" in d["grid"]["Theta-Net v2"] and "32768" in d["ribbons"], "Missing frontier scaling records")

    pass_total = sum(v["PASS"] for v in d["counts"].values())
    fail_total = sum(v["FAIL"] for v in d["counts"].values())
    require(pass_total == 91 and fail_total == 10, f"Unexpected decision totals: {pass_total} PASS / {fail_total} FAIL")
    return len(v2_ckpts) + len(v1_ckpts), pass_total, fail_total


def check_figures_and_links():
    pattern = re.compile(load_json(ROOT / "protocol/scan.json")["pattern"])
    fig_dir = ROOT / "figures"
    expected_names = sorted(
        f"{slug}_{suf}" for slug in (*V2_SLUGS, *V1_SLUGS) for suf in ("dark.png", "light.png", "light.pdf")
    )
    actual_names = sorted(p.name for p in fig_dir.iterdir() if p.name != ".DS_Store")
    require(actual_names == expected_names, f"Figure directory mismatch: {set(actual_names) ^ set(expected_names)}")

    pdffonts = shutil.which("pdffonts")
    pdfinfo = shutil.which("pdfinfo")
    pdfimages = shutil.which("pdfimages")
    pdftotext = shutil.which("pdftotext")

    for name in expected_names:
        path = fig_dir / name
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

    link_re = re.compile(r"(?<!\\)!?\[[^\]]+\]\(([^)\s]+)\)")
    math_re = re.compile(r"```.*?```|\\\[.*?\\\]|\\\(.*?\\\)|\$\$.*?\$\$|\$[^$\n]+\$", re.S)
    checked_links = 0
    for md_path in sorted(ROOT.glob("*.md")):
        content = math_re.sub("", md_path.read_text(encoding="utf-8"))
        for raw_target in link_re.findall(content):
            target = raw_target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md_path.parent / target).resolve()
            require(resolved.exists(), f"Broken relative link in {md_path.name}: {raw_target}")
            checked_links += 1
    return len(expected_names), checked_links


def check_vocabulary_and_attribution():
    pattern = re.compile(load_json(ROOT / "protocol/scan.json")["pattern"])
    auth = load_json(ROOT / "protocol/authorship.json")
    require(auth["author"] == AUTHOR, "authorship.json owner mismatch")
    originals = auth["unmodified_manifests"]
    for rel_str, expected_hash in originals.items():
        require(sha256_file(ROOT / rel_str) == expected_hash, f"Modified historical manifest: {rel_str}")

    all_paths = [*enumerate_files(), Path("RELEASE.sha256")]
    exempt_ownership = {
        Path("results/theta_v2_code_lock/sha256_before_runs.txt"),
        Path("results/theta_code_lock/sha256_before_runs.txt"),
        Path("RELEASE.sha256"),
    }
    scanned = 0
    for rel in all_paths:
        p = ROOT / rel
        require(not pattern.search(rel.as_posix()), f"Prohibited pattern in filename: {rel}")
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
            if rel.as_posix() not in originals and rel not in exempt_ownership:
                require(AUTHOR in text, f"Missing ownership header in {rel}")
        scanned += 1
    return scanned


def main():
    n_files = check_release_manifest()
    n_unchanged, n_pub = check_prerun_locks()
    raw_lo, cap_hi = check_integer_certificates_and_parity()
    n_ckpts, n_pass, n_fail = check_measurements_and_checkpoints()
    n_figs, n_links = check_figures_and_links()
    n_scanned = check_vocabulary_and_attribution()
    print(
        f"VERIFIED: {n_files} RELEASE.sha256 files | "
        f"{n_unchanged}/623 byte-identical v2 pre-run lock entries (+{n_pub} publication files) & v1 lock | "
        f"integer Sinkhorn bounds raw>{raw_lo:.6f}, capped<={cap_hi:.6f} | "
        f"{n_ckpts} checkpoints (3,883 byte-exact replays) & {n_pass} PASS / {n_fail} FAIL decisions | "
        f"{n_figs} vector/300-DPI figures & {n_links} Markdown links | "
        f"{n_scanned} files clean (0 prohibited terms)."
    )


if __name__ == "__main__":
    main()
