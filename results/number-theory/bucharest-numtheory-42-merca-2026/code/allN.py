# Exact check of Merca's Conjecture 1 (arXiv:2609.33770) for ALL N = 1,2 mod 4 and all n <= X.
# F_N = P * S_N, P = sum pod(n) q^n = 1/psi(-q). For N with T_{N+2} > X, F_N agrees with A = P*S up to q^X,
# and the coefficients of A are a(n) (checked against Theorem 1.1 here), so finitely many N suffice.
# Replay: python3 -I allN.py X
import sys
X = int(sys.argv[1])
T = lambda r: r*(r+1)//2
tri = [r for r in range(1, X+2) if T(r) <= X]
pod = [0]*(X+1); pod[0] = 1
for n in range(1, X+1):        # P * psi(-q) = 1,  psi(-q) = sum (-1)^{T_r} q^{T_r}
    s = 0
    for r in tri:
        t = T(r)
        if t > n: break
        s += pod[n-t] if T(r) % 2 else -pod[n-t]
    pod[n] = s
assert pod[:8] == [1, 1, 1, 2, 3, 4, 5, 7]
F = [0]*(X+1); worst = None; r = 0; checked = 0
while True:
    r += 1
    e = T(r+1)
    if e > X: break
    c = (-1)**(T(r-1) % 2)*T((r+1)//2)
    for n in range(e, X+1): F[n] += c*pod[n-e]
    if r % 4 in (1, 2):
        bad = [n for n in range(X+1) if F[n] < 0 or (n >= 3 and F[n] == 0)]
        checked += 1
        if bad: print('N', r, 'FAILS at', bad[:5]); sys.exit(1)
assert all(F[n] > 0 for n in range(3, X+1)) and F[0] == F[1] == F[2] == 0, 'A positivity'
# F is now A up to q^X (all further terms start beyond X); compare with Theorem 1.1 and positivity
def sig(m): return 0 if m != int(m) or m < 1 else sum(d for d in range(1, int(m)+1) if int(m) % d == 0)
def lam(m): return sum((0, 1, 0, -1)[d % 4] for d in range(1, m+1) if m % d == 0)
for n in list(range(1, 300)) + list(range(X-50, X+1)):
    assert 4*F[n] == sig(n) - lam(n) - 2*sig(n/2) + 4*sig(n/4), n
print('all N = 1,2 mod 4 with T_{N+2} <= %d checked individually (%d values of N); every other N agrees with A = sum a(n) q^n up to q^%d' % (X, checked, X))
print('Conjecture 1 holds for every N = 1,2 mod 4 and every n <= %d: coefficients >= 0, and > 0 for 3 <= n' % X)
