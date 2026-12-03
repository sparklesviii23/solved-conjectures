"""Float proposal for the v = 4/5 control: triple roofs (H_T, d_T) for Hesse with isotropic costs A_i = I - P_i.
Output entries are in Q(sqrt(-3)): real part rational, imaginary part a rational multiple of sqrt(3)."""
import json
from itertools import combinations
import numpy as np, cvxpy as cp
W = np.exp(2j*np.pi/3); v = 0.8
rays = [np.roll(np.array([0, 1, -W**k]), j)/np.sqrt(2) for j in range(3) for k in range(3)]
P = [np.outer(r, r.conj()) for r in rays]
B = [(1-v)*2/3*np.eye(3) - (np.eye(3) - p) for p in P]
D = 10**9; out = []; worst = -9
for T in combinations(range(9), 3):
    H = cp.Variable((3, 3), hermitian=True); d = cp.Variable(3)
    cons = [H + d[k]*np.eye(3) - B[i] >> 0 for k, i in enumerate(T)] + [cp.sum(d) == 0]
    cp.Problem(cp.Minimize(cp.real(cp.trace(H))), cons).solve(solver=cp.CLARABEL)
    Hv = (H.value + H.value.conj().T)/2 + 1e-6*np.eye(3); dv = d.value - d.value.mean()
    worst = max(worst, np.trace(Hv).real)
    dq = [int(round(x*D)) for x in dv]; dq[2] = -dq[0] - dq[1]
    out.append(dict(H=[[[int(round(z.real*D)), int(round(z.imag/np.sqrt(3)*D))] for z in row] for row in Hv], d=dq))
print("largest tr H_T (must be <= -delta):", worst, " expected about 1+2*t3 - 13/5 =", (1+2*(1+4*np.cos(np.pi/9))/6) - 2.6)
json.dump(dict(denom=D, roofs=out), open("hesse_four_fifths.json", "w"), separators=(",", ":"))
