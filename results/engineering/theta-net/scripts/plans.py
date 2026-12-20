# (c) 2026 Vlad-Andrei Pomirleanu
"""Preserve the historical schedule fixture for the inherited tests."""

from pathlib import Path
from inputs import SETS

SIGMA = "Sigma-Net"
OMEGA = "Omega-Net"
METHODS = ("Dense", "Pairmixer", OMEGA, SIGMA)
LINEAGE = (
    "Dense",
    "Pairmixer",
    "EGNN",
    "GMT-v1",
    "BMH-Net",
    "KBC-Net",
    OMEGA,
    "Omega2-Net",
    "Xi-Net",
    SIGMA,
)
PUBLIC = ("R1", "Scratch", "R2")
ABLATIONS = ("full", "raw", "no_faces", "sheet_zero", "no_screw")
ORDERS = tuple(2**j for j in range(8, 16))
SEEDS = (0, 1, 2)
PREFIX = Path("results/locked")
CRITERIA = Path("protocol/criteria.json")
LINEAGE_FILE = Path("protocol/lineage.json")
CALIBRATION = Path("protocol/prior.json")


def schedule():
    # Keep one process for one complete seed or one complete scaling order.
    return [
        f"{task}_{method}_{seed}"
        for task in SETS
        for seed in SEEDS
        for method in (METHODS if task in PUBLIC else (SIGMA,))
    ] + [f"scale_{n}" for n in ORDERS]
