# Replay: OMP_NUM_THREADS=1 python3 -I r5_S1_check.py > r5_S1_check.log
# Round 5 checks (part3_round5_S1.md): the S^1-criterion (Theorem R5.3) and its test cases.
# Conventions: real coordinates (x1, y1, x2, y2) on C^2, J d/dx = d/dy, (J alpha)(Y) = alpha(JY),
# d^c f = -J df, 2-forms as antisymmetric matrices S_ij = sigma(e_i, e_j), omega(Y, Z) = g(JY, Z).
#  Part A (exact): Lemma R5.1 for sigma = dd^c f, f a generic smooth function, and A the real
#          holomorphic linear field z -> Dz for D = H_A logarithm (l I + N), D diagonal, D generic:
#            (A1) [A, JA] = 0 and A, JA holomorphic;
#            (A2) d^c(sigma(A, JA)) = i_A L_A sigma + i_JA L_JA sigma;
#            (A3) dd^c(sigma(A, JA)) = L_A^2 sigma + L_JA^2 sigma;
#            (A4) sigma(A, JA) = (A^2 + (JA)^2) f.
#  Part B (exact): Lemma R5.2, d/ds[cos(cs) F' + c sin(cs) F] = cos(cs)(F'' + c^2 F), F generic,
#          hence int_{-a}^{a} cos(cs)(F'' + c^2 F) ds = c (F(a) + F(-a)) for a = pi/(2c).
#  Part C (exact): H_A group facts for A = lam (I + N), n = 2: exp(D) = A, exp(isD) commutes with A,
#          exp(isD) exp(tD) = exp(tD) exp(isD); the implicit D-homogeneous function psi0 of
#          Example R5.7 satisfies G(e^{sD} z, lam^{2s} p) = lam^{2s} G(z, p); its Levi form is positive
#          definite at exact points of the unit sphere (c = 1/10).
#  Part D (exact): diagonal (standard) Hopf manifold, the invariant LCK form
#          omega_eps = dd^c(|z|^2 + eps Im(z1^2) log|z|^2) of Example R5.5: real-homogeneous of degree 2,
#          not rotation invariant; sigma(E, R) = 4|z|^2 + 8 eps Im z1^2; the potential of Theorem R5.3 is
#          psi = 4|z|^2 + 2 pi eps Im z1^2, with dd^c psi = 2(Psi_{pi/4}^* + Psi_{-pi/4}^*) omega_eps;
#          the obstruction identity Im G(lam z) - lam^2 Im G(z) = 2 lam^2 log(lam) Im z1^2.
#  Part E (exact + numerical): Example R5.6, |A|^2 alone is not psh: psi0 = |z|^2 + eps Re(z1^4)/|z|^2,
#          eps = 3/20; sigma(E, R) = 4|z|^2 - 12 eps Re(z1^4)/|z|^2 has a negative Levi direction at an
#          exact point, while the averaged psi = 4(|z|^2 - eps Re(z1^4)/|z|^2) is psh.
#  Part F (numerical, mpmath 30 digits): H_A end to end. psi0 implicit (Example R5.7), omega~ = dd^c psi0,
#          psi(z) = int cos(|k|s) omega~(A, JA)(Psi_s z) ds by quadrature, with omega~(A, JA) computed
#          from the Hessian (not from (A4)), compared with |k|(psi0(Psi_a z) + psi0(Psi_{-a} z));
#          dd^c psi = |k|(Psi_a^* + Psi_{-a}^*) omega~ positive definite at the test point; JA psi0 != 0
#          (so omega~ is not JA-invariant and Lemma R3.9a does not apply).
import sympy as sp
import mpmath as mp

ok_all = True
def report(name, ok, extra=''):
    global ok_all
    ok_all &= bool(ok)
    print('%-78s %s %s' % (name, 'PASS' if ok else 'FAIL', extra))

x1, y1, x2, y2 = X = sp.symbols('x1 y1 x2 y2', real=True)
Jm = sp.Matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])  # columns J e_i

