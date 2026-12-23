"""Sanity check (d = 1) for the L^infinity decay of
    u_t = J*u - u + G*(|u|^{q-1}u) - |u|^{q-1}u.
J(x) = |x|^{-1/2}/4 on [-1,1]  (unbounded, symmetric, positive near 0, mass 1),
G = 1/2 on [0,2]               (non-symmetric, mean B = 1, mass 1).
Periodic grid, cell-averaged kernels, FFT convolution, RK4.
Prints sup_x |u| * (1+t)^{1/2}, ||u||_1, and ||u||_inf for q in {1.5, 2, 3}.
"""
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

for q in (1.5, 2.0, 3.0):
    u, t = phi.copy(), 0.0
    checkpoints = [0, 1, 5, 20, 100, 300, 1000, 2000]
    out = []
    ci = 0
    while ci < len(checkpoints):
        if t >= checkpoints[ci] - 1e-9:
            M = np.abs(u).max()
            out.append((checkpoints[ci], M, M * np.sqrt(1 + t), np.abs(u).sum() * dx, u.sum() * dx))
            ci += 1
            continue
        M = np.abs(u).max()
        dt = min(0.1, 1.0 / (1.0 + q * M ** (q - 1)))  # RK4 stability margin
        dt = min(dt, checkpoints[ci] - t)
        k1 = rhs(u, q); k2 = rhs(u + dt / 2 * k1, q)
        k3 = rhs(u + dt / 2 * k2, q); k4 = rhs(u + dt * k3, q)
        u = u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += dt
    # how much of the mass sits near the periodic edge (should be ~0)
    edge = np.abs(u[(np.abs(x) > L / 2 - 50)]).sum() * dx
    cm = (x * np.abs(u)).sum() / np.abs(u).sum()
    print(f"q = {q}:  (edge mass at t=2000: {edge:.2e}; centre of |u| at {cm:.1f})")
    print("   t      ||u||_inf   (1+t)^{1/2}||u||_inf   ||u||_1     int u")
    for row in out:
        print("  %5g  %11.4e  %12.4f        %9.5f  %9.5f" % row)
