"""Theorem 3, sharpness: an exact space-time (flat cavity, Kinnersley exterior) with
acceleration above 0.29 m/R0^2 and the energy conditions satisfied; the limit is 1/3."""
import numpy as np, sys
from jets import *
rng = np.random.default_rng(2)
R0, wd, Rm, R1, eta, k = 1.0, 0.02, 2.0, 6.0, 0.06, 0.96
LM = 14
def box(l, p, ra, rb, r):
    c = Jet(np.clip(r.v, ra, rb), r.g*((r.v > ra) & (r.v < rb)), r.h*((r.v > ra) & (r.v < rb)))
    i, e = l+3+p, 2-l+p
    return (4*np.pi/(2*l+1))*((c**i-ra**i)*(1/i)*r**(-l-1.0)+(rb**e-c**e)*(1/e)*r**float(l))
def mom(l, p, ra, rb): i, e = l+3+p, 2-l+p; return (rb**i-ra**i)/i, (rb**e-ra**e)/e
main = (1-eta)/(4*np.pi*mom(0, 0.5, R0, R0+wd)[0]); fill = eta/(4*np.pi*mom(0, 0.5, R0, R1)[0])
dl = 4*np.pi/3*k*main*mom(1, 0.5, R0, R0+wd)[0]                 # centre-of-mass offset
gam = 4*np.pi/3*k*main*mom(1, 0.5, R0, R0+wd)[1]                # field in the cabin per unit mass
modes = {0: [(main, 0.5, R0, R0+wd), (fill, 0.5, R0, R1)], 1: [(k*main, 0.5, R0, R0+wd)]}
for l in range(2, LM+1):
    A = np.array([[mom(l, p, Rm, R1)[j] for p in (0.5, 1.5)] for j in (0, 1)])
    al = np.linalg.solve(A, [(2*l+1)/(4*np.pi)*dl**l, 0]); modes[l] = [(al[0], 0.5, Rm, R1), (al[1], 1.5, Rm, R1)]
def leg(l, q): 
    c = [0]*l+[1]; L = np.polynomial.legendre
    return q.f(L.legval(q.v, c), L.legval(q.v, L.legder(c)), L.legval(q.v, L.legder(c, 2)))
def rhoN(r, q):
    return sum(np.polynomial.legendre.legval(q, [0]*l+[1])*sum(c*r**p*((r > a) & (r < b)) for c, p, a, b in bx) for l, bx in modes.items())
w0 = 4*np.pi*sum(c*mom(0, p, a, b)[1] for c, p, a, b in modes[0])
def metric(X, m0):
    t, x = X[0], X[1:]; r = sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]); q = x[2]/r
    K = 3*gam*m0
    m = m0*(1+K*t).inv(); md = -K*m0*(1+K*t)**(-2.0)
    w = sum(leg(l, q)*sum(c*box(l, p, a, b, r) for c, p, a, b in bx) for l, bx in modes.items())
    d = np.eye(4); Z = [x[0], x[1], x[2]-dl]; rho = sqrt(Z[0]*Z[0]+Z[1]*Z[1]+Z[2]*Z[2])
    def newton(W):
        return [[(-1+2*m*(W-gam*x[2]) if i == 0 else 1+2*m*W) if i == j else 0*t for j in range(4)] for i in range(4)]
    gN, gNi, gNo = newton(w), newton(w0+gam*x[2]), newton(1/rho)
    # exact flat cavity: T' = sqrt(1-2 m w0), y = x(1+m w0+m gam z) - m gam |x|^2 e_z/2
    s = 1+m*w0+m*gam*x[2]; J = [[None]*4 for _ in range(3)]
    for i in range(3):
        J[i][0] = md*(x[i]*(w0+gam*x[2])-(0.5*gam*r*r if i == 2 else 0*t))
        for j in range(3):
            J[i][j+1] = (s if i == j else 0*t)+(m*gam*x[i] if j == 2 else 0*t)-(m*gam*x[j] if i == 2 else 0*t)
    gF = [[J[0][a]*J[0][b]+J[1][a]*J[1][b]+J[2][a]*J[2][b]-((1-2*m*w0) if a == b == 0 else 0*t) for b in range(4)] for a in range(4)]
    # exact Kinnersley exterior centred at z = dl; u solves the clock equation to the order needed, then the mass is a function of u
    a0 = gam*m0
    sc = (1+m0*0.5/rho)**2.0; ds = -1*(1+m0*0.5/rho)*m0/(rho*rho)                      # fixed-mass isotropic map (any map is allowed)
    Y = [Z[i]+(0.5*a0*rho*rho if i == 2 else 0*t) for i in range(3)]; xk = [sc*Y[i] for i in range(3)]
    Jx = [[ds*(Z[j]/rho)*Y[i]+sc*((1.0 if i == j else 0.0)+(a0*Z[j] if i == 2 else 0*t)) for j in range(3)] for i in range(3)]
    rk = sqrt(xk[0]*xk[0]+xk[1]*xk[1]+xk[2]*xk[2]); n = [z/rk for z in xk]
    dr = [n[0]*Jx[0][j]+n[1]*Jx[1][j]+n[2]*Jx[2][j] for j in range(3)]
    fr = (1-2*m0/rk).inv(); cl = 1+m0*gam*dl
    u = cl*t-(rk+2*m0*log(rk/(2*m0)-1))+a0*rho*Z[2]
    du = [cl+0*t]+[-1*fr*dr[j]+a0*(Z[j]*Z[2]/rho+(rho if j == 2 else 0*t)) for j in range(3)]
    mu = m0*(1+K*u).inv(); au = gam*mu; an = au*n[2]
    V = [(au if i == 2 else 0*t)-n[i]*an for i in range(3)]
    dR = [0*t]+dr; dX = [[0*t]+Jx[i] for i in range(3)]
    E = [[dX[i][b]-n[i]*dR[b]+rk*V[i]*du[b] for b in range(4)] for i in range(3)]
    gK = [[(-1*(1-2*mu/rk)-2*rk*an)*du[a]*du[b]-du[a]*dR[b]-du[b]*dR[a]+E[0][a]*E[0][b]+E[1][a]*E[1][b]+E[2][a]*E[2][b] for b in range(4)] for a in range(4)]
    ci = 1-step(r, R0+0.0*wd, Rm); co = step(r, Rm, R1)
    return [[gN[a][b]+ci*(gF[a][b]-gNi[a][b])+co*(gK[a][b]-gNo[a][b]) for b in range(4)] for a in range(4)], mu, au, n, rk, du