def grad(f): return sp.Matrix([[sp.diff(f, v) for v in X]])          # row
def Jform(a): return a * Jm                                           # (J a)_i = a(J e_i)
def dc(f): return -Jform(grad(f))
def d1(a): return sp.Matrix(4, 4, lambda i, j: sp.diff(a[j], X[i]) - sp.diff(a[i], X[j]))
def ddc(f): return d1(dc(f))
def ev2(S, V, W): return (V.T * S * W)[0, 0]
def iota(V, S): return V.T * S                                        # row
def lie_f(V, f): return sum(V[k] * sp.diff(f, X[k]) for k in range(4))
def lie2(V, S):
    return sp.Matrix(4, 4, lambda i, j: sum(V[k] * sp.diff(S[i, j], X[k]) for k in range(4))
                     + sum(S[k, j] * sp.diff(V[k], X[i]) + S[i, k] * sp.diff(V[k], X[j]) for k in range(4)))
def lie1(V, a):
    return sp.Matrix([[sum(V[k] * sp.diff(a[j], X[k]) + a[k] * sp.diff(V[k], X[j]) for k in range(4))
                       for j in range(4)]])
def bracket(V, W):
    return sp.Matrix([sum(V[k] * sp.diff(W[i], X[k]) - W[k] * sp.diff(V[i], X[k]) for k in range(4))
                      for i in range(4)])
def zero(M): return all(sp.simplify(sp.expand(e)) == 0 for e in M)

z1 = x1 + sp.I * y1; z2 = x2 + sp.I * y2
def linfield(D):
    w = D * sp.Matrix([z1, z2])
    return sp.Matrix([sp.re(sp.expand(w[0])), sp.im(sp.expand(w[0])),
                      sp.re(sp.expand(w[1])), sp.im(sp.expand(w[1]))])

# ---------------- Part A ----------------
l, l1, l2 = sp.symbols('l l1 l2', real=True)
pr = sp.symbols('p0:8', real=True)
Ds = {'H_A: D = l I + N': sp.Matrix([[l, 1], [0, l]]),
      'diagonal: D = diag(l1, l2)': sp.Matrix([[l1, 0], [0, l2]]),
      'generic complex D': sp.Matrix([[pr[0] + sp.I * pr[1], pr[2] + sp.I * pr[3]],
                                      [pr[4] + sp.I * pr[5], pr[6] + sp.I * pr[7]]])}
f = sp.Function('f')(*X)
sigma = ddc(f)
for name, D in Ds.items():
    A = linfield(D); JA = Jm * A
    holo = zero(A.jacobian(X) * Jm - Jm * A.jacobian(X)) and zero(JA.jacobian(X) * Jm - Jm * JA.jacobian(X))
    report('A1 %s: A, JA holomorphic, [A, JA] = 0' % name, holo and zero(bracket(A, JA)))
    h = ev2(sigma, A, JA)
    LA, LJA = lie2(A, sigma), lie2(JA, sigma)
    report('A2 %s: d^c(s(A,JA)) = i_A L_A s + i_JA L_JA s' % name,
           zero(dc(h) - iota(A, LA) - iota(JA, LJA)))
    report('A3 %s: dd^c(s(A,JA)) = L_A^2 s + L_JA^2 s' % name,
           zero(ddc(h) - lie2(A, LA) - lie2(JA, LJA)))
    report('A4 %s: s(A,JA) = (A^2 + (JA)^2) f' % name,
           zero([h - lie_f(A, lie_f(A, f)) - lie_f(JA, lie_f(JA, f))]))

# ---------------- Part B ----------------
s, c = sp.symbols('s c', positive=True)
F = sp.Function('F')
anti = sp.cos(c * s) * F(s).diff(s) + c * sp.sin(c * s) * F(s)
report('B: d/ds[cos(cs)F\' + c sin(cs)F] = cos(cs)(F\'\' + c^2 F)',
       sp.simplify(anti.diff(s) - sp.cos(c * s) * (F(s).diff(s, 2) + c**2 * F(s))) == 0)
