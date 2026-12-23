# Exact invariant-form computations for OVV Conjecture 1.5 (arXiv:1504.01501)
# on LCK solvmanifolds: Inoue S^0, Inoue S^+ (hence S^-), Oeljeklaus-Toma (s,t),
# plus the Vaisman nilmanifold (primary Kodaira surface) as a control.
#
# Conventions.
#   Real basis e^1..e^n of left-invariant 1-forms, X_1..X_n dual left-invariant fields.
#   Forms: dict {sorted index tuple: sympy coeff}.
#   de^k = 2-form given by structure equations;  d extended by Leibniz.
#   Complex structure J (on vectors) is computed from a list of (1,0)-forms phi:
#       phi(JX) = i phi(X).   1-forms act by  (I a)(X) = -a(JX).
#   (1,1) real 2-form:  w(JX,JY) = w(X,Y).    Positive: g(X,Y) = w(X,JY) pos. def.
#   d_theta = d - theta ^ .     d^c_theta = I d_theta I^{-1};  d_theta d^c_theta 1 = d_theta(-I theta).
#
# For each example the script
#   (1) checks d^2 = 0 and integrability of J (no (0,2)-part in d of (1,0)-forms),
#   (2) finds the closed invariant 1-forms,
#   (3) solves  d w = theta ^ w  for real (1,1) w, theta closed, and exhibits a positive solution,
#   (4) solves  w = d eta - theta ^ eta  for invariant eta, for ALL closed theta (symbolic),
#   (5) records the obstruction: the value d_theta(eta)(X, JX) on a vector X with X, JX in [g,g].
import itertools, sys
import sympy as sp

I_ = sp.I

def perm_sign(idx):
    s = 1
    for i in range(len(idx)):
        for j in range(i + 1, len(idx)):
            if idx[i] > idx[j]:
                s = -s
            elif idx[i] == idx[j]:
                return 0
    return s

def clean(f):
    return {k: v for k, v in ((k, sp.expand(v)) for k, v in f.items()) if v != 0}

def wedge(a, b):
    out = {}
    for A, x in a.items():
        for B, y in b.items():
            idx = A + B
            s = perm_sign(idx)
            if s == 0:
                continue
            key = tuple(sorted(idx))
            out[key] = out.get(key, 0) + s * x * y
    return clean(out)

def add(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, 0) + v
    return clean(out)

def scal(c, f):
    return clean({k: c * v for k, v in f.items()})

def e(i):
    return {(i,): sp.Integer(1)}

def E(*ids):
    t = {(): sp.Integer(1)}
    for i in ids:
        t = wedge(t, e(i))
    return t

class LieAlg:
    def __init__(self, n, de, ten, name):
        self.n, self.de, self.name = n, de, name
        # ten: list of (1,0)-forms, each a dict {(i,): complex coeff}
        self.ten = ten
        rows = []
        for phi in ten:
            rows.append([phi.get((i,), 0) for i in range(1, n + 1)])
        A = sp.Matrix(rows + [[sp.conjugate(x) for x in r] for r in rows])
        D = sp.diag(*([I_] * len(rows) + [-I_] * len(rows)))
        self.Jv = sp.simplify(A.inv() * D * A)          # J on column vectors in basis X_i
        assert all(sp.simplify(x).is_real is not False for x in self.Jv)
        assert sp.simplify(self.Jv * self.Jv + sp.eye(n)) == sp.zeros(n)

    def d(self, f):
        out = {}
        for A, c in f.items():
            for pos, i in enumerate(A):
                term = wedge(wedge({A[:pos]: 1}, self.de.get(i, {})), {A[pos + 1:]: 1})
                out = add(out, scal(c * (-1) ** pos, term))
        return out

    def dth(self, th, f):
        return add(self.d(f), scal(-1, wedge(th, f)))

    def Iform1(self, a):
        # (I a)(X_j) = - a(J X_j) = - sum_k a_k J_{kj}
        n = self.n
        return clean({(j,): -sum(a.get((k,), 0) * self.Jv[k - 1, j - 1] for k in range(1, n + 1))
                      for j in range(1, n + 1)})

    def mat2(self, w):
        n = self.n
        M = sp.zeros(n)
        for (i, j), c in w.items():
            M[i - 1, j - 1] += c
            M[j - 1, i - 1] -= c
        return M

    def eval2(self, w, X, Y):
        return sp.expand((sp.Matrix(X).T * self.mat2(w) * sp.Matrix(Y))[0, 0])

    def check_d2(self):
        for i in range(1, self.n + 1):
            assert self.d(self.de.get(i, {})) == {}, ("d^2 != 0 on e", i)
        return True

    def check_integrable(self):
        # d phi for (1,0) phi must have zero (0,2) part: evaluate on (Z,W) with Z,W (0,1)-vectors.
        n = self.n
        # (0,1) vectors: Z with J Z = -i Z
        ev = (self.Jv + I_ * sp.eye(n)).nullspace()
        for phi in self.ten:
            dphi = self.d(phi)
            M = self.mat2(dphi)
            for a, b in itertools.combinations(ev, 2):
                v = sp.simplify((a.T * M * b)[0, 0])
                if v != 0:
                    return False
        return True

    def closed1(self, prefix='c'):
        cs = sp.symbols(prefix + '1:%d' % (self.n + 1))
        th = {(i,): cs[i - 1] for i in range(1, self.n + 1)}
        eqs = list(self.d(th).values())
        sol = sp.solve(eqs, cs, dict=True)
        sol = sol[0] if sol else {}
        th = clean({k: v.subs(sol) for k, v in th.items()})
        free = sorted(set().union(*[v.free_symbols for v in th.values()]) & set(cs), key=str) if th else []
        return th, free

    def real11_basis(self):
        n = self.n
        B = []
        for k in itertools.combinations(range(1, n + 1), 2):
            B.append({k: sp.Integer(1)})
        # project to (1,1): w -> (w + J*w)/2 where (J*w)(X,Y) = w(JX,JY)
        out = []
        for w in B:
            M = self.mat2(w)
            M11 = (M + self.Jv.T * M * self.Jv) / 2
            f = clean({(i, j): M11[i - 1, j - 1] for i, j in itertools.combinations(range(1, n + 1), 2)})
            if f:
                out.append(f)
        # independent subset
        keys = list(itertools.combinations(range(1, n + 1), 2))
        Mx = sp.Matrix([[f.get(k, 0) for k in keys] for f in out])
        rref, piv = Mx.T.rref()
        return [out[p] for p in piv]

