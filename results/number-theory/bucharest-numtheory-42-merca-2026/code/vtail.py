# V_L = T_L G_L + sum_{i>=1} (-1)^i (L+i) G_{L+i}  (L even) via Guo-Zeng: G_k = sum_n c(n,k)/(q^2;q^2)_n.
# Test per-n positivity of B_n/(q^2;q^2)_n, B_n = T_L c(n,L) + sum_{i>=1} (-1)^i (L+i) c(n,L+i).
import sys
Mx = sys.argv[1]; sys.argv = [sys.argv[0], Mx]
exec(open('gz4.py').read().split("for k in range(1, 6): print('GZ'")[0])
T = lambda r: r*(r+1)//2
for L in (2, 4, 6):
    bad = []; tot = [0]*(M+1)
    n = L
    while 2*(L+1)*n-L <= M:
        B = [T(L)*x for x in c(n, L)]
        k = L+1
        while k <= n and 2*(k+1)*n-k <= M:
            B = [x+(-1)**(k-L)*k*y for x, y in zip(B, c(n, k))]; k += 1
        D = divq2(B, n); tot = [x+y for x, y in zip(tot, D)]
        if min(D) < 0: bad.append((n, next(i for i, x in enumerate(D) if x < 0)))
        n += 1
    print('L', L, 'per-n negative:', bad[:6], '| total min', min(tot))