a = sp.pi / (2 * c)
val = sp.simplify(anti.subs(s, a) - anti.subs(s, -a))
report('B: boundary value = c (F(a) + F(-a))', sp.simplify(val - c * (F(a) + F(-a))) == 0)

# ---------------- Part C ----------------
lam = sp.Rational(1, 2)
N = sp.Matrix([[0, 1], [0, 0]]); I2 = sp.eye(2)
Amat = lam * (I2 + N); Dm = sp.log(lam) * I2 + N   # log(I + N) = N since N^2 = 0
t = sp.symbols('t', real=True)
E = lambda tt: sp.exp(tt * sp.log(lam)) * (I2 + tt * N)               # exp(tt D), tt real or complex
report('C: exp(D) = A', sp.simplify(E(1) - Amat) == sp.zeros(2))
report('C: exp(tD) solves d/dt = D exp(tD)', sp.simplify(sp.diff(E(t), t) - Dm * E(t)) == sp.zeros(2))
report('C: exp(isD) A = A exp(isD)', sp.simplify(E(sp.I * s) * Amat - Amat * E(sp.I * s)) == sp.zeros(2))
report('C: exp(isD) exp(tD) = exp(tD) exp(isD)',
       sp.simplify(E(sp.I * s) * E(t) - E(t) * E(sp.I * s)) == sp.zeros(2))
# implicit potential: G(z, p) = p - |z1 - cc z2 log p|^2 - |z2|^2, flow exp(sD') with D' = l I + eps N,
# eps = 2 cc l (conjugate of D, same Hopf manifold)
cc = sp.Rational(1, 10)
p = sp.symbols('p', positive=True)
u1, v1, u2, v2 = sp.symbols('u1 v1 u2 v2', real=True)
w1, w2 = u1 + sp.I * v1, u2 + sp.I * v2
Gz = lambda W1, W2, P: P - sp.Abs(W1 - cc * W2 * sp.log(P))**2 - sp.Abs(W2)**2
lq = sp.symbols('lq', negative=True)
epsq = 2 * cc * lq
W1s = sp.exp(s * lq) * (w1 + epsq * s * w2); W2s = sp.exp(s * lq) * w2
Gs = Gz(W1s, W2s, sp.exp(2 * s * lq) * p) - sp.exp(2 * s * lq) * Gz(w1, w2, p)
report('C: G(e^{sD\'}z, lam^{2s} p) = lam^{2s} G(z, p)',
       sp.simplify(sp.expand(sp.expand_complex(Gs))) == 0)
Greal = p - ((x1 - cc * x2 * sp.log(p))**2 + (y1 - cc * y2 * sp.log(p))**2) - x2**2 - y2**2
Gi = [sp.diff(Greal, v) for v in X]; Gp = sp.diff(Greal, p)
def levi_at(pt):
    sub = dict(zip(X, pt)); sub[p] = 1
    gp = Gp.subs(sub)
    g1 = [gi.subs(sub) for gi in Gi]
    psi1 = [-g / gp for g in g1]
    Hm = sp.zeros(4)
    for i in range(4):
        for j in range(4):
            Gij = sp.diff(Greal, X[i], X[j]).subs(sub)
            Gip = sp.diff(Greal, X[i], p).subs(sub); Gjp = sp.diff(Greal, X[j], p).subs(sub)
            Gpp = sp.diff(Greal, p, 2).subs(sub)
            Hm[i, j] = -(Gij + Gip * psi1[j] + Gjp * psi1[i] + Gpp * psi1[i] * psi1[j]) / gp
    S = -Hm * Jm + (Hm * Jm).T
    return sp.simplify(S * Jm)       # metric matrix g = S J
sphere_pts = [(1, 0, 0, 0), (0, 0, 1, 0), (sp.Rational(3, 5), 0, 0, sp.Rational(4, 5)),
              (sp.Rational(1, 2),) * 4, (0, sp.Rational(3, 5), sp.Rational(4, 5), 0),
              (sp.Rational(1, 2), -sp.Rational(1, 2), sp.Rational(1, 2), -sp.Rational(1, 2))]
