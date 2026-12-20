# (c) 2026 Vlad-Andrei Pomirleanu
"""Build the local interval kernel outside the measured region."""

import subprocess
from pathlib import Path
from protect import digest

ROOT = Path(__file__).resolve().parents[1]
src = ROOT / "src/theta/partition.cpp"
target = ROOT / "native/partition.dylib"

if __name__ == "__main__":
    if (ROOT / "results/theta_code_lock/sha256_before_runs.txt").exists():
        raise ValueError("A frozen executable is already registered")
    subprocess.run(
        [
            "clang++",
            "-std=c++17",
            "-O3",
            "-mcpu=native",
            "-ffp-contract=fast",
            "-dynamiclib",
            "-Wl,-install_name,@rpath/partition.dylib",
            str(src),
            "-o",
            str(target),
        ],
        check=True,
    )
    print(digest(target))
