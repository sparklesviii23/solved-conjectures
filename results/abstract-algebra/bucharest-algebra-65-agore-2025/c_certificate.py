"""Exact certificate: the trivial and the op Hopf brace on Sweedler's H4 have no product in HBr.

P = T ⊓ O, the product in 2Halg (= Coalg-product with induced structures), P = A°, A = H4* * H4*.
Three brace sub-objects of P (images of Hopf braces under 2Halg maps):
   i1(T)  = image of (id, eps1)  : T -> P
   i2(O)  = image of (eps1, id)  : O -> P
   Gamma  = image of (id, q)     : T -> P,   q : H4 -> H4, g -> g, x -> 0 (a brace map T -> O)
(i1(T) and i2(O) lie in E_tens = image of T ⊗ O, a brace.)
Elements: for u in H4 write Gamma(u) = (id,q)(u), I1(u) = (id,eps1)(u), I2(u) = (eps1,id)(u).
Claim: D(Gamma(x), I1(x), I2(x)) != 0 in P, where D(a,b,c) = a∘(bc) - (a1∘b) S(a2) (a3∘c).
Evaluation: <D(a,b,c), phi> for phi = (e^x in copy 2)(e^x in copy 1) in A, computed two independent ways:
  (1) comodule construction of c_engine (M, W, J, P);
  (2) direct Sweedler expansion of Lam(phi) and R(phi) in A ⊗ A ⊗ A (this file, no shared code
      beyond the structure tables).
Exact integer arithmetic.
"""
import itertools
import numpy as np
from c_engine import Pair, LComod, tens, defect_setup, exact_defect, defect_search
from c_sanity_h4 import T, O, MD, MO, S, DEL4
from c_join_graph import qpush

n = 4
names = ['1', 'g', 'x', 'gx']
L = Pair(T, O)
triv = T.trivial()
Cx = T.regular(T.subcomodule(2))          # basis (g, x): Delta g = g⊗g, Delta x = x⊗1 + g⊗x
# coefficient matrix of Cx: c[g][g] = g, c[g][x] = x, c[x][g] = 0, c[x][x] = 1
VG = LComod(L, Cx, qpush(T, Cx))          # coefficients in Gamma
V1 = tens(L, Cx, triv)                    # coefficients in I1(T)
V2 = tens(L, triv, Cx)                    # coefficients in I2(O)


def check_q_brace_map():
    q = {0: {0: 1}, 1: {1: 1}, 2: {}, 3: {}}
    def app(u):
        out = {}
        for i, a in u.items():
            for k, c in q[i].items():
                out[k] = out.get(k, 0) + a * c
        return {k: c for k, c in out.items() if c}
    ok = True
    for i, j in itertools.product(range(n), repeat=2):
        # . : q(e_i e_j) = q(e_i) q(e_j) ;  o : q(e_i ∘_T e_j) = q(e_i) ∘_O q(e_j)
        if app(T.mul(MD, {i: 1}, {j: 1})) != T.mul(MD, app({i: 1}), app({j: 1})):
            ok = False
        if app(T.mul(MD, {i: 1}, {j: 1})) != O.mul(MO, app({i: 1}), app({j: 1})):
            ok = False
    # coalgebra map
    for i in range(n):
        lhs = {}
        for (a, b), c in DEL4[i].items():
            for ka, ca in app({a: 1}).items():
                for kb, cb in app({b: 1}).items():
                    lhs[(ka, kb)] = lhs.get((ka, kb), 0) + c * ca * cb
        lhs = {k: v for k, v in lhs.items() if v}
        rhs = {}
        for k, c in app({i: 1}).items():
            for kk, cc in DEL4[k].items():
                rhs[kk] = rhs.get(kk, 0) + c * cc
        if lhs != {k: v for k, v in rhs.items() if v}:
            ok = False
    return ok


# ---------------- independent direct evaluation (route 2) ----------------
# letters of A: (t, k) = e^k in copy t (t=0: B1 = T, t=1: B2 = O).  Structure per copy:
TAB = {0: (MD, MD), 1: (MD, MO)}          # (dot table, circ table) as nested lists of dicts


def dlt(t, k, which):
    """delta_dot or delta_circ of the letter e^k in copy t: list of (coef, k1, k2)"""
    Tb = TAB[t][0 if which == 'dot' else 1]
    return [(Tb[i][j][k], i, j) for i in range(n) for j in range(n) if Tb[i][j].get(k, 0)]


def dlt2(t, k):
    """iterated delta_dot: (coef, k1, k2, k3)"""
    out = []
    for c, a, b in dlt(t, k, 'dot'):
        for c2, b1, b2 in dlt(t, b, 'dot'):
            out.append((c * c2, a, b1, b2))
    return out


def Sstar(t, k):
    """S*(e^k) = sum_j S[j][k] e^j (antipode of . , same for both copies)"""
    return [(S[j][k], j) for j in range(n) if S[j].get(k, 0)]


