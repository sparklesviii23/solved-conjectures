"""symres.py -- polynomials in x1..x4 whose exponents are linear expressions in integer
parameters (sympy).  A polynomial is a dict {exponent tuple: coefficient}; exponents are
kept in sympy-expanded canonical form, so a product/sum that is identically zero as a
formal expression is recognised as zero for every value of the parameters.
Also: complexes given as matrices of such polynomials, d^2 = 0 checks, 2x2 / kxk minors."""
import sympy as sp, itertools

def canon(e): return sp.expand(e)

class Pol:
    def __init__(self, d=None):
        self.d = {}
        for k, v in (d or {}).items():
            if v != 0: self.d[tuple(canon(x) for x in k)] = v
    @staticmethod
    def mono(c, *ex): return Pol({tuple(ex): c})
    def __add__(s, o):
        r = dict(s.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
            if r[k] == 0: del r[k]
        p = Pol(); p.d = r; return p
    def __neg__(s): p = Pol(); p.d = {k: -v for k, v in s.d.items()}; return p
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        r = Pol()
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                r = r + Pol({tuple(a + b for a, b in zip(k1, k2)): v1 * v2})
        return r
    def iszero(s): return not s.d
    def __repr__(s):
        if not s.d: return '0'
        out = []
        for k, v in s.d.items():
            m = '*'.join(f'x{i+1}^({e})' if e != 1 else f'x{i+1}' for i, e in enumerate(k) if e != 0) or '1'
            out.append(('+' if v > 0 else '-') + (str(abs(v)) + '*' if abs(v) != 1 else '') + m)
        return ' '.join(out)
    def exps(s): return list(s.d.keys())

ZERO = Pol()
def M(c, e1=0, e2=0, e3=0, e4=0): return Pol.mono(c, e1, e2, e3, e4)

def matmul(Am, Bm):
    n, k, m = len(Am), len(Bm), len(Bm[0])
    assert all(len(r) == k for r in Am)
    return [[sum((Am[i][t] * Bm[t][j] for t in range(k)), ZERO) for j in range(m)] for i in range(n)]

def det(Mx):
    n = len(Mx)
    if n == 1: return Mx[0][0]
    r = ZERO
    for j in range(n):
        if Mx[0][j].iszero(): continue
        sub = [row[:j] + row[j+1:] for row in Mx[1:]]
        t = Mx[0][j] * det(sub)
        r = r + (t if j % 2 == 0 else -t)
    return r

def minor(Mx, rows, cols): return det([[Mx[i][j] for j in cols] for i in rows])

def allzero(Mx): return all(p.iszero() for row in Mx for p in row)

def homogeneous_check(h, S, T3, n):
    """n = list of 4 sympy expressions (degrees of x1..x4). Checks that every generator, every
    column of S (with twist from h) and every column of T3 (with twists from S) is homogeneous.
    Returns (ok, column degrees of S, column degrees of T3)."""
    def deg(k): return sp.expand(sum(e * w for e, w in zip(k, n)))
    def pdeg(p):
        ds = {deg(k) for k in p.d}
        return ds.pop() if len(ds) == 1 else None
    gd = [pdeg(p) for p in h[0]]
    if None in gd: return (False, 'generator not homogeneous', None)
    def coldeg(Mx, rowdeg):
        out = []
        for j in range(len(Mx[0])):
            ds = set()
            for i in range(len(Mx)):
                p = Mx[i][j]
                if p.iszero(): continue
                d = pdeg(p)
                if d is None: return None
                ds.add(sp.expand(d + rowdeg[i]))
            if len(ds) != 1: return None
            out.append(ds.pop())
        return out
    c2 = coldeg(S, gd)
    if c2 is None: return (False, 'phi2 not homogeneous', None)
    c3 = coldeg(T3, c2)
    if c3 is None: return (False, 'phi3 not homogeneous', None)
    return (True, c2, c3)