allpos = True
for pt in sphere_pts:
    g = levi_at(pt)
    minors = [g[:m, :m].det() for m in range(1, 5)]
    allpos &= sp.simplify(g - g.T) == sp.zeros(4) and all(sp.nsimplify(mm) > 0 for mm in minors)
report('C: Levi form of implicit psi0 positive definite at 6 exact sphere points', allpos)

# ---------------- Part D ----------------
eps = sp.symbols('eps', real=True)
r2 = x1**2 + y1**2 + x2**2 + y2**2
Im_z1sq = sp.im(sp.expand(z1**2)); Re_z1sq = sp.re(sp.expand(z1**2))
feps = r2 + eps * Im_z1sq * sp.log(r2)
om = ddc(feps)
Ev = sp.Matrix(X); Rv = Jm * Ev          # Euler field E, rotation R = JE
report('D: omega_eps is J-invariant (type (1,1))', zero(Jm.T * om * Jm - om))
report('D: L_E omega_eps = 2 omega_eps (invariant under the radial S^1)', zero(lie2(Ev, om) - 2 * om))
report('D: L_R omega_eps != 0 (not invariant under the J-rotated flow)', not zero(lie2(Rv, om)))
hD = sp.simplify(ev2(om, Ev, Rv))
report('D: sigma(E, R) = 4|z|^2 + 8 eps Im z1^2', sp.simplify(hD - 4 * r2 - 8 * eps * Im_z1sq) == 0)
# rotation Psi_s z = e^{is} z: x -> x cos s - y sin s, y -> x sin s + y cos s
def rot(expr, ang):
    return expr.subs({x1: x1 * sp.cos(ang) - y1 * sp.sin(ang), y1: x1 * sp.sin(ang) + y1 * sp.cos(ang),
                      x2: x2 * sp.cos(ang) - y2 * sp.sin(ang), y2: x2 * sp.sin(ang) + y2 * sp.cos(ang)},
                     simultaneous=True)
psiD = sp.integrate(sp.expand(sp.cos(2 * s) * sp.expand_trig(rot(hD, s))), (s, -sp.pi / 4, sp.pi / 4))
psiD = sp.simplify(psiD)
report('D: psi = int cos(2s) sigma(E,R)(e^{is}z) ds = 4|z|^2 + 2 pi eps Im z1^2',
       sp.simplify(psiD - 4 * r2 - 2 * sp.pi * eps * Im_z1sq) == 0)
pull = ddc(rot(feps, sp.pi / 4)) + ddc(rot(feps, -sp.pi / 4))
report('D: dd^c psi = 2 (Psi_{pi/4}^* + Psi_{-pi/4}^*) omega_eps', zero(ddc(psiD) - 2 * pull))
report('D: E psi = 2 psi (psi(lam z) = lam^2 psi(z))', zero([lie_f(Ev, psiD) - 2 * psiD]))
report('D: dd^c psi = 4 dd^c|z|^2 (standard Vaisman form)', zero(ddc(psiD) - 4 * ddc(r2)))
lamS = sp.symbols('lamS', positive=True)
ImG = Im_z1sq * sp.log(r2)
ImG_l = ImG.subs({x1: lamS * x1, y1: lamS * y1, x2: lamS * x2, y2: lamS * y2}, simultaneous=True)
report('D: Im G(lam z) - lam^2 Im G(z) = 2 lam^2 log(lam) Im z1^2',
       sp.simplify(sp.expand_log(ImG_l - lamS**2 * ImG - 2 * lamS**2 * sp.log(lamS) * Im_z1sq, force=True)) == 0)
# positivity of omega_eps for eps = 1/4 (< 1/3, analytic bound) at sample points
gD = (om * Jm).subs(eps, sp.Rational(1, 4))
okD = True
for pt in sphere_pts:
    gg = sp.simplify(gD.subs(dict(zip(X, pt))))
    okD &= all(sp.N(gg[:m, :m].det(), 30) > 0 for m in range(1, 5))
