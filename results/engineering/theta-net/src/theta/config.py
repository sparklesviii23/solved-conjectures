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
    alpha: float = 0.03
    tether: float = 0.29
    covariance_power: float = 0.625
    radius_rule: int = 3
    coaxial: bool = True
    bridge: int = 1
    short_stack: int = 2
    long_stack: int = 3
    lamination: bool = True
    lam_weight: float = 4.2
    shear: float = 0.42
    kernel: tuple = (1.0, 1.0, 1.0, 1.0, 1.0, 1.0)
    shift: bool = True
    ensemble: bool = True
    orient: bool = True
    disjoint: bool = False
    parallel: float = 0.12
    square: float = 0.20
    threshold_patch: float = 0.45
    separation: int = 6
    binding: float = 1.0
    compliance: float = 0.08
    angle_weight: float = 0.01
    hand_weight: float = 0.0
    raw_weight: float = 0.18
    barrier: float = 0.75
    clearance: float = 8.5
    support_slope: float = 0.4
    cooperative: bool = True
    faces: bool = True
    cavity: bool = True
    screw: bool = True

    @property
    def threshold(self):
        return 80


LENGTH = {"A": 1.5, "D": 3.0, "R1": 5.9, "R2": 1.4}
