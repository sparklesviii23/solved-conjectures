# Invariant-form computation for Conjecture 1.5 (OVV, arXiv:1504.01501) on Inoue surfaces.
# Forms are dicts {sorted index tuple: coeff} over a real basis e1..e4 of left-invariant 1-forms.
import itertools, sympy as sp

def wedge(a, b):
    out = {}
    for I, x in a.items():
        for K, y in b.items():
            if set(I) & set(K): continue
            idx = list(I + K)
            # sign of sorting permutation
            sgn = 1
            for i in range(len(idx)):
                for j in range(i+1, len(idx)):
                    if idx[i] > idx[j]: sgn = -sgn
            key = tuple(sorted(idx))
            out[key] = sp.expand(out.get(key, 0) + sgn*x*y)
    return {k: v for k, v in out.items() if v != 0}

def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = sp.expand(out.get(k, 0) + v)
    return {k: v for k, v in out.items() if v != 0}

def scal(c, f): return {k: sp.expand(c*v) for k, v in f.items() if sp.expand(c*v) != 0}
def e(i): return {(i,): 1}

class Alg:
    def __init__(self, de, J):
        self.de, self.J = de, J   # de[i] = 2-form, J[i] = 1-form
    def d(self, f):
        out = {}
        for I, c in f.items():
            for pos, i in enumerate(I):
                rest_before = {I[:pos]: 1} if pos else {(): 1}
                term = wedge(wedge(rest_before, self.de[i]), {I[pos+1:]: 1})
                out = add(out, scal(c*(-1)**pos, term))
        return out
    def Jf(self, f):
        out = {}
        for I, c in f.items():
            t = {(): 1}
            for i in I: t = wedge(t, self.J[i])
            out = add(out, scal(c, t))
        return out

def basis(k): return [tuple(c) for c in itertools.combinations(range(1,5), k)]

def analyse(name, A, theta_dir):
    print("=====", name)
    # integrability: d(1,0) has no (0,2)-part  <=> N_J = 0; test d(Jα) vs J-type
    t = sp.symbols('t', real=True)
    w = sp.symbols('w0:6', real=True)
    om = {I: w[n] for n, I in enumerate(basis(2))}
    theta = scal(t, theta_dir)
    # (1,1): J om = om
    eqs = list(add(A.Jf(om), scal(-1, om)).values())
    # LCK: d om = theta ^ om
    eqs += list(add(A.d(om), scal(-1, wedge(theta, om))).values())
    sols = sp.solve(eqs, list(w), dict=True)
    print("solutions (1,1) with d om = t theta0 ^ om, generic t:", sols)
    # check t-specific: solve with t unknown
    sols2 = sp.solve(eqs, list(w)+[t], dict=True)
    for s in sols2:
        omS = {k: sp.simplify(v.subs(s)) for k, v in om.items()}
        omS = {k: v for k, v in omS.items() if v != 0}
        print(" family:", s, "\n   om =", omS)
        tt = s.get(t, t)
        th = scal(tt, theta_dir)
        # d_theta-exactness among invariant 1-forms
        a = sp.symbols('a1:5', real=True)
        eta = {(i,): a[i-1] for i in range(1,5)}
        dth = add(A.d(eta), scal(-1, wedge(th, eta)))
        free = sorted(set().union(*[v.free_symbols for v in omS.values()]) - {t}, key=str)
        ex = sp.solve(list(add(dth, scal(-1, omS)).values()), list(a) + free, dict=True)
        print("   d_theta-exact (invariant primitive)?", ex)
        # potential test: om = c d_theta d^c_theta 1,  d^c_theta 1 = J(d_theta 1) = -J theta
        c = sp.symbols('c', real=True)
        dc1 = scal(-1, A.Jf(th))
        ddc1 = add(A.d(dc1), scal(-1, wedge(th, dc1)))
        print("   d_theta d^c_theta 1 =", ddc1)
        pot = sp.solve(list(add(scal(c, ddc1), scal(-1, omS)).values()), [c] + free, dict=True)
        print("   om = c*d_theta d^c_theta(1) solvable with om != 0?", pot)

def checkint(name, A):
    # Nijenhuis via forms: for each (1,0)-form phi = x - i Jx, d phi must have zero (0,2) component
    ok = True
    for i in range(1,5):
        x = e(i)
        # (0,2)-part of real 2-form b (applied to complex) : b^(0,2) = 0 iff ... use projector:
        # for 2-form b, (2,0)+(0,2) part = (b - J b)/2. d(phi) for phi=(1,0) has (2,0)+(1,1); integrable iff
        # d x - J-type check: (dx)^{0,2} + conj... use criterion: d(J x) and J d x relation is messy; brute force complexify
    return ok

if __name__ == "__main__":
    psi = sp.symbols('psi', real=True)
    # S^0: e1 = dw2/w2, e2 = dw1/w2, e3+i e4 = w2^{1/2-i psi} dz ; (1,0): e2+i e1, e3+i e4
    S0 = Alg({1: {}, 2: scal(-1, wedge(e(1), e(2))),
              3: add(scal(sp.Rational(1,2), wedge(e(1), e(3))), scal(psi, wedge(e(1), e(4)))),
              4: add(scal(sp.Rational(1,2), wedge(e(1), e(4))), scal(-psi, wedge(e(1), e(3))))},
             {1: e(2), 2: scal(-1, e(1)), 3: scal(-1, e(4)), 4: e(3)})
    analyse("Inoue S^0", S0, e(1))
    # S^+: e1 = dw2/w2, e2 = dw1/w2, e3 = w2 d(z2/w2), e4 = dz1 - (z2/w2) dw1; (1,0): e2+i e1, e4+i e3
    Sp = Alg({1: {}, 2: scal(-1, wedge(e(1), e(2))), 3: wedge(e(1), e(3)), 4: wedge(e(2), e(3))},
             {1: e(2), 2: scal(-1, e(1)), 3: e(4), 4: scal(-1, e(3))})
    analyse("Inoue S^+", Sp, e(1))