report('D: omega_eps (eps = 1/4) positive definite at 6 sphere points', okD)

# ---------------- Part E ----------------
eE = sp.Rational(3, 20)
Re_z1_4 = sp.re(sp.expand(z1**4))
psi0E = r2 + eE * Re_z1_4 / r2
omE = ddc(psi0E)
hE = sp.simplify(ev2(omE, Ev, Rv))
report('E: sigma(E,R) = 4|z|^2 - 12 eps Re(z1^4)/|z|^2', sp.simplify(hE - 4 * r2 + 12 * eE * Re_z1_4 / r2) == 0)
gA = ddc(hE) * Jm
ptE = {x1: 1, y1: 1, x2: 0, y2: 0}      # z1 = 1 + i, z1^4 = -4
gAp = sp.simplify(gA.subs(ptE))
vE = sp.Matrix([1, 1, 0, 0])            # radial direction in the z1-plane
qv = sp.simplify((vE.T * gAp * vE)[0, 0])
report('E: |A|^2 = sigma(E,R) has a negative Levi direction at z = (1+i, 0)', qv < 0, '(value %s)' % qv)
g0p = sp.simplify((omE * Jm).subs(ptE))
report('E: psi0 itself is strictly psh at that point', all(g0p[:m, :m].det() > 0 for m in range(1, 5)))
psiE = sp.integrate(sp.expand(sp.cos(2 * s) * sp.expand_trig(rot(hE, s))), (s, -sp.pi / 4, sp.pi / 4))
report('E: averaged psi = 4(|z|^2 - eps Re(z1^4)/|z|^2) = 2(psi0(e^{i pi/4}z) + psi0(e^{-i pi/4}z))',
       sp.simplify(psiE - 4 * (r2 - eE * Re_z1_4 / r2)) == 0 and
       sp.simplify(psiE - 2 * (rot(psi0E, sp.pi / 4) + rot(psi0E, -sp.pi / 4))) == 0)
gpsiE = sp.simplify((ddc(psiE) * Jm).subs(ptE))
report('E: averaged psi strictly psh at that point', all(gpsiE[:m, :m].det() > 0 for m in range(1, 5)))

# ---------------- Part F ----------------
mp.mp.dps = 30
ccm = mp.mpf(1) / 10
lam_m = mp.mpf(1) / 2
lm = mp.log(lam_m)
epsm = 2 * ccm * lm
k = 2 * lm; ak = mp.pi / (2 * abs(k))
Gfun = sp.lambdify((x1, y1, x2, y2, p), Greal, 'mpmath')
Gi_f = [sp.lambdify((x1, y1, x2, y2, p), g, 'mpmath') for g in Gi]
Gp_f = sp.lambdify((x1, y1, x2, y2, p), Gp, 'mpmath')
Gij_f = [[sp.lambdify((x1, y1, x2, y2, p), sp.diff(Greal, X[i], X[j]), 'mpmath') for j in range(4)] for i in range(4)]
Gip_f = [sp.lambdify((x1, y1, x2, y2, p), sp.diff(Greal, X[i], p), 'mpmath') for i in range(4)]
Gpp_f = sp.lambdify((x1, y1, x2, y2, p), sp.diff(Greal, p, 2), 'mpmath')
Jn = mp.matrix([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]])
def psi0(v):
    return mp.findroot(lambda P: Gfun(*v, P), v[0]**2 + v[1]**2 + v[2]**2 + v[3]**2)
def hess(v):
    P = psi0(v); gp = Gp_f(*v, P)
    d1v = [-Gi_f[i](*v, P) / gp for i in range(4)]
    H = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4):
            H[i, j] = -(Gij_f[i][j](*v, P) + Gip_f[i](*v, P) * d1v[j] + Gip_f[j](*v, P) * d1v[i]
                        + Gpp_f(*v, P) * d1v[i] * d1v[j]) / gp
    return H
def ddc_mat(v):
    H = hess(v); HJ = H * Jn
    return -HJ + HJ.T
