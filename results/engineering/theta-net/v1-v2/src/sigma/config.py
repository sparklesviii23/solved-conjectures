# (c) 2026 Vlad-Andrei Pomirleanu
"""One parameter shape for all observation families."""

from dataclasses import dataclass
from omega.config import Config as Base


@dataclass(frozen=True)
class Config(Base):
    width: int = 32
    node: int = 96
    pivots: int = 8
    neighbors: int = 16
    dynamic: int = 6
    triangle: int = 16
    expansion: int = 2
    depth: int = 4
    banks: int = 40
    site_width: int = 96
    iterations: int = 4
    ridge: float = 0.50
    reference_qr: bool = True
    cooperative: bool = True
    faces: bool = True
    cavity: bool = True
    screw: bool = True

    @property
    def threshold(self):
        return 80


LENGTH = {"A": 1.5, "D": 3.0, "R1": 5.9, "R2": 1.4}
