import sys
sys.path.insert(0, '.')
from hilb_a2 import *
TS = {(-1, 0): 1, (0, -1): 1}
qinv = {(-1, -1): 1}
def TZ1_minus(lam, a):  # over (F,x), F = I_lam
    return cadd(Tan(lam), TS, Vvir(lam, a))
def TZ1_plus(lam, a):   # over (F',x), F' = I_{lam+a}
    mu = [m for m, c in addable(lam) if c == a][0]
    return cadd(Tan(mu), TS, cscale(cmul(cmul(U(mu), qinv), {(-a[0], -a[1]): 1}), -1), cscale(ONE, -1))
bad = 0
for n in range(6):
    for lam in partitions(n):
        for mu, a in addable(lam):
            if TZ1_minus(lam, a) != TZ1_plus(lam, a): bad += 1
print("two descriptions of T Z_1 disagree at", bad, "points")
def honest(T, dim):
    return all(v > 0 for v in T.values()) and (0, 0) not in T and sum(T.values()) == dim
for corr_name, corr in [('beta/alpha/q', lambda a, b: {(b[0]-a[0]-1, b[1]-a[1]-1): 1}),
                        ('none', lambda a, b: {}),
                        ('alpha/beta/q', lambda a, b: {(a[0]-b[0]-1, a[1]-b[1]-1): 1}),
                        ('beta/alpha', lambda a, b: {(b[0]-a[0], b[1]-a[1]): 1}),
                        ('alpha/beta', lambda a, b: {(a[0]-b[0], a[1]-b[1]): 1}),
                        ('q alpha/beta', lambda a, b: {(a[0]-b[0]+1, a[1]-b[1]+1): 1})]:
    good = tot = 0
    for n in range(5):
        for lam in partitions(n):
            for mu, a in addable(lam):
                for nu, b in addable(mu):
                    rel = cadd(cscale(cmul(cmul(U(mu), qinv), {(-a[0], -a[1]): 1}), -1), cscale(ONE, -1), corr(a, b))
                    T = cadd(TZ1_minus(mu, b), rel)
                    tot += 1; good += honest(T, 2 * n + 3)
    print(corr_name, good, "/", tot)