Dc = [[lm, epsm], [0, lm]]                       # D' = l I + eps N
def apply_c(M, v):                               # complex 2x2 M acting on real 4-vector v
    za, zb = mp.mpc(v[0], v[1]), mp.mpc(v[2], v[3])
    wa = M[0][0] * za + M[0][1] * zb; wb = M[1][0] * za + M[1][1] * zb
    return [mp.re(wa), mp.im(wa), mp.re(wb), mp.im(wb)]
def flowJ(sv):                                   # Psi_s = exp(i s D')
    e = mp.exp(1j * sv * lm)
    return [[e, e * 1j * sv * epsm], [0, e]]
def A_at(v): return mp.matrix(apply_c(Dc, v))
def omAJA(v):
    S = ddc_mat(v); Av = A_at(v); JAv = Jn * Av
    return (Av.T * S * JAv)[0, 0]
zt = [mp.mpf('0.3'), mp.mpf('-0.2'), mp.mpf('0.7'), mp.mpf('0.4')]
psi_int = mp.quad(lambda sv: mp.cos(abs(k) * sv) * omAJA(apply_c(flowJ(sv), zt)), [-ak, 0, ak])
psi_cl = abs(k) * (psi0(apply_c(flowJ(ak), zt)) + psi0(apply_c(flowJ(-ak), zt)))
report('F: H_A, int cos(|k|s) w(A,JA)(Psi_s z) ds = |k|(psi0(Psi_a z) + psi0(Psi_-a z))',
       abs(psi_int - psi_cl) < mp.mpf(10)**-20, '(psi = %s, diff %s)' % (mp.nstr(psi_int, 12), mp.nstr(abs(psi_int - psi_cl), 3)))
def realmat(M):
    R = mp.matrix(4, 4)
    for col in range(4):
        e = [0] * 4; e[col] = 1
        v = apply_c(M, e)
        for row in range(4): R[row, col] = v[row]
    return R
gsum = mp.matrix(4, 4)
for sv in (ak, -ak):
    Pm = realmat(flowJ(sv)); S = ddc_mat(apply_c(flowJ(sv), zt))
    gsum += abs(k) * (Pm.T * S * Pm) * Jn
gsum = (gsum + gsum.T) / 2
ev = mp.eigsy(gsum)[0]
report('F: H_A, dd^c psi = |k|(Psi_a^* + Psi_-a^*) dd^c psi0 positive definite at z',
       min(ev) > 0, '(min eig %s)' % mp.nstr(min(ev), 5))
# homogeneity of psi under exp(tD') (automorphy) at the test point, t = 1 (= deck transformation)
def flowR(tv): e = mp.exp(tv * lm); return [[e, e * tv * epsm], [0, e]]
def psi_out(v): return abs(k) * (psi0(apply_c(flowJ(ak), v)) + psi0(apply_c(flowJ(-ak), v)))
report('F: H_A, psi(exp(D\')z) = lam^2 psi(z)',
       abs(psi_out(apply_c(flowR(1), zt)) - lam_m**2 * psi_out(zt)) < mp.mpf(10)**-20)
dJ = mp.diff(lambda sv: psi0(apply_c(flowJ(sv), zt)), 0)
report('F: H_A, (JA) psi0 != 0 at z (omega~ not JA-invariant)', abs(dJ) > mp.mpf(10)**-5,
       '(JA psi0 = %s)' % mp.nstr(dJ, 5))
# Levi positivity of psi0 on random sphere points (numerical support that omega~ is Kaehler)
import random
random.seed(1)
mn = mp.inf
for _ in range(200):
    v = [mp.mpf(random.gauss(0, 1)) for _ in range(4)]
    nv = mp.sqrt(sum(q * q for q in v)); v = [q / nv for q in v]
    g = ddc_mat(v) * Jn; g = (g + g.T) / 2
    mn = min(mn, min(mp.eigsy(g)[0]))
report('F: H_A, Levi form of psi0 positive on 200 random sphere points', mn > 0, '(min eig %s)' % mp.nstr(mn, 5))

print('ALL PASS' if ok_all else 'SOME FAIL')
