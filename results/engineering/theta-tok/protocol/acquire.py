#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Phase zero. Stage opaque public bytes once. No test split is opened."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
CREDIT = "(c) 2026 Vlad-Andrei Pomirleanu"
SPEECH = 96_000_000
REQUESTS = {
    "speech.prefix": ("https://www.openslr.org/resources/12/dev-clean.tar.gz", SPEECH),
    "reference.json": ("https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom=chr12;start=6000000;end=8000000", 2_100_000),
    **{f"pg{n}.txt": (f"https://www.gutenberg.org/cache/epub/{n}/pg{n}.txt", 2_600_000)
       for n in (17489, 2229)},
    "pg33283.tex": ("https://www.gutenberg.org/files/33283/33283-t/33283-t.tex", 2_600_000)
}

def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def acquire():
    if not sys.flags.isolated or (ROOT / 'results/theta_tok_code_lock').exists():
        raise SystemExit("Available only in isolated phase zero.")
    target = ROOT / "protocol/data_manifest.sha256"
    if target.exists():
        raise SystemExit("Already staged.")
    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    total = sum(v[1] for v in REQUESTS.values())
    if total > 120_000_000 or shutil.disk_usage(ROOT).free < (5.2 * (1<<30) + total):
        raise SystemExit("Space limit")
    if sum(f.lstat().st_size for f in ROOT.rglob('*')) + total > 1_100_000_000:
        raise SystemExit("Footprint limit")
    rows = {}
    for name, (url, bound) in REQUESTS.items():
        dest = data / name
        if not dest.exists():
            part = dest.with_suffix(".partial")
            args = ["curl", "--fail", "--silent", "--show-error", "--location", "--proto", "=https",
                    "--max-time", "180", "--max-filesize", str(bound), "--output", str(part)]
            if bound == SPEECH:
                args.extend(["--range", f"0-{SPEECH - 1}"])
            subprocess.run([*args, url], check=True)
            size = part.stat().st_size
            if size > bound or size < (SPEECH if bound == SPEECH else 10000):
                raise ValueError((name, size))
            part.replace(dest)
            dest.chmod(0o444)
        rows[name] = dict(url=url, bytes=dest.stat().st_size, sha256=sha(dest))
        print(name, rows[name]["bytes"], rows[name]["sha256"], flush=True)
    count = sum(x["bytes"] for x in rows.values())
    assert count <= 120_000_000
    (ROOT / "protocol/sources.json").write_text(json.dumps(
        dict(author=CREDIT, fetched_bytes=count, objects=rows,
             speech_extent=[0, SPEECH], scope="Opaque archive prefix, half-open byte extent. Private inputs only."),
        indent=2, sort_keys=True) + "\n")
    ident = {f"data/{n}": x["sha256"] for n, x in rows.items()}
    previous = ROOT.parent / "theta-net-v4"
    frozen = dict(reversed(s.split("  ", 1)) for s in (previous / 'protocol/data_manifest.sha256').read_text().splitlines() if not s.startswith("#"))
    for name in ("7K00.cif.gz", "4V88.cif.gz", "dragon.ply.gz", "Armadillo.ply.gz", "manuscript.ply.gz"):
        ident["../theta-net-v4/data/" + name] = frozen["data/" + name]
    ids = json.loads((ROOT.parent / "theta-net-v3/protocol/inventories.json").read_text())["archives"]
    ident["@R1"] = ids["R1"]
    ident["@Scratch"] = ids["Scratch"]
    with target.open("x") as f:
        print("#", CREDIT, file=f)
        for key in sorted(ident):
            print(ident[key], "  ", key, sep="", file=f)
    print("Transfer bytes", count, flush=True)

if __name__ == "__main__":
    acquire()
