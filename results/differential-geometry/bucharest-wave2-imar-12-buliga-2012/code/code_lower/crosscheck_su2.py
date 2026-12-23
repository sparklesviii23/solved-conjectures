"""Independent check: exact SU(2) distances (matrix exponential shooting, code_upper/srdist.py)
on the rescaled ball, s = eps^2.  The obstruction n . Delta_eps(C) must equal
2|n|_1 ell_C eps^2 + O(eps^4), while n . Delta_0(C) = 0 to O(|xi|^2) for every Heisenberg config
near C; we print n . (Delta_eps(C) - Delta_0(C)) / (2 |n|_1 eps^2)."""
import json
import os
import sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_upper"))
import srdist  # noqa: E402
import heis1 as H  # noqa: E402
import perturb as P  # noqa: E402

G = srdist.LieSR(1)
Yf = P.make_Yfun(*P.su2_pert())


def check(C, label):
    J = H.jacobian(C)
    n, S, _ = H.cokernel(J)
    nn = 2 * np.sum(np.abs(n))
    ell = n @ H.D1_vector(C, Yf, 200) / nn
    D0 = H.dist_matrix(C)
    print(f"[{label}] ell_C(su2) from first-variation formula = {ell:+.8e}")
    for eps in (0.2, 0.1, 0.05, 0.025):
        De = np.array([G.dist_rescaled(C[i], C[j], eps)[0] for i, j in H.pairs(len(C))])
        print(f"   eps={eps:<6} n.(D_eps - D_0)/(2|n|_1 eps^2) = {n @ (De - D0) / nn / eps**2:+.8e}"
              f"   max|D_eps-D_0|/eps^2 = {np.max(np.abs(De - D0)) / eps**2:.4f}")


rep = json.load(open("lower_bound_report.json"))
check([np.array(p) for p in rep[4]["config"]], "random config #5")
if os.path.exists("best_config_su2.json"):
    check([np.array(p) for p in json.load(open("best_config_su2.json"))["config"]], "optimised config")
