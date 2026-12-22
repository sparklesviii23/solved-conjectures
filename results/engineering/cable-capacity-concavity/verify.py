"""Checks for PROOF.md. Exact parts need only the standard library; --numeric needs numpy and scipy."""
import math, sys
from fractions import Fraction as Q

def direct(p, a, N, c):
    """Span-by-span recursion. Output power is renormalised to 1 after every amplifier."""
    S, W = list(p), [Q(0)] * len(a)
    for _ in range(N):
        S = [x*y for x, y in zip(S, a)]; W = [(w + c)*y for w, y in zip(W, a)]
        g = 1/(sum(S) + sum(W)); S = [g*x for x in S]; W = [g*x for x in W]
    return [x/y for x, y in zip(S, W)]

def matrix(a, N, c):
    """Matrix M of Lemma 1: SNR_k = p_k/(M p)_k on sum(p) = 1."""
    K = len(a); s = [[Q(1)]*K]; M = [[Q(0)]*K for _ in a]
    for i in range(1, N + 1):
        for k in range(K):
            for j in range(K): M[k][j] += c*s[i-1][j]/a[k]**(i-1)
        s.append([a[j]**i + sum(c*sum(x**(i-l+1) for x in a)*s[l-1][j] for l in range(1, i+1)) for j in range(K)])
    return M

def F(p, a, N, c):
    r = Q(1)
    for s in direct(p, a, N, c): r *= 1 + s
    return r

def exact():
    p, a, c = [Q(1,7), Q(2,7), Q(4,7)], [Q(5,4), Q(1), Q(9,8)], Q(1,50); M = matrix(a, 7, c)
    ok = direct(p, a, 7, c) == [p[k]/sum(m*q for m, q in zip(M[k], p)) for k in range(3)]
    print("Lemma 1 identity (exact):", ok)
    def refute(name, p, q, a, N, c):
        mid = [(x+y)/2 for x, y in zip(p, q)]; r = F(mid, a, N, c)**2/(F(p, a, N, c)*F(q, a, N, c))
        print(f"{name}: F(mid)^2/(F(p)F(q)) = {float(r):.6f}; refutes concavity: {r < 1}"); return r < 1
    ok &= refute("K=2", [Q(1,4), Q(3,4)], [Q(19,20), Q(1,20)], [Q(3,2), Q(1)], 12, Q(1,500))
    K = 40; a = [Q(round(1e4*10**(.15*math.exp(-((2*k/(K-1)-1)**2)/.02))), 10**4) for k in range(K)]
    top = sorted(range(K), key=lambda k: -a[k])[:4]
    mk = lambda v: (lambda t: [Q(x, sum(t)) for x in t])([v if k in top else 100 for k in range(K)])
    ok &= refute("K=40, 1.5 dB peak per amplifier", mk(40), mk(300), a, 12, Q(42846, 10**9))
    # Paper-like comb: 40 signals interleaved with 39 empty slots that carry ASE only (p = 0 there).
    n = 79; a = [Q(round(1e4*10**(.15*math.exp(-((2*k/(n-1)-1)**2)/.02))), 10**4) for k in range(n)]
    top = sorted(range(0, n, 2), key=lambda k: -a[k])[:4]
    mk = lambda v: (lambda t: [Q(x, sum(t)) for x in t])([0 if k % 2 else v if k in top else 100 for k in range(n)])
    ok &= refute("K=40 with ASE in 39 empty slots, 1.5 dB peak", mk(40), mk(300), a, 12, Q(42846, 10**9))
    print("Control, flat gain, same pair (must be False):", end=" ")
    ok &= not refute("flat", mk(40), mk(300), [Q(1)]*n, 12, Q(42846, 10**9))
    return ok

def numeric():
    import numpy as np
    from scipy.optimize import linprog
    rng = np.random.default_rng(11)
    def H(u, M):
        p = np.exp(u); l = M@p; W = M*p/l[:, None]; s = p/l; g = s/(1+s); D = np.eye(len(u)) - W
        return D.T@((g/(1+s))[:, None]*D) - (np.diag(g@W) - W.T@(g[:, None]*W)), s
    f = lambda u, M: np.log1p(np.exp(u)/(M@np.exp(u))).sum()
    M = rng.random((5, 5)); u, d = rng.normal(size=(2, 5)); e = 1e-4
    fd = abs((f(u+e*d, M) - 2*f(u, M) + f(u-e*d, M))/e**2 - d@H(u, M)[0]@d); print("Hessian vs finite difference:", fd)
    def rho(M):
        K = len(M); A, b, L = [], [], np.log(M)
        for k in range(K):
            for j in range(K):
                r = np.zeros(2*K+1); r[[k, K+j]] = -1; A.append(r); b.append(-L[k, j])
                r = np.zeros(2*K+1); r[[k, K+j]] = 1; r[-1] = -1; A.append(r); b.append(L[k, j])
        z = np.zeros(2*K+1); z[-1] = 1
        return np.exp(-linprog(z, A_ub=np.array(A), b_ub=b, bounds=[(None, None)]*(2*K)+[(0, None)]).fun)
    nA = nB = bad = out = 0
    for _ in range(2500):
        K = int(rng.integers(2, 8)); M = np.exp(rng.normal(0, 1, (K, 1)) + rng.normal(0, 1, (1, K)) + rng.uniform(0, rng.choice([.05, .3, .8]), (K, K)))*10**rng.uniform(-4, 0)
        r = rho(M); S = max(2*(1-r)/r - 1, (-1 + math.sqrt(1 + 8/(K*r*r*np.diag(M).min())))/2)
        for _ in range(10):
            h, s = H(rng.normal(0, rng.choice([.1, .5, 1]), K) - np.log(M.sum(0))*rng.random(), M); t = np.linalg.eigvalsh(h)[-1] > 1e-10
            A = ((1+s)**2 >= 1 + 1/np.diag(M)).all(); B = s.min() >= S
            nA += A; nB += B; bad += t and (A or B); out += t and not (A or B)
    print(f"Theorem A points {nA}, Theorem B points {nB}, violations {bad}; control: non-concave points outside both regions {out}")
    return bad == 0 and fd < 1e-5 and out > 0

if __name__ == "__main__":
    ok = exact()
    if "--numeric" in sys.argv: ok &= numeric()
    print("PASS" if ok else "FAIL"); sys.exit(not ok)
