"""Gate 0 (floating point, plus one exact check): the per-ray two-point reduction of the lock.
For a Parseval frame and a ray j put phi_a = K_j psi_a.  Checked here:
 (i)   sum_a c_a phi_a phi_a^* = K_j
 (ii)  D_jab = det Gram(phi_a, phi_b)
 (iii) the polar leak operator K_j |u_j><u_j| K_j of the triple (j, a, b) is a function of the PHASE-FIXED pair (phi_a, phi_b), where the
       phase of psi_a is chosen with <psi_j|psi_a> >= 0 (without the gauge the claim is false: first run gave deviations up to 0.68):
       rebuild the triple as psi_j, sqrt(1-|phi_a|^2) psi_j + phi_a, sqrt(1-|phi_b|^2) psi_j + phi_b and compare
 (iv)  hence N_j/c_j = sum_{a<b} c_a c_b det Gram(phi_a, phi_b) * leak(phi_a, phi_b): a quadratic form in the conditional measure
 (v)   flag (+) qubit POVM: the two-branch simulation reproduces the depolarised POVM exactly at v = f(w), f(w) = 1 - 3(1-w)/(2(2-w));
       exact identities f(sqrt(2/3)) = (8+3 sqrt6)/20 and f(sqrt3/2) = (11+6 sqrt3)/26 in Q(sqrt6), Q(sqrt3) with Fractions."""
import itertools, numpy as np
from fractions import Fraction as Fr
W3 = np.exp(2j*np.pi/3)
def polar(X): u, _, w = np.linalg.svd(X); return u @ w
def parseval(G):
    w, V = np.linalg.eigh(G.conj().T @ G); F = G @ (V*w**-.5) @ V.conj().T; c = np.linalg.norm(F, axis=1)**2; return c, F/np.sqrt(c)[:, None]
def hesse():
    f = np.array([0, 1, -1])/np.sqrt(2); X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, W3, W3*W3])
    return np.full(9, 1/3), np.array([np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) @ f for a in range(3) for b in range(3)])
def tet(): return np.array([.5, .5, .5, .5, 1.]), np.array([[1, 0, 0]] + [[1/np.sqrt(3), np.sqrt(2/3)*W3**k, 0] for k in range(3)] + [[0, 0, 1]], complex)
def trine(): return np.array([2/3, 2/3, 2/3, 1.]), np.array([[1, 0, 0], [-.5, 3**.5/2, 0], [-.5, -3**.5/2, 0], [0, 0, 1]], complex)
def leak_polar(psis, pos=0):
    U = polar(np.array(psis).T); K = np.eye(3) - np.outer(psis[pos], psis[pos].conj()); v = K @ U[:, pos]; return np.outer(v, v.conj())
def gauge(pj, pa):
    """phase that makes <psi_j|psi_a> >= 0: the kernel depends on phi_a only after this gauge fixing (phi_a alone forgets the phase of the height)."""
    z = np.vdot(pj, pa); return 1. if abs(z) < 1e-14 else np.conj(z)/abs(z)
def check(name, c, R):
    n = len(c); e = [0.]*4
    for j in range(n):
        K = np.eye(3) - np.outer(R[j], R[j].conj()); phi = (K @ R.T).T; e[0] = max(e[0], np.linalg.norm(sum(c[a]*np.outer(phi[a], phi[a].conj()) for a in range(n)) - K))
        Ntri = np.zeros((3, 3), complex); Npair = np.zeros((3, 3), complex)
        for a, b in itertools.combinations([q for q in range(n) if q != j], 2):
            D = abs(np.linalg.det(R[[j, a, b]].T))**2; G2 = np.array([[np.vdot(phi[a], phi[a]), np.vdot(phi[a], phi[b])], [np.vdot(phi[b], phi[a]), np.vdot(phi[b], phi[b])]]); D2 = np.linalg.det(G2).real
            e[1] = max(e[1], abs(D - D2))
            if D < 1e-9: continue
            L1 = leak_polar([R[j], R[a], R[b]]); ga = gauge(R[j], R[a])*phi[a]; gb = gauge(R[j], R[b])*phi[b]            # phase-fixed representatives
            ra = np.sqrt(max(1 - np.vdot(ga, ga).real, 0))*R[j] + ga; rb = np.sqrt(max(1 - np.vdot(gb, gb).real, 0))*R[j] + gb
            L2 = leak_polar([R[j], ra, rb]); e[2] = max(e[2], np.linalg.norm(L1 - L2)); Ntri += c[a]*c[b]*D*L1; Npair += c[a]*c[b]*D2*L2
        e[3] = max(e[3], np.linalg.norm(Ntri - Npair))
    print("%-22s n = %d | (i) %.1e | (ii) %.1e | (iii) %.1e | (iv) %.1e" % (name, n, *e)); return max(e)
