"""Freeze archived Parseval geometries used by the cloud search (no cost tuples)."""

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
archive = HERE.parent / "qutrit-exact-arsenal-lp/run2-n9/A-Core-6.json"
rows = {}
seen = set()
for name, record in json.loads(archive.read_text()).items():
    weights = np.array(record["c"])
    rays = np.array(record["R"][0]) + 1j * np.array(record["R"][1])
    frame = rays * np.sqrt(weights[:, None])
    assert np.max(abs(frame.conj().T @ frame - np.eye(3))) < 1e-8
    key = frame.tobytes()
    if key not in seen:
        seen.add(key)
        rows["arsenal-" + name] = np.stack((frame.real, frame.imag), -1).tolist()
# These fixtures specify integer rays. Recover the unique Parseval weights.
for name in ["portfolio", "heterogeneous", "belt", "polar_failure", "weyl"]:
    data = json.loads(
        (HERE.parent / "qutrit-075-direct/fixture" / (name + ".json")).read_text()
    )
    raw = np.array(data["rays"])
    rays = raw[..., 0] + 1j * raw[..., 1]
    rays /= np.linalg.norm(rays, axis=-1, keepdims=True)
    projectors = rays[:, :, None] * rays[:, None, :].conj()
    weights = np.linalg.lstsq(
        projectors.reshape(9, 9).T, np.eye(3).ravel(), rcond=None
    )[0]
    assert np.max(abs(weights.imag)) < 1e-10 and min(weights.real) > 0
    frame = rays * np.sqrt(weights.real[:, None])
    assert np.max(abs(frame.conj().T @ frame - np.eye(3))) < 1e-8
    rows["fixture-" + name] = np.stack((frame.real, frame.imag), -1).tolist()
(HERE / "seeds.json").write_text(json.dumps(rows, separators=(",", ":")) + "\n")
print("archived geometries", len(rows))
