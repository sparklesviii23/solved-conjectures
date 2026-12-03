"""Structure of the optimal tilt on Hesse: generator K with U_opt = U_polar exp(K), in the polar basis."""
from itertools import combinations
import numpy as np
from scipy.linalg import logm
from lock import hesse
np.set_printoptions(precision=4, suppress=True, linewidth=160)
H = hesse(); S = (0, 1, 3, 4); R = H[list(S)]; tr = list(combinations(range(4), 3))
U = np.load("../../qutrit-four-label-theorem/hesse_tilted_bases.npy")
def polar(X): u, _, w = np.linalg.svd(X); return u @ w
for t, T in enumerate(tr):
    X = R[list(T)].T; Pol = polar(X); Uo = U[t].copy()
    for k in range(3): Uo[:, k] *= np.exp(-1j*np.angle(np.vdot(Pol[:, k], Uo[:, k])))      # fix column phases
    K = logm(Pol.conj().T @ Uo); d = [k for k in range(4) if k not in T][0]
    fid = [abs(np.vdot(R[T[k]], Uo[:, k]))**2 for k in range(3)]; sac = int(np.argmin(fid))
    print("triple", T, "fourth", d, "sacrificed local column", sac, "(label %d)" % T[sac], " anti-Hermitian error %.1e" % abs(K + K.conj().T).max())
    print(" |K| =\n", abs(K)); print(" arg K (deg) =\n", np.degrees(np.angle(K)))
    c = Pol.conj().T @ R[d]; print(" fourth ray in polar coordinates: |c| =", abs(c), " arg (deg) =", np.degrees(np.angle(c)))
