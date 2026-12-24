"""Results 18, 19, 20: least cost of a bubble: divergence-free, any shift (shear), curl-free."""
import numpy as np, sys, sympy as sp
from scipy.linalg import eigh_tridiagonal, solve
bad = 0
# l=1 fields: beta = a(r) cos(th) e_r - b(r) sin(th) e_th; a=b=v at r=1, a=b=0 at r=R1. int e_ij e_ij and theta^2 as quadratic forms (linear elements in r)
def minimum(R1, lam, n=1600):                                  # minimise int (e_ij e_ij + lam theta^2) dV
    r = np.geomspace(1, R1, n+1); A = np.zeros((2*n+2, 2*n+2)); gx = np.array([-1, 1])/np.sqrt(3)
    for i in range(n):
        h = r[i+1]-r[i]
        for g in gx:
            s = (1+g)/2; q = r[i]+s*h; Na = np.array([1-s, 0, s, 0]); Nb = np.array([0, 1-s, 0, s]); da = np.array([-1, 0, 1, 0])/h; db = np.array([0, -1, 0, 1])/h
            err = da; ett = (Na-Nb)/q; ert = .5*(-Na/q-db+Nb/q)          # e_rr=a' cos, e_tt=e_pp=(a-b)/r cos, e_rt=(1/2)(-a/r - b' + b/r) sin
            th = err+2*ett; W = 4*np.pi*q*q*h/2; c2, s2 = 1/3, 2/3; M = W*(c2*(np.outer(err, err)+2*np.outer(ett, ett)+lam*np.outer(th, th))+2*s2*np.outer(ert, ert)); j = [2*i, 2*i+1, 2*i+2, 2*i+3]; A[np.ix_(j, j)] += M
    fx = [0, 1, 2*n, 2*n+1]; u = np.zeros(2*n+2); u[:2] = 1; fr = np.setdiff1d(np.arange(2*n+2), fx); u[fr] = np.linalg.solve(A[np.ix_(fr, fr)], -A[np.ix_(fr, fx)]@u[fx]); return u@A@u
kap = lambda l: (1-l**5)/(1-9*l/4+5*l**3/2-9*l**5/4+l**6)
def stokes(R1, deg=16):                                         # exactly divergence-free: b = a+r a'/2, a(r) polynomial in ln r with a(1)=1, a'(1)=a(R1)=a'(R1)=0
    P = np.polynomial.legendre; Lg = np.log(R1); x, w = P.leggauss(80); s = Lg*(x+1)/2; q = np.exp(s); W = w*Lg/2*q; C = np.eye(deg); D = lambda k, xx: np.array([P.legval(xx, P.legder(c, k) if k else c)*(2/Lg)**k for c in C])
    f0, f1, f2 = D(0, x), D(1, x), D(2, x); a_, da = f0, f1/q; b_ = f0+f1/2; db = (f1+f2/2)/q; err, ett, ert = da, (a_-b_)/q, .5*(-a_/q-db+b_/q); M = 4*np.pi*np.einsum('k,ik,jk->ij', W*q*q, err, err)/3+8*np.pi*np.einsum('k,ik,jk->ij', W*q*q, ett, ett)/3+4*np.pi*np.einsum('k,ik,jk->ij', W*q*q, ert, ert)*4/3
    e = np.array([-1., 1.]); B = np.vstack([D(0, e).T, D(1, e).T]); rhs = np.array([1., 0, 0, 0]); KK = np.block([[2*M, B.T], [B, np.zeros((4, 4))]]); c = np.linalg.solve(KK, np.r_[np.zeros(deg), rhs])[:deg]; return c@M@c
for R1 in (1.1, 2., 5., 1000.):
    m = stokes(R1); print('zero expansion, outer radius %6.1f: min int K^2 = %.5f pi, Stokes formula %.5f pi; energy floor %.4f v^2 R' % (R1, m/np.pi, 3*kap(1/R1), m/(16*np.pi))); bad += abs(m/(3*np.pi*kap(1/R1))-1) > 1e-3
m = [minimum(R1, -1/3, 700) for R1 in (50., 400.)]; print('any shift: min int shear^2 = %.4f pi, %.4f pi for outer radius 50, 400; limit 24/11 pi = %.4f pi' % (m[0]/np.pi, m[1]/np.pi, 24/11)); bad += abs(m[1]/np.pi/(24/11)-1) > .02 or min(m) < 24/11*np.pi*.999
# curl-free: beta=grad(phi), phi=v x f(r): negative energy E- against the floor v^2 R^2/(8(R+R1)); axisymmetric quadrature. Also radial check pi M^2/rho
def Eminus(f, R1, n=1500, m=160):
    r = np.linspace(1, R1, n+1); r = (r[1:]+r[:-1])/2; h = (R1-1)/n; e = 1e-5; f0, f1, f2 = f(r), (f(r+e)-f(r-e))/(2*e), (f(r+e)-2*f(r)+f(r-e))/e**2; u, w = np.polynomial.legendre.leggauss(m)
    P, U = np.meshgrid(r, u, indexing='ij'); g, g1, g2 = P*f0[:, None], (f0+r*f1)[:, None], (2*f1+r*f2)[:, None]; c, s2 = U, 1-U*U            # phi=g(r) cos(th)
    a, tt, pp, rt2 = g2*c, (g1/P-g/P**2)*c, (g1/P-g/P**2)*c, (g1/P-g/P**2)**2*s2; sg = a*tt+a*pp+tt*pp-rt2; V = 2*np.pi*P**2*h*w[None]; return -(np.minimum(sg, 0)*V).sum()/(8*np.pi), (np.maximum(sg, 0)*V).sum()/(8*np.pi)
