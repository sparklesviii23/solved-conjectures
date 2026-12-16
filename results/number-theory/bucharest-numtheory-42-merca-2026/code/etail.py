# Fixed n: e_k = x^k a_k b_{n-k}, x = q^{2n-1}, a_k = (-q;q^2)_k/(q^2;q^2)_{k-1}, b_m = (-q;q^2)_m/(q^2;q^2)_m.
# E_n(k) = sum_{j=k}^n (-1)^{j-k} e_j. Test E_n(k) >= 0 and E_n(k) - E_n(k+1) >= 0 (as power series up to q^M).
import sys
Mx = sys.argv[1]; NN = int(sys.argv[2]); sys.argv = [sys.argv[0], Mx]
exec(open('gz.py').read().split('for k in range(1, 6):')[0])
def e(n, k):
    t = mono((2*n-1)*k)
    for i in range(k): t = times1p(t, 2*i+1)
    for i in range(1, k): t = inv1m(t, 2*i)
    for i in range(n-k): t = times1p(t, 2*i+1)
    for i in range(1, n-k+1): t = inv1m(t, 2*i)
    return t
fails = []
for n in range(1, NN+1):
    es = {k: e(n, k) for k in range(1, n+1)}
    E = {n+1: [0]*(M+1)}
    for k in range(n, 0, -1): E[k] = [x-y for x, y in zip(es[k], E[k+1])]
    for k in range(1, n+1):
        if min(E[k]) < 0: fails.append(('E<0', n, k))
        d = [x-y for x, y in zip(E[k], E[k+1])]
        if min(d) < 0: fails.append(('E dec fails', n, k, next(i for i, x in enumerate(d) if x < 0)))
print('fails:', fails[:20], 'count', len(fails))
# iterated tails
fails2 = []
for n in range(1, NN+1):
    es = {k: e(n, k) for k in range(1, n+1)}
    E1 = {n+1: [0]*(M+1)}
    for k in range(n, 0, -1): E1[k] = [x-y for x, y in zip(es[k], E1[k+1])]
    E2 = {n+1: [0]*(M+1)}
    for k in range(n, 0, -1): E2[k] = [x-y for x, y in zip(E1[k], E2[k+1])]
    for k in range(1, n+1):
        if min(E2[k]) < 0: fails2.append((n, k, next(i for i, x in enumerate(E2[k]) if x < 0)))
print('E2 fails:', fails2[:20], 'count', len(fails2))