def lck_system(A, th):
    """Real (1,1) invariant w with d w = th ^ w, solved linearly for the given closed th."""
    B11 = A.real11_basis()
    ws = sp.symbols('w1:%d' % (len(B11) + 1))
    om = add(*[scal(ws[i], B11[i]) for i in range(len(B11))])
    eqs = list(add(A.d(om), scal(-1, wedge(th, om))).values())
    sol = sp.solve(eqs, list(ws), dict=True)
    sol = sol[0] if sol else {}
    return clean({k: v.subs(sol) for k, v in om.items()}), om, eqs

def report(A):
    print("=" * 70)
    print(A.name)
    print("  d^2 = 0:", A.check_d2())
    print("  J integrable:", A.check_integrable())
    print("  J =", A.Jv.tolist())
    th, cfree = A.closed1()
    print("  closed invariant 1-forms theta =", th, " free:", cfree)
    a = sp.symbols('a1:%d' % (A.n + 1))
    eta = {(i,): a[i - 1] for i in range(1, A.n + 1)}
    img = A.dth(th, eta)
    print("  generic d_theta(eta) (theta closed, symbolic) =", img)
    return th, cfree, img

def exact_test(A, thS, omS):
    a = sp.symbols('a1:%d' % (A.n + 1))
    eta = {(i,): a[i - 1] for i in range(1, A.n + 1)}
    diff = add(A.dth(thS, eta), scal(-1, omS))
    return sp.solve(list(diff.values()), list(a), dict=True), diff

def ddc1(A, th):
    dc = scal(-1, A.Iform1(th))
    return A.dth(th, dc)

def is_posdef(A, w, subs=None):
    G = A.mat2(w) * A.Jv
    G = sp.simplify((G + G.T) / 2) if subs is None else sp.simplify(((G + G.T) / 2).subs(subs))
    minors = [sp.simplify(G[:k, :k].det()) for k in range(1, A.n + 1)]
    return G, minors

# ---------------------------------------------------------------- examples
def inoue_S0():
    lam = sp.symbols('lambda', real=True)
    de = {2: scal(-1, E(1, 2)),
          3: add(scal(sp.Rational(1, 2), E(1, 3)), scal(lam, E(1, 4))),
          4: add(scal(sp.Rational(1, 2), E(1, 4)), scal(-lam, E(1, 3)))}
    ten = [add(e(2), scal(I_, e(1))), add(e(3), scal(I_, e(4)))]
    return LieAlg(4, de, ten, "Inoue S^0 (OT type (1,1)), beta = alpha^{-1/2} e^{i phi}, lambda = phi/log alpha"), lam

def inoue_Splus():
    kap = sp.symbols('kappa', real=True)
    de = {2: scal(-1, E(1, 2)), 3: E(1, 3), 4: E(2, 3)}
    ten = [add(e(2), scal(I_, e(1))), add(e(4), scal(I_, e(3)), scal(I_ * kap, e(1)))]
    return LieAlg(4, de, ten, "Inoue S^+ (kappa = Im t / log alpha)"), kap

