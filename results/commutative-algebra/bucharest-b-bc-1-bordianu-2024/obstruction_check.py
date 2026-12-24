# Checks for proof_comb.md (B-BC-1, structural route).
# (1) exact identity (1-t)^{f(n)} H_{I_n} = t^2 T_{n-2} / (1-t)^{m(n)}, m = n - f, T_L = 1 + w T_{L-1} + t w T_{L-2}
# (2) closed form T_L = 1/t^2 + c1 r1^L + c2 r2^L, r1,r2 roots of x^2 = w x + t w; c1 != 0; r1 <= 1.5 sqrt(w) on (0,1)
# (3) the lag-survival inequality: m(n) - m(n-j) <= ceil(j/3), and ceil(j/3) >= j/2 only for j = 1, 2
# Replay: python3 -I obstruction_check.py
from fractions import Fraction as F
from math import comb, sqrt, ceil
def beta(n, q, k): return sum((-1)**(k-j)*comb(q-j, k-j)*(comb(n, j)-comb(n-j+1, j)) for j in range(k+1))
K = 80
def mul(a, b):
    r = [0]*(K+1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i+j > K: break
                r[i+j] += x*y
    return r
def add(a, b): return [x+y for x, y in zip(a, b)]
def tr(p): return (list(p)+[0]*(K+1))[:K+1]
W, TW = tr([1, -1]), tr([0, 1, -1])
T = [tr([1]), tr([2, -1])]
for L in range(2, 60): T.append(add(tr([1]), add(mul(W, T[-1]), mul(TW, T[-2]))))
def divw(a, e):
    a = a[:]
    for _ in range(e):
        for i in range(1, K+1): a[i] += a[i-1]
    return a
ok = True
for n in range(2, 60):
    f = (2*n+1)//3; m = n-f
    assert m == (n+1)//3
    X = [0, 0]+divw(T[n-2], m)[:K-1]
    ok &= all(X[k] == beta(n, f, k) for k in range(min(f, K-2)+1))
print('(1) identity beta^{f(n)}_k(I_n) = [t^k] t^2 T_{n-2}/(1-t)^{m(n)} for 2<=n<60:', ok)
bad = []
for i in range(1, 200):
    t = i/200; w = 1-t; s = sqrt(w*(1+3*t))
    r1, r2 = (w+s)/2, (w-s)/2
    c1 = ((1+w-1/t**2)-r2*(1-1/t**2))/(r1-r2); c2 = (1-1/t**2)-c1
    for L in (0, 1, 5, 12):
        val = sum(T[L][k]*t**k for k in range(K+1)) if L < 3 else None
    # check closed form at L = 7 by direct polynomial evaluation (T_7 has degree <= 7)
    T7 = sum(T[7][k]*t**k for k in range(K+1))
    cf = 1/t**2 + c1*r1**7 + c2*r2**7
    if abs(T7-cf) > 1e-6*max(1, abs(T7)) or not (0 < r1 < 1 and abs(r2) < r1) or r1 > 1.5*sqrt(w)+1e-12 or c1 == 0: bad.append(t)
print('(2) closed form, 1 > r1 > |r2|, r1 <= 1.5 sqrt(1-t), c1 != 0 on grid of (0,1): failures', bad)
surv = [j for j in range(1, 500) if ceil(j/3) >= j/2]
gap = max(((n+1)//3 - (n+1-j)//3) - ceil(j/3) for n in range(0, 300) for j in range(1, n+1))
print('(3) j with ceil(j/3) >= j/2:', surv, '; max over n,j of m(n)-m(n-j)-ceil(j/3):', gap)
print('    m(n)-m(n-1) = 1 exactly for n = 2 mod 3:', all((((n+1)//3-n//3) == 1) == (n % 3 == 2) for n in range(1, 300)))
# (4) surviving lags per residue of n: need e_j >= j/2 with e_j <= m(n) - m(n-j)
for r in range(3):
    n = 300 + r
    print('(4) n = %d mod 3: lags j with m(n)-m(n-j) >= j/2:' % r, [j for j in range(1, 200) if (n+1)//3 - (n+1-j)//3 >= j/2])
