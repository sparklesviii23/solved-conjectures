"""Near-real transverse search on the saved hard jointly real frames."""
from pathlib import Path
import json
import numpy as np
from probe import bend, lp
from optimize import adv
here = Path(__file__).resolve().parent
rng = np.random.default_rng(4043)
seeds = ["strict-real", "strict-real-cluster", "local-real-strict", "clusters-irregular-clustered-real", "stress-three-plane-real", "stress-projected-real"]
best = 1
for number in range(25):
    for name in seeds:
        data = json.loads((here.parent / "search" / (name+".json")).read_text())
        rays = np.array(data["rays"]) @ np.array([1, 1j])
        if np.max(abs(rays.imag)) > 1e-9:
            continue
        rays = rays.real
        angles = rng.normal(size=36)
        eta = 10**rng.uniform(-3.5,-0.6)
        moved = bend(rays, angles, eta)
        value = lp(moved)
        if 0 < value < best:
            best = value
            print(number, name, eta, value, flush=True)
            (here/"transverse-best.json").write_text(json.dumps(dict(rays=adv.complex_data(moved),clock=value)))
