"""Reproduce the exact finite checks accompanying three Hesse results."""
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent.parent
CHECKS = [
    ("qutrit-sharp-polar", "check.py", "check.log"),
    ("qutrit-hesse-local", "verify.py", "exact.log"),
    ("qutrit-polar-stability", "constants.py", "exact.log"),
]

for folder, program, log in CHECKS:
    base = ROOT / folder
    with TemporaryDirectory() as work:
        result = run([executable, "-IS", str(base / program)], cwd=work,
                     check=True, text=True, stdout=-1)
    print(folder)
    print(result.stdout, end="")
    if result.stdout != (base / log).read_text():
        raise SystemExit(f"output differs from {folder}/{log}")
print("All three arithmetic logs reproduced.")
