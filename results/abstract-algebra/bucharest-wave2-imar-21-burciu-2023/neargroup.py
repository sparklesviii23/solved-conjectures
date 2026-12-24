"""Dual (mu_1 = FPdim, eq. (2.10)) of the near-group fusion ring G + k, G = Z/n:
basis g in G and X, gX = X, X^2 = sum_g g + kX.  Reports the minimal dual constant."""
import numpy as np, sys
def run(n, k):
    r = n + 1
    # characters: psi_a (a != 0) with X -> 0, and trivial psi with X -> roots of x^2 = n + kx
    T = []
    for a in range(1, n):
        T.append([np.exp(2j*np.pi*a*g/n) for g in range(n)] + [0])
    for x in [(k + np.sqrt(k*k + 4*n))/2, (k - np.sqrt(k*k + 4*n))/2]:
        T.append([1]*n + [x])
    T = np.array(T, dtype=complex)
    FP = T[-2].real
    nj = (abs(T)**2).sum(1)
    P = np.einsum('il,jl,kl,l->ijk', T, T, T.conj(), 1/FP)/nj[None, None, :]
    return P.real.min()
for n in range(1, 9):
    print('n=%d' % n, ' '.join('k=%d:%.3g' % (k, run(n, k)) for k in range(0, 2*n + 2)))
