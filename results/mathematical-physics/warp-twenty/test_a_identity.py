"""Results 1, 2, 17: exact identity for unit-lapse flat-slice drives. 4D curvature by computer algebra, then space integrals."""
import sympy as sp, numpy as np, sys
bad = 0; t, x, y, z = X = sp.symbols('t x y z'); R = sp.Rational
b = [R(1, 3)*x*y+t*z**2/5+x*R(2, 7), y*z*R(1, 2)-x**2/4+t*x+y*R(2, 7), x*y*z/3-y**2/6+z*R(2, 7)]      # any polynomial shift; dx/dt=b for Eulerian observers
g = sp.zeros(4); g[0, 0] = -1+sum(q*q for q in b)
for i in range(3): g[0, i+1] = g[i+1, 0] = -b[i]; g[i+1, i+1] = 1
gi = sp.simplify(g.inv()); D = sp.diff
Ga = [[[sp.expand(sum(gi[a, d]*(D(g[d, c], X[e])+D(g[d, e], X[c])-D(g[c, e], X[d])) for d in range(4))/2) for c in range(4)] for e in range(4)] for a in range(4)]
pt = {t: R(1, 2), x: R(1, 3), y: R(-2, 5), z: R(3, 7)}
def ric(c, e): return sum(D(Ga[a][c][e], X[a])-D(Ga[a][c][a], X[e]) for a in range(4))+sum(Ga[a][a][d]*Ga[d][c][e]-Ga[a][e][d]*Ga[d][c][a] for a in range(4) for d in range(4))
Rm = sp.Matrix(4, 4, lambda c, e: ric(c, e).subs(pt)); G = g.subs(pt); GI = gi.subs(pt); n = sp.Matrix([1]+[q.subs(pt) for q in b])
S = sum(GI[i, j]*Rm[i, j] for i in range(4) for j in range(4)); T = Rm-G*S/2; rho8 = (n.T*T*n)[0]; p8 = (sum(GI[i, j]*T[i, j] for i in range(4) for j in range(4))+rho8)/3
K = sp.Matrix(3, 3, lambda i, j: (D(b[i], X[j+1])+D(b[j], X[i+1]))/2); th = K.trace(); k2 = sum(q*q for q in K); dth = D(th, t)+sum(b[i]*D(th, X[i+1]) for i in range(3)); s2 = k2-th**2/3
e1 = sp.simplify(rho8-((th**2-k2)/2).subs(pt)); e2 = sp.simplify(R(3, 2)*(rho8+p8)+(dth+R(3, 2)*s2).subs(pt)); print('8 pi rho = (theta^2-K^2)/2 : error', e1, '| 12 pi (rho+p) = -dtheta/dtau-(3/2) shear^2 : error', e2); bad += e1 != 0 or e2 != 0
# space integrals for random compact time-dependent shifts (Fourier derivatives), with and without cosmic expansion H
N = 72; L = 2.4; h = L/N; c = (np.arange(N)-N/2)*h; Xg = np.array(np.meshgrid(c, c, c, indexing='ij')); r2 = (Xg**2).sum(0); w = np.where(r2 < 1, np.exp(-1.5/np.maximum(1-r2, 1e-12)), 0); kf = 2*np.pi*np.fft.fftfreq(N, h); KK = np.array(np.meshgrid(kf, kf, kf, indexing='ij')); d = lambda f, i: np.fft.ifftn(1j*KK[i]*np.fft.fftn(f)).real
rng = np.random.default_rng(1)
for H in (0., .7):
    for trial in range(2):
        A, B = rng.normal(size=(2, 3, 4)); f = lambda C: np.array([w*(C[i, 0]+C[i, 1]*Xg[0]+C[i, 2]*Xg[1]*2+C[i, 3]*np.sin(3*Xg[2])) for i in range(3)]); u, ut = f(A), f(B)
        J = np.array([[d(u[i], j) for j in range(3)] for i in range(3)]); div = J[0, 0]+J[1, 1]+J[2, 2]; k = (J+J.transpose(1, 0, 2, 3, 4))/2; om2 = ((J-J.transpose(1, 0, 2, 3, 4))**2).sum((0, 1))/2; divt = sum(d(ut[i], i) for i in range(3))
        ks = (k**2).sum((0, 1)); rho = (4*H*div+div**2-ks)/(16*np.pi); adv = divt+sum((H*Xg[i]+u[i])*d(div, i) for i in range(3)); np12 = -adv-1.5*(ks-div**2/3)
        I1, I2, W = rho.sum()*h**3, np12.sum()*h**3/(12*np.pi), om2.sum()*h**3; print('H=%.1f: int rho = %.6f, -(1/32pi) int curl^2 = %.6f | int(rho+p) = %.6f, -(1/16pi) int curl^2 = %.6f | min(rho+p) = %.3f' % (H, I1, -W/32/np.pi, I2, -W/16/np.pi, np12.min()/(12*np.pi))); bad += abs(I1+W/32/np.pi) > 2e-3*W/32/np.pi or abs(I2+W/16/np.pi) > 4e-3*W/16/np.pi or np12.min() >= 0
# result 17: proper-time average along dust that crosses a steady sublight bubble is negative: int 12 pi (rho+p) dtau = -(3/2) int shear^2 dtau
v = .6; rf = lambda q: np.sqrt((q**2).sum(-1)); fs = lambda r: np.exp(-r**4)
def beta(q): return np.stack([v*fs(rf(q)), 0*q[..., 0], 0*q[..., 0]], -1)
def grad(F, q, e=1e-4): return np.stack([(F(q+e*np.eye(3)[j])-F(q-e*np.eye(3)[j]))/(2*e) for j in range(3)], -1)
q = np.array([[2.5, .5, 0.], [2.5, .7, 0.], [2.5, 1.1, .2]]); dt = .004; s1 = np.zeros(3); s2_ = np.zeros(3); divf = lambda p: np.trace(grad(beta, p), axis1=-2, axis2=-1)
for j in range(16000):
    kk = grad(beta, q); kk = (kk+kk.transpose(0, 2, 1))/2; tr = np.trace(kk, axis1=1, axis2=2); sh = (kk**2).sum((1, 2))-tr**2/3; w_ = beta(q)-np.array([v, 0, 0]); adv = (grad(divf, q)*w_).sum(-1); s1 += (-adv-1.5*sh)*dt; s2_ += -1.5*sh*dt; mid = q+.5*dt*w_; q = q+dt*(beta(mid)-np.array([v, 0, 0]))
out = q[:, 0] < -2.2; print('dust through the bubble: int 12pi(rho+p) =', np.round(s1, 4), ' -(3/2) int shear^2 =', np.round(s2_, 4), 'passed:', out); bad += (abs(s1-s2_)[out] > .003).any() or not (s1[out] < 0).all() or out.sum() < 2
g = np.linspace(-1.8, 1.8, 121); Xa, Ya = np.meshgrid(g, g[g >= 0], indexing='ij'); r = np.sqrt(Xa**2+Ya**2)+1e-12; f = np.exp(-r**4); fx, fy, fxx = -4*r**2*Xa*f, -4*r**2*Ya*f, (-4*r**2-8*Xa**2+16*r**4*Xa**2)*f; Cc = -((f-1)*fxx+fx**2+.75*fy**2); w = Ya*(fy**2 > 1e-8); print('share of the volume with rho<0 where C >= 0 (steady Alcubierre bubble): %.2f' % ((w*(Cc >= 0)).sum()/w.sum()))
print('a:', 'FAIL' if bad else 'PASS'); sys.exit(int(bad > 0))
