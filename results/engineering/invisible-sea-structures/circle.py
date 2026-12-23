"""Submerged circular cylinder in deep water, two independent methods. Unit: depth s of the centre = 1. T = transmission coefficient (R = 0).
multipole: Ursell's expansion in mpmath. bem: boundary integral equation with the deep-water Green function."""
import numpy as np, mpmath as mp
from scipy.special import expi
def multipole(K, a, N=None, dps=40):
    """K = K s, a = a/s"""
    mp.mp.dps = dps; N = N or int(14+14/np.arccosh(1/a)); c = 2*mp.mpf(K); Ka = mp.mpf(K)*mp.mpf(a)
    J = [-mp.exp(-c)*mp.ei(c)+1j*mp.pi*mp.exp(-c)]
    for q in range(1, 2*N+1): J.append(J[-1]+mp.factorial(q-1)/c**q)
    I = lambda p: mp.factorial(p-1)/c**p+2*J[p-1]
    A = mp.matrix(N, N); b = mp.matrix(N, 1)
    for m in range(1, N+1):
        b[m-1] = mp.exp(-c/2)*(-Ka)**m/mp.factorial(m)
        for n in range(1, N+1): A[m-1, n-1] = (1 if m == n else 0)-(-Ka)**(m+n)/(mp.factorial(n-1)*mp.factorial(m))*I(m+n)
    al = mp.lu_solve(A, b); return complex(1+4j*mp.pi*mp.exp(-c/2)*sum(al[n-1]*(-Ka)**n/mp.factorial(n-1) for n in range(1, N+1)))
def bem(K, a, N=None):
    """returns R, T for the incident wave exp(iKx+Kz); G = ln(r/r1) - 2 int cos(kX) e^{kY}/(k-K) dk, path below the pole"""
    be = np.arccosh(1/a); N = N or int(60+45/be); ph = 2*np.pi*(np.arange(N)+.5)/N; ka = np.tanh(be/2)          # nodes are dense near the top, where the gap is small
    th = 2*np.arctan2(ka*np.sin(ph/2), np.cos(ph/2)); ds = a*ka/(np.cos(ph/2)**2+(ka*np.sin(ph/2))**2)*2*np.pi/N; x, z = a*np.sin(th), -1+a*np.cos(th); nx, nz = np.sin(th), np.cos(th)
    X = x[:, None]-x[None, :]; Y = z[:, None]+z[None, :]; D = np.full((N, N), 1/(2*a))                          # d/dn_Q ln|P-Q| on a circle
    r2 = X**2+Y**2; DX = -nx[None, :]; DY = nz[None, :]                                                          # X, Y change with the source point Q
    D = D-(X*DX+Y*DY)/r2; q = Y+1j*abs(X); sg = np.where(X >= 0, 1., -1.)
    e = np.exp(K*q); F = -K*e*expi(-K*q)-1/q                                                                     # derivative of the principal value
    pv = F.real*DY-F.imag*sg*DX; ex = np.exp(K*Y); pole = 1j*np.pi*K*ex*(np.cos(K*X)*DY-np.sin(K*X)*DX); D = D-2*(pv+pole)
    U = np.exp(K*z+1j*K*x); u = np.linalg.solve(.5*np.eye(N)+D*ds[None, :]/(2*np.pi), U)
    out = []
    for s in (-1, 1):                                                                                          # far field exp(-+ iKx)
        E = np.exp(K*z-1j*s*K*x); out.append(1j*(u*(K*nz-1j*s*K*nx)*E*ds).sum())
    return out[0], 1+out[1]
if __name__ == '__main__':
    for K, a in ((.855, 1/1.5), (2.07, 1/1.5), (3., .95), (2., .99)): print(K, a, 'multipole', multipole(K, a), 'bem', *bem(K, a))