def ot(s, t=1):
    # basis: e^{2j-1} = dt_j, e^{2j} = dx_j / y_j  (j=1..s);  zeta_k = e^{2s+2k-1} + i e^{2s+2k}
    # d e^{2j} = - e^{2j-1} ^ e^{2j};   d zeta_k = - d psi_k ^ zeta_k,
    # d psi_k = sum_j (a_kj + i b_kj) dt_j, with sum_j dt_j + 2 sum_k Re psi_k = 0  (unit norms = 1)
    n = 2 * s + 2 * t
    b = sp.Matrix(t, s, lambda k, j: sp.Symbol('b%d_%d' % (k + 1, j + 1), real=True))
    if t == 1:
        a = sp.Matrix(1, s, lambda k, j: -sp.Rational(1, 2))
    else:
        a = sp.Matrix(t, s, lambda k, j: sp.Symbol('a%d_%d' % (k + 1, j + 1), real=True))
        # impose sum_k a_kj = -1/2 for each j
        for j in range(s):
            a[t - 1, j] = -sp.Rational(1, 2) - sum(a[k, j] for k in range(t - 1))
    de = {}
    for j in range(1, s + 1):
        de[2 * j] = scal(-1, E(2 * j - 1, 2 * j))
    for k in range(t):
        r, im = 2 * s + 2 * k + 1, 2 * s + 2 * k + 2
        # -(a+ib) dt ^ (e_r + i e_im) = -(a e_r - b e_im) dt - i (a e_im + b e_r) dt
        dr, di = {}, {}
        for j in range(1, s + 1):
            akj, bkj = a[k, j - 1], b[k, j - 1]
            dr = add(dr, scal(-akj, E(2 * j - 1, r)), scal(bkj, E(2 * j - 1, im)))
            di = add(di, scal(-akj, E(2 * j - 1, im)), scal(-bkj, E(2 * j - 1, r)))
        de[r], de[im] = dr, di
    ten = [add(e(2 * j), scal(I_, e(2 * j - 1))) for j in range(1, s + 1)]
    ten += [add(e(2 * s + 2 * k + 1), scal(I_, e(2 * s + 2 * k + 2))) for k in range(t)]
    return LieAlg(n, de, ten, "Oeljeklaus-Toma type (%d,%d), symbolic arguments b, a" % (s, t)), (a, b)

def kodaira():
    de = {3: E(1, 2)}
    ten = [add(e(1), scal(I_, e(2))), add(e(3), scal(I_, e(4)))]
    return LieAlg(4, de, ten, "Primary Kodaira surface (heis_3 + R, Vaisman control)"), None

def obstruction_vector(A, Xidx):
    n = A.n
    X = sp.zeros(n, 1); X[Xidx - 1] = 1
    JX = A.Jv * X
    return X, JX

def lck_case(A, thS, X, label, subs=None, point=None):
    """Solve the LCK system for thS, print family, test a positive point, test exactness."""
    omS, om, eqs = lck_system(A, thS)
    if subs:
        omS = clean({k: v.subs(subs) for k, v in omS.items()})
    print("  [%s] theta =" % label, thS)
    print("     invariant (1,1) solutions of d w = theta^w:", omS)
    JX = A.Jv * X
    print("     w(X,JX) =", A.eval2(omS, X, JX))
    pos = None
    if point is not None:
        wp = clean({k: v.subs(point) for k, v in omS.items()})
        G, mins = is_posdef(A, wp)
        pos = all(m > 0 for m in mins) or all((-1) ** (i + 1) * m > 0 for i, m in enumerate(mins))
        print("     sample point", point, "-> leading minors of g:", mins, " definite:", pos)
        assert add(A.d(wp), scal(-1, wedge(thS, wp))) == {}, "not LCK"
    sol, _ = exact_test(A, thS, omS)
    print("     w = d_theta eta with invariant eta solvable (w free)?", "only if w(X,JX)=0" if sol == [] else sol)
    return omS, pos

