import json, numpy as np
from common import *
out = json.load(open("stage1_full_alpha2.json")); o = [x for x in out if x["kind"] == "three pairs"][0]
x = np.array(o["rays"]); R = x[..., 0] + 1j*x[..., 1]; np.save("candidate_three_pair.npy", R)
print("frame residual", abs(R.T @ R.conj() - 3*np.eye(3)).max(), "norms", np.round(np.linalg.norm(R, axis=1), 12).tolist())
np.set_printoptions(linewidth=200, precision=4, suppress=True)
print(abs(R.conj() @ R.T))
D = abs(np.linalg.det(R[TRIPLES]))**2; prod = np.prod(D[PARTITIONS], axis=1)
for a in (1, 2, 3):
    w = prod**a; w /= w.sum(); s = np.sort(w)[::-1]
    r = value(R, a, details=True)
    print("alpha", a, "v", r["v"], "dual_v", r["dual_v"], r["status"], "| top partition weights", np.round(s[:6], 4), "effective partitions", round(1/(w**2).sum(), 2))
w = prod**2; w /= w.sum(); top = np.argsort(-w)[:4]
for k in top: print("partition", [TRIPLES[t].tolist() for t in PARTITIONS[k]], "weight", round(w[k], 4), "D", np.round(D[PARTITIONS[k]], 4))
print("largest D:", np.round(np.sort(D)[::-1][:8], 4), "max product", prod.max(), "second", np.sort(prod)[-2])
