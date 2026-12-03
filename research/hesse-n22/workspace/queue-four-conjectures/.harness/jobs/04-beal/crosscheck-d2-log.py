import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import disk_chabauty_core as C
from disk_chabauty_core import Q2, NS, COEF, K, MOD
# Z_2[th], th^3 = 2
def mul(x, y):
    a = [0]*5
    for i in range(3):
        for j in range(3):
            a[i+j] += x[i]*y[j]
    return [(a[0] + 2*a[3]) % MOD, (a[1] + 2*a[4]) % MOD, a[2] % MOD]
def pw(x, e):
    r = [1,0,0]
    while e:
        if e & 1: r = mul(r, x)
        x = mul(x, x); e >>= 1
    return r
def inv(x):
    y = [1,0,0]  # x unit with x0 odd
    for _ in range(14):
        xy = mul(x, y)
        y = mul(y, [(2 - xy[0]) % MOD, -xy[1] % MOD, -xy[2] % MOD])
    assert mul(x, y) == [1,0,0]
    return y
def cbrt(x):
    y = [1,0,0]
    for _ in range(40):
        d = pw(y, 3)
        num = [(d[i]-x[i]) % MOD for i in range(3)]
        y = [(y[i]-c) % MOD for i, c in enumerate(mul(num, inv(mul([3,0,0], mul(y, y)))))]
    assert pw(y, 3) == [v % MOD for v in x]
    return y
u = [MOD-1, MOD-1, 0]          # u = -1 - th  (root of u^3+3u^2+3u+3)
chk = [ (a) % MOD for a in [0,0,0]]
s = cbrt(inv(u))
s15 = pw(s, 15)
w = cbrt([(1 + 2*s15[0]) % MOD, 2*s15[1] % MOD, 2*s15[2] % MOD])
vpar = mul(pw(inv(s), 5), w)
vtrue = [(-(1 + u[0] + mul(u,u)[0])) % MOD, (-(u[1] + mul(u,u)[1])) % MOD, (-(u[2] + mul(u,u)[2])) % MOD]
print("u root check:", [ (pw(u,3)[i] + 3*mul(u,u)[i] + 3*u[i] + (3 if i==0 else 0)) % MOD for i in range(3)] == [0,0,0])
print("v-branch check:", vpar == vtrue)
def signed(x):
    x %= MOD
    return x - MOD if x > MOD//2 else x
L3 = []
for n in NS:
    acc = Q2(10**9, 0)
    for k in range(K):
        t = 3 * pw(s, n + 15*k)[0] % MOD   # trace = 3a
        if t:
            acc = acc + COEF[(n, k)] * Q2.frac(signed(t))
    L3.append(acc)
L2 = C.H_trace_z8(C.z8cuberoot(C.z8inv([0,1,0])))
print("v(log D2 + log D1) per coordinate:", [(a + b).v for a, b in zip(L3, L2)], " (large = agree)")
print("v(log D2):", [x.v for x in L3])
