"""EXACT (zero dependencies) Putinar-type Gram-SOS blocks for F(X,Y,Z) >= 0; shared by sos_cert.py (float search) and
verify_sos.py (exact check).  See gram_engine.py for the N-form convention.

   F - t I = sum_g g * [ sum_kappa Psi Q Psi^dag  (kind 'vec': psi = mu v_A)
                        + sum_kappa (m^dag S m) I                 (kind 'sca')
                        + sum_A sum_kappa (m^dag S m) (I - P_A)   (kind 'perpA')
                        + sum_kappa Nu R Nu^dag                   (kind 'nrm': nu = mu conj(A x B)) ]
Every term is PSD on every triple: g in {1, 1-x_XY, 1-x_XZ, 1-x_YZ, det Gram} is >= 0, I - P_A >= 0, Q, S, R Hermitian PSD.
Within a block all generators carry the same phase charge kappa, so the sums are functions of the rays (phase invariant).
For nu = mu conj(A x B): <v_P, nu> = mu conj(det[X,Y,Z]) if P is the third ray, else 0 (cyclic pairs), so
<v_P, nu_i> conj(<v_Q, nu_j>) = mu_i conj(mu_j) det Gram  [P = P_i, Q = P_j] -- a Gram polynomial.
"""
from fractions import Fraction as Fr
from itertools import product
import gram_engine as GE

CH = [(-1, 1, 0), (1, -1, 0), (0, -1, 1), (0, 1, -1), (1, 0, -1), (-1, 0, 1)]   # charges of a, abar, b, bbar, c, cbar on (X,Y,Z)
EA = {'X': (1, 0, 0), 'Y': (0, 1, 0), 'Z': (0, 0, 1)}
def charge(e): return tuple(sum(e[i]*CH[i][j] for i in range(6)) for j in range(3))
def monos_upto(d): return [e for e in product(range(d + 1), repeat=6) if sum(e) <= d]
def mpoly(e): return {sum(x*GE.B**i for i, x in enumerate(e)): (Fr(1), Fr(0))}
XS = [GE.gp('X', 'Y', 'X'), GE.gp('X', 'Z', 'X'), GE.gp('Y', 'Z', 'Y')]
DETG = GE.padd(GE.padd(GE.padd(GE.padd(GE.ONE, XS[0], (-1, 0)), XS[1], (-1, 0)), XS[2], (-1, 0)),
               GE.padd(GE.gp('X', 'Y', 'Z', 'X'), GE.gp('X', 'Z', 'Y', 'X')))
MULT = [('1', GE.ONE, 0)] + [('1-' + n, GE.padd(GE.ONE, p, (-1, 0)), 2) for n, p in zip(('xXY', 'xXZ', 'xYZ'), XS)] + [('detG', DETG, 3)]
NI = GE.N_word(())

def blocks(DMAX):
    """list of (kind, multiplier name, multiplier poly, items); deterministic order"""
    out = []
    for gname, g, dg in MULT:
        dmu = (DMAX - dg)//2 - 1
        if dmu >= 0:
            byk = {}
            for e in monos_upto(dmu):
                for A in 'XYZ':
                    kap = tuple(x + y for x, y in zip(charge(e), EA[A]))
                    byk.setdefault(kap, []).append(('vec', A, e))
            for kap in sorted(byk): out.append(('vec', gname, g, byk[kap]))
        dm = (DMAX - dg - 1)//2
        if dm >= 0:
            byk = {}
            for e in monos_upto(dm): byk.setdefault(charge(e), []).append(('sca', None, e))
            for kap in sorted(byk): out.append(('sca', gname, g, byk[kap]))
            for A in 'XYZ':
                for kap in sorted(byk): out.append(('perp' + A, gname, g, byk[kap]))
        dn = (DMAX - dg - 3)//2
        if dn >= 0:
            byk = {}
            for e in monos_upto(dn):
                for A, Bv, P in (('X', 'Y', 'Z'), ('Y', 'Z', 'X'), ('Z', 'X', 'Y')):
                    kap = tuple(x - y - z for x, y, z in zip(charge(e), EA[A], EA[Bv]))
                    byk.setdefault(kap, []).append(('nrm', P, e))
            for kap in sorted(byk): out.append(('nrm', gname, g, byk[kap]))
    return out

def pair_N(kind, g, it_i, it_j):
    """N-form of the (i,j) entry contribution: generator_i generator_j^dag times g"""
    _, Ai, ei = it_i; _, Aj, ej = it_j; mi, mj = mpoly(ei), mpoly(ej)
    if kind == 'vec':
        return {(P, Q): GE.pmul(g, GE.pmul(GE.pmul(mi, GE.G[P, Ai]), GE.pconj(GE.pmul(mj, GE.G[Q, Aj])))) for P in 'XYZ' for Q in 'XYZ'}
    s = GE.pmul(g, GE.pmul(mi, GE.pconj(mj)))
    if kind == 'sca': return {PQ: GE.pmul(s, NI[PQ]) for PQ in NI}
    if kind.startswith('perp'):
        A = kind[4]; return {(P, Q): GE.pmul(s, GE.padd(NI[P, Q], GE.pmul(GE.G[P, A], GE.G[A, Q]), (-1, 0))) for P in 'XYZ' for Q in 'XYZ'}
    s = GE.pmul(s, DETG); return {(P, Q): (s if (P, Q) == (Ai, Aj) else {}) for P in 'XYZ' for Q in 'XYZ'}