def flag_sim(c, R, w):
    """flag = last ray; in-plane rays with weights c[:-1] (sum 2).  Returns max deviation of the simulated effects from the depolarised POVM at v = f(w)."""
    v = 1 - 3*(1 - w)/(2*(2 - w)); tau = (1 - v)/3; eta = 2*tau; m = len(c) - 1; E3 = np.diag([0, 0, 1.]); PE = np.eye(3) - E3; dev = 0.
    wq = 1 - 2*tau/(1 - eta)                                           # qubit visibility actually used: (1-eta)(1-wq)/2 = tau; wq <= w
    for a in range(m):
        Pa = np.outer(R[a], R[a].conj()); eff = (1 - eta)*c[a]*(wq*Pa + (1 - wq)*PE/2) + eta*(c[a]/2)*(Pa + E3); dev = max(dev, np.linalg.norm(eff - c[a]*(v*Pa + tau*np.eye(3))))
    flag = (1 - eta)*E3 + eta*sum((c[a]/2)*(PE - np.outer(R[a], R[a].conj())) for a in range(m)); dev = max(dev, np.linalg.norm(flag - (v*E3 + tau*np.eye(3)))); return v, wq, dev
class Q:
    """a + b sqrt(d), exact."""
    def __init__(s, a, b, d): s.a, s.b, s.d = Fr(a), Fr(b), d
    def __add__(s, o): return Q(s.a + o.a, s.b + o.b, s.d)
    def __sub__(s, o): return Q(s.a - o.a, s.b - o.b, s.d)
    def __mul__(s, o): return Q(s.a*o.a + s.b*o.b*s.d, s.a*o.b + s.b*o.a, s.d)
    def inv(s): n = s.a*s.a - s.b*s.b*s.d; return Q(s.a/n, -s.b/n, s.d)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
if __name__ == "__main__":
    rng = np.random.default_rng(0); worst = 0.
    for nm, (c, R) in (("Hesse", hesse()), ("flagged tetrahedron", tet()), ("flagged trine", trine())): worst = max(worst, check(nm, c, R))
    for n in (4, 5, 7, 9): worst = max(worst, check("random", *parseval(rng.normal(size=(n, 3)) + 1j*rng.normal(size=(n, 3)))))
    print("worst deviation over (i)-(iv): %.1e" % worst)
    for nm, (c, R), w in (("flagged tetrahedron", tet(), (2/3)**.5), ("flagged trine", trine(), 3**.5/2)):
        v, wq, dev = flag_sim(c, R, w); print("(v) %-20s w = %.6f -> v = f(w) = %.9f | qubit visibility used %.6f | max |simulated effect - depolarised effect| = %.1e" % (nm, w, v, wq, dev))
    f = lambda w, d: Q(1, 0, d) - Q(3, 0, d)*(Q(1, 0, d) - w)*((Q(2, 0, d) - w)*Q(2, 0, d)).inv()
    print("exact: f(sqrt(2/3)) == (8+3 sqrt6)/20 :", f(Q(0, Fr(1, 3), 6), 6) == Q(Fr(8, 20), Fr(3, 20), 6), "| f(sqrt3/2) == (11+6 sqrt3)/26 :", f(Q(0, Fr(1, 2), 3), 3) == Q(Fr(11, 26), Fr(6, 26), 3))