N = 4000; bad = 0
rr = rng.uniform(R0, R1, 200000); qq = rng.uniform(-1, 1, 200000); mn = rhoN(rr, qq)
print(f"acceleration a = {gam:.4f} m/R0^2 (limit 0.3333); smallest wall density / filler density = {(mn/(fill*rr**0.5)).min():.3f}"); bad += gam < 0.29 or mn.min() <= 0
marg = []
for m0 in (1e-4, 1e-5, 1e-6):
    v = rng.normal(size=(3, N)); v /= np.linalg.norm(v, axis=0); res = []
    for lo, hi in ((0.05, R0*(1-1e-9)), (R0*(1+1e-9), R1*(1-1e-9)), (R1*(1+1e-9), 30*R1)):
        r = np.exp(rng.uniform(np.log(lo), np.log(hi), N))
        if lo > 0.9*R0 and hi < 1.01*R1: r[:N//2] = rng.uniform(R0, R0+wd, N//2); r[r == R0] += 1e-9
        X = variables(np.vstack([rng.uniform(-1, 1, N)*5, r*v])); gj, mu, au, n, rk, du = metric(X, m0); g, G = einstein(gj); res.append((r, v, g, G/(8*np.pi), mu.v, au.v, n, rk.v, du))
    cav = np.abs(res[0][3]).max()
    r, vv, g, T, mu, au, n, rk, du = res[2]; F = 3*mu*au*(1-n[2].v)
    k_ = np.array([d.v+0*r for d in du]); ext = np.abs(T-np.einsum('n,an,bn->nab', F/(4*np.pi*rk**2), k_, k_)).max()/(m0*m0)
    r, vv, g, T, *_ = res[1]; rho, p, ok = energy_margins(g, T); base = m0*rhoN(r, vv[2])
    dec = ((rho-np.abs(p).max(1))/base).min(); sec = (np.minimum(rho+p.sum(1), (rho[:, None]+p).min(1))/base).min()
    exact = cav < 1e-11 and ext < 1e-4; good = exact and (m0 > 5e-5 or (ok.all() and dec > 0 and sec > 0)); bad += not good; marg.append(dec)
    print(f"m/R0={m0:g}: cavity {cav:.0e}, exterior error/m^2 {ext:.0e}, type I {ok.all()}, DEC margin {dec:.4f}, SEC margin {sec:.4f} {'FAIL' if not good else 'PASS' if dec > 0 else 'exact, but too heavy for this wall (theorem: m small enough)'}")
bad += not marg[0] < marg[1] < marg[2]; print('margins rise as m -> 0:', *(f'{x:.3f}' for x in marg)); print('PASS' if not bad else 'FAIL'); sys.exit(int(bad))
