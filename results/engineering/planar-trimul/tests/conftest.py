import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "experiments"))

try:  # the 5 ms 10.5 GB watchdog on every test session (Apple GPU runs)
    import memguard  # noqa: E402

    memguard.install(10.5)
except Exception:  # pragma: no cover
    pass
