# K2(k) = P * sum_{i>=0} (-1)^i T_{i+1} q^{(k+i)(2k+2i+1)} (1 - q^{2k+2i+1}); print coefficients and check A = K2(1).
import sys
Mx = sys.argv[1]; sys.argv = [sys.argv[0], Mx]
exec(open('gz.py').read().split('for k in range(1, 6):')[0])
T = lambda r: r*(r+1)//2
def K2(k):
    s = [0]*(M+1); i = 0
    while (k+i)*(2*k+2*i+1) <= M:
        e = (k+i)*(2*k+2*i+1)
        s[e] += (-1)**i*T(i+1)
        if e+2*k+2*i+1 <= M: s[e+2*k+2*i+1] -= (-1)**i*T(i+1)
        i += 1
    return mul(P, s)
def sig(m):
    if m != int(m) or m < 1: return 0
    m = int(m); return sum(d for d in range(1, m+1) if m % d == 0)
def lam(m): return sum((0, 1, 0, -1)[d % 4] for d in range(1, m+1) if m % d == 0)
A = [0]+[(sig(n)-lam(n))//4 - sig(n/2)//2 + sig(n/4) if False else None for n in range(1, M+1)]
K = K2(1)
ok = all(4*K[n] == sig(n)-lam(n)-2*sig(n/2)+4*sig(n/4) for n in range(1, M+1))
print('K2(1) == A (Merca Thm 1.1):', ok)
for k in (2, 3, 4):
    K = K2(k); print('K2(%d)' % k, 'min', min(K), 'first', [(n, K[n]) for n in range(M+1) if K[n]][:30])