def rho(V, letters):
    """rho_V of the product l_1 l_2 ... l_r (left to right) ; letters = [(t,k)]"""
    m = np.eye(V.d, dtype=object)
    for t, k in letters:
        m = m.dot(V.R[t][k])
    return m


def direct(Va, Vb, Vc, phi, pq, rs, tu):
    """<D(a,b,c), phi>, a = c^{Va}_{pq}, b = c^{Vb}_{rs}, c = c^{Vc}_{tu}; phi = list of letters, product left-to-right"""
    (p, q), (r, s), (t_, u) = pq, rs, tu
    # Lam(phi) = (id ⊗ delta_dot) delta_circ (phi), multiplicative
    f = 0
    for choice in itertools.product(*[[(c, k1, k2) for c, k1, k2 in dlt(t, k, 'circ')] for (t, k) in phi]):
        c0 = 1
        w1, w2 = [], []
        for (t, k), (c, k1, k2) in zip(phi, choice):
            c0 *= c; w1.append((t, k1)); w2.append((t, k2))
        for ch2 in itertools.product(*[dlt(t, k2, 'dot') for (t, k2) in w2]):
            c1 = c0
            x2, x3 = [], []
            for (t, k2), (c, a, b) in zip(w2, ch2):
                c1 *= c; x2.append((t, a)); x3.append((t, b))
            f += c1 * rho(Va, w1)[p, q] * rho(Vb, x2)[r, s] * rho(Vc, x3)[t_, u]
    # R(phi) = phi_(1)^1 S*(phi_(2)) phi_(3)^1 ⊗ phi_(1)^2 ⊗ phi_(3)^2
    g = 0
    for ch in itertools.product(*[dlt2(t, k) for (t, k) in phi]):
        c0 = 1
        P1, P2, P3 = [], [], []
        for (t, k), (c, a, b, cc) in zip(phi, ch):
            c0 *= c; P1.append((t, a)); P2.append((t, b)); P3.append((t, cc))
        # S* of the product P2 (left-to-right) = product of S* of letters in reverse order
        for ch1 in itertools.product(*[dlt(t, k, 'circ') for (t, k) in P1]):
            for ch3 in itertools.product(*[dlt(t, k, 'circ') for (t, k) in P3]):
                for chs in itertools.product(*[Sstar(t, k) for (t, k) in reversed(P2)]):
                    c1 = c0
                    A1, A2, C1, C2, SS = [], [], [], [], []
                    for (t, k), (c, a, b) in zip(P1, ch1):
                        c1 *= c; A1.append((t, a)); A2.append((t, b))
                    for (t, k), (c, a, b) in zip(P3, ch3):
                        c1 *= c; C1.append((t, a)); C2.append((t, b))
                    for (t, k), (c, j) in zip(reversed(P2), chs):
                        c1 *= c; SS.append((t, j))
                    first = rho(Va, A1 + SS + C1)[p, q]
                    g += c1 * first * rho(Vb, A2)[r, s] * rho(Vc, C2)[t_, u]
    return f - g


if __name__ == '__main__':
    print('T, O Hopf braces (hopf ok, brace failures):', T.check(), O.check())
    print('q is a coalgebra map and a brace map T -> O:', check_q_brace_map())
    # route 1
    M, W, J, P = defect_setup(VG, V1, V2)
    word, _, kd = defect_search(VG, V1, V2)   # first word (BFS) with nonzero defect
    print('first defect word (letters applied first-to-last, i.e. phi = product of letters in reverse):', word)
    Dm = exact_defect(VG, V1, V2, word, M, W, J, P)
    nz = [(i, j, Dm[i, j]) for i in range(Dm.shape[0]) for j in range(Dm.shape[1]) if Dm[i, j] != 0]
    print('route 1: nonzero entries of P rho_W(phi) J - rho_M(phi):', nz)
    basisV = ['g', 'x']
    phi = [tuple(l) for l in reversed(word)]
    # decode (p,r,t),(q,s,u) with dims (2,2,2)
    for i, j, v in nz:
        p, r, t = i // 4, (i // 2) % 2, i % 2
        q, s, u = j // 4, (j // 2) % 2, j % 2
        print(f'   a = Gamma(c[{basisV[p]},{basisV[q]}]), b = I1(c[{basisV[r]},{basisV[s]}]), c = I2(c[{basisV[t]},{basisV[u]}]) : value {v}')
        # route 2 (independent): phi as product left-to-right = (copy2 e^x)(copy1 e^x)
        val = direct(VG, V1, V2, phi, (p, q), (r, s), (t, u))
        print('   route 2 direct Sweedler evaluation:', val)
    # uniform sanity: slots all from one brace sub-object give no defect (Krylov, mod p)
    for nm, trip in [('Gamma,Gamma,Gamma', (VG, VG, VG)), ('E_tens^3', (V1, V2, V1)), ('E_tens^3b', (V2, V1, V2)),
                     ('E_tens^3c', (tens(L, Cx, Cx), V1, V2))]:
        w, Dd, kd = defect_search(*trip)
        print('uniform', nm, 'defect' if w else 'zero', 'krylov dim', kd)
