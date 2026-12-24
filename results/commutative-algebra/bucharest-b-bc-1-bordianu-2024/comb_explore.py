# Explore U_L = T_L/(1-t)^{floor(L/3)+1}, T_L = sum_{N<=L} tau_N, tau_N = w tau_{N-1} + t w tau_{N-2}, w = 1-t.
# Claim: (1-t)^{f(n)} H_{I_n} = t^2 T_{n-2} / (1-t)^{m}, m = n - f(n).
import sys
from math import comb
K = int(sys.argv[1]); LMAX = int(sys.argv[2])
def pmul(a, b):
    r = [0]*(K+1)
    for i, x in enumerate(a):
        if x == 0 or i > K: continue
        for j, y in enumerate(b):
            if i+j > K: break
            r[i+j] += x*y
    return r
def padd(a, b): return [x+y for x, y in zip(a, b)]
def tr(a): return (a+[0]*(K+1))[:K+1]
W = tr([1, -1]); T1 = tr([0, 1]); TW = tr([0, 1, -1])
def divw(a, e):
    a = a[:]
    for _ in range(e):
        for i in range(1, K+1): a[i] += a[i-1]
    return a
tau = [tr([1]), W]
for N in range(2, LMAX+1): tau.append(padd(pmul(W, tau[-1]), pmul(TW, tau[-2])))
T = [tau[0]]
for N in range(1, LMAX+1): T.append(padd(T[-1], tau[N]))
# check identity against beta formula for small n
def beta(n, q, k): return sum((-1)**(k-j)*comb(q-j, k-j)*(comb(n, j)-comb(n-j+1, j)) for j in range(k+1))
for n in range(2, min(LMAX+2, 40)):
    f = (2*n+1)//3; m = n-f
    X = [0, 0]+divw(T[n-2], m)[:K-1]
    assert all(X[k] == beta(n, f, k) for k in range(min(f, K)+1)), n
print('identity ok')
for L in range(LMAX+1):
    m = L//3+1
    U = divw(T[L], m)
    # min e with T_L/w^e >= 0
    e = 0
    while min(divw(T[L], e)) < 0: e += 1
    print(L, 'm', m, 'mine', e, 'minU', min(U), 'U[:12]', U[:12])
