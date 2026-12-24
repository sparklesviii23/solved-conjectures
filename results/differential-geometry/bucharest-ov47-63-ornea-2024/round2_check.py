# Replay: python3 -I round2_check.py m starts seed solv Ha neg
#   m     real dimension (4, 6, 8)
#   solv  1: impose Cartan's solvability criterion
#   Ha    1: impose rho = -a d^c theta with a free (the hypothesis (H_a)); 0: no condition on rho
#   neg   1: add the penalty pushing a <= -0.1 (only with Ha = 1)
# Checks the identities of part3_round2.md on every converged solution:
#   (R2-1) sum_k [x_k, J x_k]_m + v = 0                      (m-component of Prop 4.3(c))
#   (R2-2) the J-antilinear part of D00 is symmetric           (integrability + N00 in sp)
#   (R2-3) 2|v|^2 + 2|S+|^2 = D11 (n lam - D11)                (Lemma R2.2, the key identity)
#   (R2-4) 0 <= D11 <= (n-1) lam                               (Corollary R2.3)
#   (R2-5) a lam^3 D11 = |Q_{JU}|^2                            (Lemma R2.4; only when Ha = 1)
#   (R2-6) a < 0  =>  D11 = 0, Q_{JU} = 0, ad_U skew (Vaisman) (Theorem R2.5; only when Ha = 1)
# The Lee form has random length lam in [0.5, 2] (not normalised), so the lam-dependence is tested.
import sys, numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import liealg as L

m = int(sys.argv[1]); NS = int(sys.argv[2]); seed = int(sys.argv[3])
solv = int(sys.argv[4]); Ha = int(sys.argv[5]); neg = int(sys.argv[6]) if len(sys.argv) > 6 else 0
n = m // 2
J = L.Jmat(m); W = L.omega(m)
pairs = [(i, j) for i in range(m) for j in range(i+1, m)]
nC = len(pairs)*m

def unpack(x):
    C = np.zeros((m, m, m))
    for p, (i, j) in enumerate(pairs):
        C[i, j] = x[p*m:(p+1)*m]; C[j, i] = -x[p*m:(p+1)*m]
    return C, x[nC:nC+m], x[nC+m]

def make_resid(lam):
    def resid(x):
        C, th, a = unpack(x)
        r = [L.jacobi(C), L.nijenhuis(C, J), np.einsum('ijj->i', C),
             np.einsum('ijk,k->ij', C, th).ravel(), (L.d2(C, W) - L.wedge12(th, W)).ravel(),
             [th @ th - lam**2]]
        if solv: r.append(L.killing_solv(C))
        if Ha: r.append((L.rho(C) + a*L.dc_theta(C, th, J)).ravel())
        if neg: r.append([10.0*max(0.0, a + 0.1)])
        return np.concatenate([np.ravel(t) for t in r])
    return resid

def frame(th):
    e0 = th/np.linalg.norm(th); e1 = J@e0
    P = np.eye(m) - np.outer(e0, e0) - np.outer(e1, e1)
    B = []
    for v in np.eye(m):
        w = P@v
        for b in B: w = w - (b@w)*b
        if np.linalg.norm(w) < 1e-6: continue
        w = w/np.linalg.norm(w); Jw = J@w
        for b in B: Jw = Jw - (b@Jw)*b
        B += [w, Jw/np.linalg.norm(Jw)]
        if len(B) == m-2: break
    return e0, e1, np.array(B).T

def checks(C, th, a):
    lam = np.linalg.norm(th)
    e0, e1, Bm = frame(th)
    J0 = Bm.T@J@Bm
    De1 = L.br(C, e0, e1); D11 = De1@e1; v = Bm.T@De1
    A0 = L.ad(C, e0); D00 = Bm.T@A0@Bm
    Dp = (D00 - J0@D00@J0)/2; Dm = (D00 + J0@D00@J0)/2
    Sp = (Dp + Dp.T)/2
    xs = [Bm[:, 2*k] for k in range(n-1)]
    H = sum(L.br(C, x, J@x) for x in xs)
    r1 = np.linalg.norm(Bm.T@H + v)
    r2 = np.linalg.norm(Dm - Dm.T)
    lhs = 2*v@v + 2*np.sum(Sp*Sp); rhs = D11*(n*lam - D11)
    r3 = abs(lhs - rhs)
    ok4 = (-1e-9 <= D11 <= (n-1)*lam + 1e-9)
    out = dict(lam=lam, D11=D11, v=np.linalg.norm(v), Sp=np.linalg.norm(Sp), r1=r1, r2=r2, r3=r3, ok4=ok4)
    if Ha:
        JU = J@th; AJU = L.ad(C, JU)
        Q = (AJU + J@AJU@J)/2
        out['a'] = a
        out['r5'] = abs(a*lam**3*D11 - np.sum(Q*Q))
        AU = L.ad(C, th)
        out['Q'] = np.linalg.norm(Q); out['adU_sym'] = np.linalg.norm(AU + AU.T)
    return out

if __name__ == '__main__':
    rng = np.random.default_rng(seed); rows = []
    for s in range(NS):
        lam = rng.uniform(0.5, 2.0)
        x0 = rng.normal(size=nC + m + 1)
        res_f = make_resid(lam)
        sol = least_squares(res_f, x0, xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=4000)
        if np.linalg.norm(res_f(sol.x)) > 1e-9: continue
        C, th, a = unpack(sol.x)
        rows.append(checks(C, th, a))
    print('m=%d solv=%d Ha=%d neg=%d starts=%d converged=%d' % (m, solv, Ha, neg, NS, len(rows)))
    for o in rows:
        s = '  lam %.3f D11/lam %.4f |v| %.1e |S+| %.3f  R2-1 %.1e R2-2 %.1e R2-3 %.1e R2-4 %s' % (
            o['lam'], o['D11']/o['lam'], o['v'], o['Sp'], o['r1'], o['r2'], o['r3'], o['ok4'])
        if Ha: s += '  a %+.4f R2-5 %.1e |Q_JU| %.1e |adU+adU^T| %.1e' % (o['a'], o['r5'], o['Q'], o['adU_sym'])
        print(s)
    if rows:
        tol = 1e-7
        allok = all(o['r1'] < tol and o['r2'] < tol and o['r3'] < tol and o['ok4'] for o in rows)
        if Ha:
            allok = allok and all(o['r5'] < tol for o in rows)
            negs = [o for o in rows if o['a'] < -1e-9]
            allok = allok and all(abs(o['D11']) < tol and o['Q'] < 1e-6 and o['adU_sym'] < 1e-6 for o in negs)
            print('  solutions with a < 0: %d (all must have D11 = 0, Q_JU = 0, ad_U skew)' % len(negs))
        print('  ALL PASS' if allok else '  FAIL')
