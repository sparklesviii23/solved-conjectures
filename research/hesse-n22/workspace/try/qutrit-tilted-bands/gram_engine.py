"""EXACT Gram-basis engine (python3 -IS, zero dependencies).

For three unit vectors X, Y, Z write a = <X,Y>, b = <Y,Z>, c = <Z,X> (<u,v> = sum conj(u_i) v_i) and V = [X Y Z].
Every operator built from P_X, P_Y, P_Z, I and the scalars of the simulator class is determined, where V is invertible, by
   N(F) = V^dag F V,   N_PQ = <v_P, F v_Q>,
whose entries are polynomials in the six independent variables (a, abar, b, bbar, c, cbar).  Two such operators agree on all
triples iff their N agree as polynomials (V invertible on a dense open set; realisable Gram data form an open subset of C^3).

Positivity certificate ("Gram-SOS"):  F = gamma I + sum_{C in X,Y,Z} Phi_C Q_C Phi_C^dag,  Q_C Hermitian PSD (exact LDL),
gamma = nonnegative combination of manifestly nonnegative scalars, Phi_C = [psi_1 ... psi_L] with
   psi = (invariant monomial) * (path vector v_A0 <A0,A1> ... <A_{k-1},C>),
so every psi transforms with the same phase character as v_C and Phi_C Q_C Phi_C^dag is a phase-invariant PSD operator.
Then F >= 0 on every triple (dense set + continuity).
"""
from fractions import Fraction as Fr
from itertools import product
import sys

