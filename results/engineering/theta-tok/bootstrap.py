# (c) 2026 Vlad-Andrei Pomirleanu
"""Route numerical work through one isolated interpreter and one workspace."""
from pathlib import Path
import os
import sys

ROOT = Path(__file__).resolve().parent
LOCK = ROOT / "results/theta_tok_code_lock/sha256_before_runs.txt"
PYTHON = ROOT.parent / "theta-net-v2/.cache/env/bin/python"

def bind():
    if sys.platform != "darwin" or not PYTHON.is_file():
        raise SystemExit("Local replay requires the registered Apple environment.")
    os.chdir(ROOT)
    work = ROOT / ".work"
    for name in ("tmp", "home", "cache", "mpl", "build", "cache/clang"):
        (work / name).mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, HOME=str(work / "home"), TMPDIR=str(work / "tmp"),
               PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1", PYTHONHASHSEED="0",
               PYTHONPATH=os.pathsep.join(map(str, (ROOT, ROOT / "src", ROOT / "scripts"))),
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="4",
               XDG_CACHE_HOME=str(work / "cache"), MPLCONFIGDIR=str(work / "mpl"),
               CLANG_MODULE_CACHE_PATH=str(work / "cache/clang"), UV_OFFLINE="1",
               PIP_NO_INDEX="1", PIP_DISABLE_PIP_VERSION_CHECK="1", TOK_HOME=str(ROOT),
               PATH=str(PYTHON.parent) + os.pathsep + os.environ["PATH"])
    if os.environ.get("TOK_OFFLINE") != str(ROOT):
        # Both the runtime and inherited native processes are confined.
        profile = ('(version 1)(allow default)(deny network*)'
                   f'(deny file-write* (subpath "{ROOT.parent}"))'
                   f'(allow file-write* (subpath "{ROOT}"))'
                   f'(deny file-write* (subpath "{ROOT}/data"))')
        if not LOCK.exists() and "--precheck" not in sys.argv:
            for path in (ROOT / "data", ROOT.parent / "theta-net-v4/data",
                         ROOT.parent / "xi-net/.cache/holdout.pkl",
                         *ROOT.parent.glob("kbc-*-eval/data/jobs/R1.pkl")):
                profile += f'(deny file-read-data (subpath "{path}"))'
        os.execve("/usr/bin/sandbox-exec",
                  ["sandbox-exec", "-p", profile, str(PYTHON), "-B", *sys.argv],
                  dict(env, TOK_OFFLINE=str(ROOT)))
    import sitecustomize
    if not getattr(sitecustomize, "OFFLINE", False) or sys.flags.optimize:
        raise SystemExit("Offline execution and active checks required.")
    if Path(sys.prefix) != PYTHON.parents[1]:
        raise SystemExit("Unexpected interpreter")
    sys.path[0:0] = env["PYTHONPATH"].split(os.pathsep)
