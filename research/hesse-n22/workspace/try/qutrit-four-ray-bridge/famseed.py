"""FLOAT: write Q2-style records on the reducible family R(h) (for polish seeding and certificate building)."""
import json, numpy as np, bridge as B
from family import R
with open("out/family_seeds.jsonl", "w") as f:
    for i, k in enumerate([2.0, 2.3, 2.5, 2.5791]):
        h = (k - 1) / (k + 1) * (1 - 1e-4); r = B.normalize(R(h))
        f.write(json.dumps(dict(mode="q2", family="4", kappa=k, idx=900 + i, sub=4, seed="family", value=B.eps_lock(r), z=B.z_from_rays(r, k).tolist(), rays=[r.real.tolist(), r.imag.tolist()])) + "\n")
r = B.normalize(R(0.46))
json.dump(dict(mode="q2", family="4", kappa=2.7037, idx=946, sub=4, seed="family-h0.46", value=B.eps_lock(r), rays=[r.real.tolist(), r.imag.tolist()]), open("out/family_h046.jsonl", "w")); print("ok")