NAMES = 'X', 'Y', 'Z'
B = 16                                     # digit i of a key: exponent of variable i in (a, abar, b, bbar, c, cbar)
def mono(i): return B**i
def dig(k): return [(k // B**i) % B for i in range(6)]
def ck(k): d = dig(k); d = [d[1], d[0], d[3], d[2], d[5], d[4]]; return sum(e*B**i for i, e in enumerate(d))
ONE = {0: (Fr(1), Fr(0))}
def padd(p, q, s=(1, 0)):
    out = dict(p); sr, si = s
    for k, (r, i) in q.items():
        x, y = out.get(k, (0, 0)); x += sr*r - si*i; y += sr*i + si*r
        if x or y: out[k] = (x, y)
        else: out.pop(k, None)
    return out
def pmul(p, q):
    out = {}
    for ka, (ar, ai) in p.items():
        for kb, (br, bi) in q.items():
            k = ka + kb; x, y = out.get(k, (0, 0)); out[k] = (x + ar*br - ai*bi, y + ar*bi + ai*br)
    return {k: v for k, v in out.items() if v[0] or v[1]}
def pconj(p): return {ck(k): (r, -i) for k, (r, i) in p.items()}
def psc(p, s): return padd({}, p, s)
G = {}
for P_, Q_, k in (('X', 'Y', 0), ('Y', 'X', 1), ('Y', 'Z', 2), ('Z', 'Y', 3), ('Z', 'X', 4), ('X', 'Z', 5)): G[P_, Q_] = {mono(k): (Fr(1), Fr(0))}
for P_ in NAMES: G[P_, P_] = ONE
def gp(*path):
    """<p0,p1><p1,p2>...  as polynomial"""
    out = ONE
    for u, v in zip(path, path[1:]): out = pmul(out, G[u, v])
    return out
# invariant scalars as polynomials (exact, NOT scaled): x_XY, x_XZ, x_YZ, Re t, Im t ; t = <X,Y><Y,Z><Z,X> for the triple (X,Y,Z)
HALF = (Fr(1, 2), Fr(0)); MIHALF = (Fr(0), Fr(-1, 2))
def scal(A, Bv, C):
    t = gp(A, Bv, C, A); tb = pconj(t)
    return [gp(A, Bv, A), gp(A, C, A), gp(Bv, C, Bv), psc(padd(t, tb), HALF), psc(padd(t, tb, (-1, 0)), MIHALF)]
def monos(D, nv=5): return [e for e in product(range(D + 1), repeat=nv) if sum(e) <= D]
def mpow(S, e):
    p = ONE
    for k in range(len(e)):
        for _ in range(e[k]): p = pmul(p, S[k])
    return p

# operators as "N-form": dict (P,Q) -> poly.   word = tuple of letters (projectors), () = identity
def N_word(word):
    """N_PQ of the operator P_w1 ... P_wk (identity if empty)"""
    return {(P_, Q_): gp(P_, *word, Q_) for P_ in NAMES for Q_ in NAMES}
def tr_word(word): return gp(*word, word[0]) if word else {0: (Fr(3), Fr(0))}
def Nlin(terms):
    """sum of (complex scalar s, scalar poly m, N-form) """
    out = {(P_, Q_): {} for P_ in NAMES for Q_ in NAMES}
    for s, m, Nf in terms:
        for key in out: out[key] = padd(out[key], pmul(m, Nf[key]), s)
    return out
WORDS16 = [((), 'I'), (('A',), 'A'), (('B',), 'B'), (('C',), 'C'), (('A', 'B'), 'H'), (('A', 'B'), 'iA'), (('A', 'C'), 'H'), (('A', 'C'), 'iA'),
           (('B', 'C'), 'H'), (('B', 'C'), 'iA'), (('A', 'B', 'C'), 'H'), (('A', 'B', 'C'), 'iA'), (('B', 'A', 'C'), 'H'), (('B', 'A', 'C'), 'iA'),
           (('A', 'C', 'B'), 'H'), (('A', 'C', 'B'), 'iA')]
def herm_word(w, kind, sub):
    """list of (complex coefficient, letter word) for the Hermitian word (wstar.py order) with letters substituted"""
    word = tuple(sub[l] for l in w)
    if kind == 'I': return [((1, 0), ())]
    if len(word) == 1: return [((1, 0), word)]
    rev = word[::-1]
    return [((1, 0), word), ((1, 0), rev)] if kind == 'H' else [((0, 1), word), ((0, -1), rev)]
def word_N_and_tr(hw):
    Nf = Nlin([(s, ONE, N_word(w)) for s, w in hw]); tr = {}
    for s, w in hw: tr = padd(tr, tr_word(w), s)
    return Nf, tr

def class_generators(D):
    """N-forms of the K = 17*nm variables of the class (wstar.py order) as exact polynomials"""
    MON = monos(D); sh = [('X', 'Y', 'Z'), ('Y', 'Z', 'X'), ('Z', 'X', 'Y')]
    S = [scal(*s) for s in sh]; M = [[mpow(S[c], e) for e in MON] for c in range(3)]
    NI = N_word(())
    W = [[word_N_and_tr(herm_word(w, kind, dict(zip('ABC', s)))) for w, kind in WORDS16] for s in sh]
    out = []
    third = (Fr(1, 3), Fr(0))
    for i, e in enumerate(MON):
        for j in range(16):
            # B = a - (a+b+c)/3, a = m0 W0 etc.;  B0 = B - tr(B)/3 I
            parts = [(Fr(2, 3), 0), (Fr(-1, 3), 1), (Fr(-1, 3), 2)]
            Nf = Nlin([((c_, Fr(0)), M[q][i], W[q][j][0]) for c_, q in parts])
            trB = {}
            for c_, q in parts: trB = padd(trB, pmul(M[q][i], W[q][j][1]), (c_, Fr(0)))
            Nf = Nlin([((Fr(1), Fr(0)), ONE, Nf), ((Fr(-1, 3), Fr(0)), trB, NI)])
            out.append(Nf)
    for i, e in enumerate(MON):
        h = {}
        for q in range(3): h = padd(h, M[q][i], third)
        out.append(Nlin([((Fr(1), Fr(0)), h, NI)]))
    return MON, out

# ---- SOS basis
INV = {'1': ONE}
def inv_monos(maxdeg):
    """invariant scalar monomials of the triple (X,Y,Z): x_XY, x_XZ, x_YZ (Gram degree 2), t, tbar (degree 3); products with degree <= maxdeg"""
    gens = [('xXY', gp('X', 'Y', 'X'), 2), ('xXZ', gp('X', 'Z', 'X'), 2), ('xYZ', gp('Y', 'Z', 'Y'), 2), ('t', gp('X', 'Y', 'Z', 'X'), 3), ('tb', gp('X', 'Z', 'Y', 'X'), 3)]
    out = [('1', ONE, 0)]
    def rec(start, name, poly, deg):
        for k in range(start, len(gens)):
            n, p, d = gens[k]
            if deg + d <= maxdeg:
                nm = name + '*' + n if name else n; pp = pmul(poly, p); out.append((nm, pp, deg + d)); rec(k, nm, pp, deg + d)
    rec(0, '', ONE, 0); return out
def paths_to(C):
    """minimal paths A0 -> ... -> C (no immediate backtrack, no repeated vertex): length 0, 1, 2"""
    out = [(C,)]
    for A in NAMES:
        if A != C: out.append((A, C))
    for A in NAMES:
        for Bv in NAMES:
            if len({A, Bv, C}) == 3: out.append((A, Bv, C))
    return out
def sos_basis(C, maxdeg=4):
    """list of (name, {P: <v_P, psi>}) with psi = m * v_A0 <A0,A1>...<.,C>, Gram degree of path + m <= maxdeg"""
    out = []
    for path in paths_to(C):
        pd = len(path) - 1
        for name, m, d in inv_monos(maxdeg - pd):
            pathpoly = gp(*path)
            out.append(('%s|%s' % (name, ''.join(path)), {P_: pmul(m, pmul(G[P_, path[0]], pathpoly)) for P_ in NAMES}))
    return out
def sos_pair_N(bi, bj):
    """N-form of psi_i psi_j^dag : <v_P, psi_i> conj(<v_Q, psi_j>)"""
    return {(P_, Q_): pmul(bi[P_], pconj(bj[Q_])) for P_ in NAMES for Q_ in NAMES}
def gamma_basis():
    """manifestly nonnegative scalars g (as polys) for g*I : 1, x_i, 1-x_i, products of two, det(Gram)"""
    x = [('xXY', gp('X', 'Y', 'X')), ('xXZ', gp('X', 'Z', 'X')), ('xYZ', gp('Y', 'Z', 'Y'))]
    f = [('1', ONE)] + x + [('1-' + n, padd(ONE, p, (-1, 0))) for n, p in x]
    out = list(f)
    for i in range(1, len(f)):
        for j in range(i, len(f)): out.append((f[i][0] + '*' + f[j][0], pmul(f[i][1], f[j][1])))
    det = padd(padd(padd(padd(ONE, x[0][1], (-1, 0)), x[1][1], (-1, 0)), x[2][1], (-1, 0)), padd(gp('X', 'Y', 'Z', 'X'), gp('X', 'Z', 'Y', 'X')))
    out.append(('detG', det))
    return out
