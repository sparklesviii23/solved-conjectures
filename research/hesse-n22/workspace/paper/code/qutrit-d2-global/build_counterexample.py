"""Float proposal for the exact counterexample certificate: exact-frame enclosure via the archived Newton
contraction, SDP witness W, and per-triple dual pairs (Y_T, t_T) with Y_T + t_iT I >= W_i."""
import gzip, json, sys
import numpy as np, cvxpy as cp
from common import *
arch = here.parent/"qutrit-clock-84-test"
sys.path[:0] = [str(arch/"search"), str(arch/"cert")]
import adversarial as adv, generate_primal as primal, generate_sub_hesse as gsh
src = sys.argv[1] if len(sys.argv) > 1 else "candidate_three_pair.npy"
R = adv.project(np.load(src))
primal.DENOM = 10**16
tokens, rdenom, R = gsh.refine_rays(R)
data = dict(denom=10**16, rays=tokens, rays_denom=rdenom)
for e in range(25, 9, -1):
    data["center_radius"] = f"1e-{e}"
    try: primal.frame_certificate(data | {"denom": rdenom}); break
    except AssertionError: continue
else: raise SystemExit("no centre radius")
r = value(R, 2.0, details=True); print("float v", r["v"], "dual", r["dual_v"], "centre radius", data["center_radius"])
Wt = r["witness"]; Wt = (Wt + Wt.conj().transpose(0, 2, 1))/2
P = projectors(R); m = masses(R, 2.0)
Wt = Wt/ (np.einsum("iab,iba->", Wt, P).real - np.trace(Wt, axis1=1, axis2=2).real.sum()/3)   # normalise a - b = 1
D = 10**10; q = lambda M: np.round(M*D)/D
Wq = q(Wt.real) + 1j*q(Wt.imag)
Ys, ts, hs = [], [], []
for T in TRIPLES:
    Y = cp.Variable((3, 3), hermitian=True); t = cp.Variable(3)
    cons = [Y + t[k]*np.eye(3) - Wq[i] >> 0 for k, i in enumerate(T)]
    cp.Problem(cp.Minimize(cp.real(cp.trace(Y)) + cp.sum(t)), cons).solve(solver=cp.CLARABEL)
    Yv = (Y.value + Y.value.conj().T)/2 + 2e-7*np.eye(3)
    Ys.append(Yv); ts.append(t.value); hs.append(np.trace(Yv).real + t.value.sum())
hs = np.array(hs); a = np.einsum("iab,iba->", Wq, P).real; b = np.trace(Wq, axis1=1, axis2=2).real.sum()/3
print("float bound (c-b)/(a-b) =", (m @ hs - b)/(a - b))
tok = lambda M: [[[int(round(z.real*D)), int(round(z.imag*D))] for z in row] for row in M]
data.update(alpha=2, witness_denom=D, witness=[tok(w) for w in Wq], Y=[tok(y) for y in Ys],
            t=[[int(round(x*D)) for x in tt] for tt in ts], claimed_upper="13/20")
with gzip.open("counterexample.json.gz", "wt") as f: json.dump(data, f, separators=(",", ":"))
print("wrote counterexample.json.gz")
