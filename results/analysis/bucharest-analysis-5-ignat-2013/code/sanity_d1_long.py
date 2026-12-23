"""Long-time companion of sanity_d1.py: linear problem and q = 3 up to t = 8000.
Heat prediction for the peak: m/sqrt(4 pi A t), A = (1/2) int x^2 J = 0.1."""

import numpy as np

L, dx = 1000.0, 0.1
n = int(L / dx)
x = (np.arange(n) - n // 2) * dx


def cell_avg(F):  # F = antiderivative; kernel value per cell centred at x
    return (F(x + dx / 2) - F(x - dx / 2)) / dx


def FJ(s):  # antiderivative of |s|^{-1/2}/4 on [-1,1]
    s = np.clip(s, -1, 1)
    return np.sign(s) * np.sqrt(np.abs(s)) / 2


def FG(s):
    return np.clip(s, 0, 2) / 2


J = cell_avg(FJ)
G = cell_avg(FG)
J /= J.sum() * dx
G /= G.sum() * dx
Jh = np.fft.fft(np.fft.ifftshift(J)) * dx
Gh = np.fft.fft(np.fft.ifftshift(G)) * dx


def conv(kh, v):
    return np.real(np.fft.ifft(kh * np.fft.fft(v)))


def rhs(u, q):
    f = np.abs(u) ** (q - 1) * u
    return conv(Jh, u) - u + conv(Gh, f) - f


x0 = -300.0  # start left: G transports mass to the right
phi = 5.0 * (np.abs(x - x0) <= 1) + 20.0 * (np.abs(x - x0 - 3) <= 0.1) - 3.0 * (np.abs(x - x0 + 4) <= 0.5)


def run(q, lin, T_end, cps):
    u, t, out, ci = phi.copy(), 0.0, [], 0
    while ci < len(cps):
        if t >= cps[ci] - 1e-9:
            M = np.abs(u).max(); out.append((cps[ci], M, M*np.sqrt(1+t))); ci += 1; continue
        M = np.abs(u).max()
        dt = min(0.2, 1.0/(1.0 + q*M**(q-1)))
        dt = min(dt, cps[ci]-t)
        F = (lambda v: conv(Jh, v) - v) if lin else (lambda v: rhs(v, q))
        k1=F(u); k2=F(u+dt/2*k1); k3=F(u+dt/2*k2); k4=F(u+dt*k3)
        u = u + dt/6*(k1+2*k2+2*k3+k4); t += dt
    return out
m = phi.sum()*dx
print("heat prediction for (1+t)^{1/2}||u||_inf:", m/np.sqrt(4*np.pi*0.1))
cps=[100,1000,2000,4000,8000]
for lab,q,lin in (("linear",1.0,True),("q=3",3.0,False)):
    print(lab)
    for r in run(q,lin,8000,cps): print("  t=%5g  ||u||_inf=%.4e  (1+t)^{1/2}||u||_inf=%.4f"%r)
