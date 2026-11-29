"""Deterministic numerical replay. The Markdown proof supplies exact claims."""
import numpy as np

def chain(springs):
    s = np.asarray(springs)
    return np.diag(s[:-1] + s[1:]) - np.diag(s[1:-1], 1) - np.diag(s[1:-1], -1)

checks = 0
for m in range(2, 8):
    n = 2*m
    for a in (0.19, 0.31, 0.43, 0.51, 0.58):
        k = np.array([1 if j % 2 == 0 else a for j in range(n+1)], dtype=float)
        K0 = chain(k)
        lam, U = np.linalg.eigh(K0)
        lo, hi = m-1, m
        if (lam[hi]-lam[lo])/2 >= 1-a:
            continue
        ratio = lam[hi]/lam[lo]
        for j in range(1,n):
            slopes = (U[j-1,[lo,hi]] - U[j,[lo,hi]])**2
            assert slopes[1] > ratio*slopes[0] if j%2 else slopes[1] < slopes[0]
            checks += 1
        for is_mass in (False,True):
            for j in range(n if is_mass else n+1):
                v = np.zeros(n)
                mass = np.ones(n)
                s = k.copy()
                t = 0.13
                if is_mass:
                    v[j] = 1
                    mass[j] += t
                else:
                    if j > 0: v[j-1] = 1
                    if j < n: v[j] = -1
                    s[j] += t
                K = chain(s)
                Mscale = 1/np.sqrt(mass)
                l, W = np.linalg.eigh(Mscale[:,None]*K*Mscale[None,:])
                for j2 in (lo,hi):
                    z = l[j2]
                    if min(abs(z-lam)) < 1e-6:
                        continue
                    A = K0 - z*np.eye(n)
                    y = np.linalg.solve(A,v)
                    q = v@y
                    f = -z if is_mass else 1.0
                    assert np.isclose(-1/(f*q),t,rtol=1e-5)
                    predicted = y[[0,-1]]**2/(y@y+(q/z if is_mass else 0))
                    assert np.allclose(predicted, (Mscale[[0,-1]]*W[[0,-1],j2])**2,rtol=1e-5,atol=1e-10)
                    checks += 2
                i = m
                R1 = np.sum(1/s[:i+1])
                R2 = np.sum(1/s[i+1:])
                compliance = np.linalg.inv(K)[i,i]
                assert np.isclose(compliance, R1*R2/(R1+R2))
                assert (compliance == np.linalg.inv(K0)[i,i]) if is_mass else compliance < np.linalg.inv(K0)[i,i]
                checks += 2
print(f"{checks} numerical checks passed")
