# (c) 2026 Vlad-Andrei Pomirleanu
"""Identify the interpreter and local arithmetic libraries without a network query."""

from bootstrap import start

if __name__ == "__main__":
    start()

import platform
from pathlib import Path
from importlib.metadata import version
import subprocess
from inputs import AUTHOR, serialize
from protect import digest

HOST = Path("protocol/host.json")


def describe():
    packages = ("numpy", "scipy", "mlx", "torch", "biopython", "matplotlib", "pillow", "pytest", "reportlab", "charset-normalizer")

    def sysctl(key):
        return subprocess.check_output(["/usr/sbin/sysctl", "-n", key], text=True).strip()

    return dict(
        author=AUTHOR,
        cpu=sysctl("machdep.cpu.brand_string"),
        ram=int(sysctl("hw.memsize")),
        machine=platform.machine(),
        macos=platform.mac_ver()[0],
        python=platform.python_version(),
        libraries={p: version(p) for p in packages},
        native={p.name:digest(p) for p in sorted(Path("native").glob("*.dylib"))},
    )


def require_host():
    d = describe()
    if HOST.read_text() != serialize(d) or d["cpu"] != "Apple M4 Pro" or d["machine"] != "arm64":
        raise RuntimeError("Host arithmetic configuration changed")


if __name__ == "__main__":
    from seal import LOCK

    if not HOST.exists() and not LOCK.exists():
        with HOST.open("x") as f:
            f.write(serialize(describe()))
    require_host()
