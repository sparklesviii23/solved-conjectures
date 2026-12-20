"""Test setup: source path and the run guards (5 ms watchdogs at 10.5 GB).

(c) 2026 Vlad-Andrei Pomirleanu.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from gmt import guard  # noqa: E402

guard.install()
