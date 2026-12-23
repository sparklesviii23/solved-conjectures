# First-order test for explicit POLYTOPES in R^d:  Q=[-1/2,1/2]^d,  K = conv(Q, plateaus), L = conv(Q, apexes), so that
# L\K = narrow pyramids of thickness tau(x') = (sigma0 - 2||x'||_inf)_+ over the facet centres (first order in height a).
# Condition (first order, alpha->1/2):  R(u) = [A_Delta(u)/V_Delta] / A_Q(u) > 1 for all u.
import numpy as np, sys
from scipy.optimize import minimize
S = np.linspace(1e-9, 300, 30001); dS = S[1]-S[0]
def sinc(x): return np.sinc(x/np.pi)
def Asec(w, c):
    # (n-1)-volume of [-1/2,1/2]^n ∩ {<w,x>=c}, |w|=1; c array. Exact for <=2 nonzero weights, Fourier otherwise.
    c = np.abs(np.atleast_1d(np.asarray(c, float))); nz = np.sort(np.abs(w[np.abs(w) > 1e-14]))
    if len(nz) == 1: return (c < nz[0]/2)/nz[0]
    if len(nz) == 2:
        p, q = nz  # density of p X + q Y, X,Y~U[-1/2,1/2], p<=q: trapezoid
        return np.where(c <= (q-p)/2, 1/q, np.where(c < (p+q)/2, ((p+q)/2 - c)/(p*q), 0.0))
    P = np.prod(sinc(np.outer(S, nz)/2), axis=1)
    return (np.cos(np.outer(np.atleast_1d(c), S))*P).sum(1)*dS/np.pi
SG = (np.arange(80)+0.5)/80
def R(u, s0):
    u = np.abs(u)/np.linalg.norm(u); d = len(u)
    AQ = Asec(u, [0.0])[0]
    num = 0.0
    sg = SG*s0; dsg = s0/len(SG)
    for i in range(d):
        up = np.delete(u, i); nu = np.linalg.norm(up)
        if nu < 1e-12: continue
        a = Asec(up/nu, u[i]/(2*nu*sg))
        num += 2/np.sqrt(1-u[i]**2) * np.sum(sg**(d-2)*np.maximum(a,0))*dsg
    return num/(2*s0**d*AQ)
if __name__ == '__main__':
    d = int(sys.argv[1]); s0 = float(sys.argv[2])
    tests = {'e1': np.eye(d)[0]}
    for k in [2,3,4,6,d]:
        if k <= d: tests[f'diag{k}'] = np.r_[np.ones(k), np.zeros(d-k)]
    for name, u in tests.items(): print(name, round(R(u, s0),4), flush=True)

# --- more accurate section function: density of sum w_k X_k by repeated box-convolution on a fine grid ---
_HG = 2e-4
def Asec_conv(w, c):
    c = np.abs(np.atleast_1d(np.asarray(c, float))); nz = np.sort(np.abs(w[np.abs(w) > 1e-14]))[::-1]
    if len(nz) <= 2: return Asec(w, c)
    Hs = nz.sum()/2 + 2*_HG; x = np.arange(-Hs, Hs + _HG/2, _HG)
    f = ((np.abs(x) <= nz[0]/2)/nz[0]).astype(float)
    for wk in nz[1:]:
        Fc = np.r_[0, np.cumsum((f[1:]+f[:-1])/2)*_HG]; Fc = np.r_[Fc]  # F at grid nodes (from left)
        Fi = lambda y: np.interp(y, x, Fc, left=0, right=Fc[-1])
        f = (Fi(x + wk/2) - Fi(x - wk/2))/wk
    return np.interp(c, x, f, right=0)
def R_acc(u, s0, nsg=120):
    u = np.abs(u)/np.linalg.norm(u); d = len(u)
    AQ = Asec_conv(u, [0.0])[0]; num = 0.0
    sg = (np.arange(nsg)+0.5)/nsg*s0; dsg = s0/nsg
    for i in range(d):
        up = np.delete(u, i); nu = np.linalg.norm(up)
        if nu < 1e-12 or u[i] > 1-1e-12: continue
        a = Asec_conv(up/nu, u[i]/(2*nu*sg))
        num += 2/np.sqrt(1-u[i]**2)*np.sum(sg**(d-2)*a)*dsg
    return num/(2*s0**d*AQ)
