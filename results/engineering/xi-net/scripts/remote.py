# (c) 2026 Vlad-Andrei Pomirleanu
import contextlib, sys
from pathlib import Path
from compare import run

if __name__ == "__main__":
    with contextlib.redirect_stdout(sys.stderr):
        run("cuda", sys.argv[1], 3)
    print(Path(f"results/{sys.argv[1]}_cuda.json").read_text())
