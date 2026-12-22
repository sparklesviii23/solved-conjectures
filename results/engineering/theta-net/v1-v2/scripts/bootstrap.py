# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed local interpreter, module paths and writable caches."""

import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = ROOT / ".cache/env/bin/python"
MODULES = ("scripts", "src", "core/src", "core/protocol", "controls", "analysis")


def environment():
    safe = {
        k: os.environ[k]
        for k in ("HOME", "USER", "TMPDIR", "LANG", "LC_ALL", "TERM")
        if k in os.environ
    }
    return dict(
        safe,
        PATH=f"{PYTHON.parent}:/usr/bin:/bin:/usr/sbin:/sbin",
        PYTHONPATH=os.pathsep.join(str(ROOT / p) for p in MODULES),
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONNOUSERSITE="1",
        MPLCONFIGDIR=str(ROOT / ".cache/mpl"),
        XDG_CACHE_HOME=str(ROOT / ".cache"),
        UV_OFFLINE="1",
        OMEGA_INPUT=str(ROOT.parent / "kbc-net/data/jobs"),
        OMP_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
        THETA_LOCAL="1",
    )


def start():
    os.chdir(ROOT)
    if os.environ.get("THETA_LOCAL") != "1" or Path(sys.prefix) != ROOT / ".cache/env":
        os.execve(PYTHON, [str(PYTHON), "-B", *sys.argv], environment())
    import sitecustomize

    if not getattr(sitecustomize, "ACTIVE", False):
        raise RuntimeError("Missing local process guard")
    from omega.guards import install

    install()