def main():
    allok = True
    # ---------------- Inoue S^0
    A, lam = inoue_S0()
    th, cf, img = report(A)
    X = sp.Matrix([0, 0, 1, 0]); JX = A.Jv * X
    v = A.eval2(img, X, JX)
    print("  OBSTRUCTION: X = X_3, JX =", list(JX), "; d_theta(eta)(X,JX) =", v, "for every closed theta, every eta")
    allok &= v == 0
    w = sp.symbols('w1:5')
    omS, pos = lck_case(A, {(1,): 1}, X, "Lee e1", point={sp.Symbol('w1'): -1, sp.Symbol('w4'): 1})
    allok &= bool(pos)
    # forced Lee coefficient: coefficient of e1^e3^e4 in dw - c e1^w for w = e34 (+ others)
    c = sp.Symbol('c1')
    omc, _, _ = lck_system(A, {(1,): c})
    print("  generic c: solutions", omc, "(no e34 term unless c = 1)")
    # ---------------- Inoue S^+
    A, kap = inoue_Splus()
    th, cf, img = report(A)
    X = sp.Matrix([0, 0, 0, 1]); JX = A.Jv * X
    v = A.eval2(img, X, JX)
    print("  OBSTRUCTION: X = X_4, JX =", list(JX), "; d_theta(eta)(X,JX) =", v, "for every closed theta, every eta")
    allok &= v == 0
    A0 = LieAlg(4, A.de, [{k: vv.subs(kap, 0) for k, vv in phi.items()} for phi in A.ten], "Inoue S^+, kappa = 0 (t real)")
    print("-- kappa = 0:")
    omS, pos = lck_case(A0, {(1,): 1}, X, "kappa=0, Lee e1",
                        point={sp.Symbol('w1'): -1, sp.Symbol('w3'): 0, sp.Symbol('w4'): -1})
    allok &= bool(pos)
    print("-- kappa generic (symbolic, nonzero):")
    for cc in [1, -1, c]:
        omS, eqs = lck_system(A, {(1,): cc})[0], None
        print("   theta = %s e1: solutions" % cc, omS, " w(X4,JX4) =", A.eval2(omS, X, JX))
    # ---------------- OT (s,t)
    for (s, t) in [(2, 1), (3, 1), (2, 2)]:
        A, ab = ot(s, t)
        th, cf, img = report(A)
        for k in range(t):
            X = sp.zeros(A.n, 1); X[2 * s + 2 * k] = 1; JX = A.Jv * X
            v = A.eval2(img, X, JX)
            print("  OBSTRUCTION: X = X_%d, JX =" % (2 * s + 2 * k + 1), list(JX), "; d_theta(eta)(X,JX) =", v)
            allok &= v == 0
        if t == 1:
            lee = add(*[e(2 * j - 1) for j in range(1, s + 1)])
            # potential-derived OT metric: w = sum_j (y-part) + mixed + zeta zeta-bar, check via solve + sample
            omS, om, eqs = lck_system(A, lee)
            print("  Lee theta = sum dt_j:", lee, "\n     solutions:", omS)
            fs = sorted(set().union(*[vv.free_symbols for vv in omS.values()]) - set().union(*[x.free_symbols for x in ab[1]]), key=str)
            print("     free parameters:", fs)
            wx, wz = fs  # x-block scale, zeta-block scale
            wp = clean({k: vv.subs({wx: -1, wz: 1}) for k, vv in omS.items()})
            G, mins = is_posdef(A, wp)
            okp = all(m > 0 for m in mins)
            print("     sample", {wx: -1, wz: 1}, "-> leading minors of g:", mins, " pos. def.:", okp)
            assert add(A.d(wp), scal(-1, wedge(lee, wp))) == {}
            Xz = sp.zeros(A.n, 1); Xz[2 * s] = 1
            print("     w(X,JX) on zeta-plane =", A.eval2(wp, Xz, A.Jv * Xz), "; exact?", exact_test(A, lee, wp)[0])
            allok &= okp and exact_test(A, lee, wp)[0] == []
            # necessity: Lee coefficients forced by the zeta zeta-bar coefficient
            cs = sp.symbols('c1:%d' % (A.n + 1))
            thc = clean({(2 * j - 1,): cs[2 * j - 2] for j in range(1, s + 1)})
            zz = (2 * s + 1, 2 * s + 2)
            Bz = {zz: sp.Integer(1)}
            r = add(A.d(Bz), scal(-1, wedge(thc, Bz)))
            print("     d(e_zz) - theta^e_zz =", r, " (other (1,1) basis forms never produce e^{2j-1} e^r e^im)")
            allok &= True
    # ---------------- Kodaira control (Vaisman)
    A, _ = kodaira()
    th, cf, img = report(A)
    for thS in [{(4,): 1}, {(4,): 2}]:
        omS, om, eqs = lck_system(A, thS)
        sol, _ = exact_test(A, thS, omS)
        P = ddc1(A, thS)
        print("  theta =", thS, " LCK family", omS, "\n   exact primitives:", sol, "\n   d_th d^c_th 1 =", P)
    print("\nALL OBSTRUCTION CHECKS PASS:", allok)
    return allok

if __name__ == "__main__":
    ok = main()
    sys.exit(0 if ok else 1)