st = lambda s: np.where(s <= 0, 1., np.where(s >= 1, 0., 1-s**3*(10-15*s+6*s*s)))
for R1 in (1.2, 2., 4., 8.):
    Em, Ep = Eminus(lambda r: st((r-1)/(R1-1)), R1); print('curl-free bubble, R1=%.1f R: E- = %.4f v^2 R, E+ = %.4f; floor %.4f' % (R1, Em, Ep, 1/(8*(1+R1)))); bad += Em < 1/(8*(1+R1)) or abs(Em/Ep-1) > .02
for p in (.5, .7, 1., 2.):
    r = np.geomspace(1e-7, 1, 200001); d1 = -p*r**(p-1); sg = 2*(-p*(p-1)*r**(p-2))*d1/r+d1**2/r**2; I = np.trapezoid(np.maximum(sg, 0)*4*np.pi*r*r, r)+4*np.pi*r[0]*d1[0]**2; print('radial phi=1-r^%.1f: int sigma2+ = %.4f pi (floor 1 pi)' % (p, I/np.pi)); bad += I < np.pi*.999
# curl-free family phi = h(x) chi(s), s = distance from the axis: E- goes to 0 when the outer radius grows
S5 = lambda q: np.where(q <= 0, 0., np.where(q >= 1, 1., q**3*(10-15*q+6*q*q))); S1 = lambda q: np.where((q <= 0) | (q >= 1), 0., 30*q*q*(1-q)**2); S2 = lambda q: np.where((q <= 0) | (q >= 1), 0., 60*q*(1-q)*(1-2*q))
from scipy.integrate import cumulative_trapezoid
x = np.linspace(0, 6, 6001); hp = np.where(x <= 1, 1., 0.)+np.where(x > 1, 1-1.0*S5((x-1)/1.5), 0)-np.where(x > 1, S1((x-1)/5)*0, 0); bump = np.where((x > 2) & (x < 6), S1((x-2)/4), 0); h0 = cumulative_trapezoid(hp, x, initial=0); hp = hp-bump*h0[-1]/np.trapezoid(bump, x); h = cumulative_trapezoid(hp, x, initial=0); h2 = np.gradient(hp, x); last = 9
for L in (1e1, 1e2, 1e4, 1e8, 1e16):
    l = np.linspace(0, 1, 3001); LL = np.log(L); s = np.exp(l*LL); chi = 1-S5(l); c1 = -S1(l)/(LL*s); c2 = -S2(l)/(LL*s)**2+S1(l)/(LL*s*s); H, C = np.meshgrid(np.arange(len(x)), np.arange(len(l)), indexing='ij'); H, C = H[::5], C[::5]
    sg = h2[H]*chi[C]*h[H]*(c2+c1/s)[C]+h[H]**2*(c2*c1/s)[C]-hp[H]**2*c1[C]**2; W = 2*2*np.pi*s[C]**2*LL*(l[5]-l[0])*(x[5]-x[0]); Em, Ep = -(np.minimum(sg, 0)*W).sum()/(8*np.pi), (np.maximum(sg, 0)*W).sum()/(8*np.pi)
    print('curl-free, long shape, outer radius %.0e R: E- = %.4f v^2 R, E+ = %.4f, E- * ln = %.3f' % (L, Em, Ep, Em*LL)); bad += Em >= last or abs(Em/Ep-1) > .03 or Em < 1/(8*(1+max(L, 6))); last = Em
# ADM momentum of the Stokes field (cabin speed +v along x, R=1): -(1/8pi) oint (K_ij - theta delta_ij) n_j dS at radius r
def stk(q): r = np.sqrt((q*q).sum(-1))[..., None]; e = np.array([1., 0, 0]); return .75*(e/r+q*q[..., :1]/r**3)+.25*(e/r**3-3*q*q[..., :1]/r**5)
u, w = np.polynomial.legendre.leggauss(40); ph = np.arange(80)*2*np.pi/80; U, P = np.meshgrid(u, ph, indexing='ij'); nn = np.stack([U, np.sqrt(1-U*U)*np.cos(P), np.sqrt(1-U*U)*np.sin(P)], -1)
for r in (10., 1000.):
    e = 1e-4*r; J = np.stack([(stk(r*nn+e*np.eye(3)[j])-stk(r*nn-e*np.eye(3)[j]))/(2*e) for j in range(3)], -1); K = (J+np.swapaxes(J, -1, -2))/2; th = np.trace(K, axis1=-2, axis2=-1); f = np.einsum('abij,abj->abi', K, nn)-th[..., None]*nn; Px = -(f[..., 0]*w[:, None]).sum()*2*np.pi/80*r*r/(8*np.pi)
    print('Stokes field: ADM momentum at r=%.0f R is %.5f v R (limit 1/4)' % (r, Px))
bad += abs(Px-.25) > 1e-3
print('c:', 'FAIL' if bad else 'PASS'); sys.exit(int(bad > 0))
