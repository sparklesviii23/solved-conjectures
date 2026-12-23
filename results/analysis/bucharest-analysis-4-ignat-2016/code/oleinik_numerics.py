"""Numerical checks for the nonlocal Oleinik analysis (Ignat-Ignat, arXiv 1609.03800).

Equation (1.3): u_t = K*u - u + G*(u^2)/4 + (G*u) u/2,
K(x) = exp(-|x|)/2, G = -kappa K'  (so G(x) = (kappa/2) sgn(x) exp(-|x|)),
B = int G(z) z dz = kappa > 0, C_GK = kappa, H = kappa K, C_HK = kappa.

Periodic grid on [-L, L), FFT convolution (Riemann sum), RK4 in time.
Run:  python oleinik_numerics.py   (prints PASS/FAIL lines, writes results.json)
"""
import json
import numpy as np

L = 200.0
N = 2 ** 16
dx = 2 * L / N
x = -L + (np.arange(N) + 0.5) * dx          # x = 0 is a cell interface
xs = (np.arange(N) - N // 2) * dx            # kernel abscissae centred at 0


def kernels(kappa):
    Kx = 0.5 * np.exp(-np.abs(xs))
    Gx = 0.5 * kappa * np.sign(xs) * np.exp(-np.abs(xs))
    Kh = np.fft.fft(np.fft.ifftshift(Kx)) * dx
    Gh = np.fft.fft(np.fft.ifftshift(Gx)) * dx
    Kh /= Kh[0].real                          # exact mass one on the grid
    return Kh, Gh


def conv(fh_kernel, f):
    return np.real(np.fft.ifft(fh_kernel * np.fft.fft(f)))


def rhs(u, Kh, Gh):
    Gu = conv(Gh, u)
    return conv(Kh, u) - u + 0.25 * conv(Gh, u * u) + 0.5 * Gu * u, Gu


def run(phi, kappa, T, dt, diag, every=10):
    Kh, Gh = kernels(kappa)
    u = phi.copy()
    out = []
    nsteps = int(round(T / dt))
    for n in range(nsteps + 1):
        t = n * dt
        if n % every == 0:
            out.append(diag(t, u, Kh, Gh))
        if n == nsteps:
            break
        k1, _ = rhs(u, Kh, Gh)
        k2, _ = rhs(u + 0.5 * dt * k1, Kh, Gh)
        k3, _ = rhs(u + 0.5 * dt * k2, Kh, Gh)
        k4, _ = rhs(u + dt * k3, Kh, Gh)
        u = u + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return out


def slope_max(u):
    return np.max((np.roll(u, -1) - u) / dx)   # forward difference, located at interfaces


def psi(t, M0, kappa, mu):
    """Solution of psi' = -B psi min(psi, mu), psi(0)=M0, B=kappa."""
    B = kappa
    if M0 <= mu:
        return M0 / (1 + B * M0 * t)
    Ts = np.log(M0 / mu) / (B * mu)
    if t <= Ts:
        return M0 * np.exp(-B * mu * t)
    return mu / (1 + B * mu * (t - Ts))


results = {}

# ---------------------------------------------------------------- T1: jump persistence
kappa, m = 1.0, 0.4
phi = np.where((x > 0) & (x < 4), m, 0.0)
ramp = (x >= 4) & (x < 8)
phi[ramp] = m * 0.5 * (1 + np.cos(np.pi * (x[ramp] - 4) / 4))
i0 = np.searchsorted(x, 0.0)                  # x[i0-1] = -dx/2, x[i0] = +dx/2
J0 = phi[i0] - phi[i0 - 1]
state = {"A": 0.0, "tprev": 0.0, "aprev": None}


def diag_jump(t, u, Kh, Gh):
    Gu = conv(Gh, u)
    a = 1 - 0.5 * 0.5 * (Gu[i0] + Gu[i0 - 1])
    if state["aprev"] is not None:
        state["A"] += 0.5 * (a + state["aprev"]) * (t - state["tprev"])
    state["aprev"], state["tprev"] = a, t
    jump = u[i0] - u[i0 - 1]
    hq = np.max(np.roll(u, -int(round(1 / dx))) - u)   # sup_x u(x+1)-u(x)
    return dict(t=t, jump=jump, pred=J0 * np.exp(-state["A"]), a=a,
                sup_u=float(np.max(np.abs(u))), sup_diff_h1=float(hq),
                mass=float(np.sum(u) * dx))


o1 = run(phi, kappa, 20.0, 0.01, diag_jump, every=10)
a0 = 1 - kappa * m / 2
a1 = 1 + kappa * m / 2
relerr = max(abs(r["jump"] - r["pred"]) / r["pred"] for r in o1)
lower_ok = all(r["jump"] >= J0 * np.exp(-a1 * r["t"]) * (1 - 1e-3) for r in o1)
upper_ok = all(r["jump"] <= J0 * np.exp(-a0 * r["t"]) * (1 + 1e-3) for r in o1)
results["T1_jump"] = dict(J0=J0, rel_err_vs_formula=relerr, lower_ok=lower_ok, upper_ok=upper_ok,
                          table=[{k: round(v, 8) for k, v in r.items()} for r in o1[::10]])
print(f"T1 jump formula rel err {relerr:.2e}  bounds e^-a1t<=[u]<=e^-a0t: {lower_ok and upper_ok}")
print("   t, jump, J0 e^-A, sup_x u(x+1)-u(x):")
for r in o1[::20]:
    print(f"   {r['t']:5.1f} {r['jump']:.6e} {r['pred']:.6e} {r['sup_diff_h1']:.4e}")


# ---------------------------------------------------------------- T2/T3: Lipschitz data, Riccati
def make_diag():
    def d(t, u, Kh, Gh):
        return dict(t=t, M=float(slope_max(u)), sup_u=float(np.max(np.abs(u))))
    return d


cases = [
    ("T2_gauss_k1", 1.0, 0.4, 0.4 * np.exp(-x ** 2), 60.0),
    ("T2_gauss_k2", 2.0, 0.2, 0.2 * np.exp(-x ** 2 / 4), 60.0),
    ("T3_ramp_k1", 1.0, 0.4, None, 60.0),
    ("T3_ramp_k1_eps02", 1.0, 0.4, None, 60.0),
]
for name, kappa, m, phi, T in cases:
    if phi is None:
        eps = 0.1 if name == "T3_ramp_k1" else 0.02
        s = np.clip(x / eps, 0, 1)
        up = m * (3 * s ** 2 - 2 * s ** 3)
        down = np.where(x > 10, m * np.exp(-((x - 10) / 6) ** 2), m)
        phi = np.minimum(up, down)
    gamma = (1 - kappa * m) / kappa
    mu = (1 - 2 * kappa * m) / kappa
    out = run(phi, kappa, T, 0.02 if "eps02" not in name else 0.01, make_diag(), every=50)
    M0 = out[0]["M"]
    viol = []
    for r in out:
        bound = psi(r["t"], M0, kappa, mu) if M0 > gamma else M0 / (1 + kappa * M0 * r["t"])
        r["bound"] = bound
        if r["M"] > bound * (1 + 2e-3) + 1e-9:
            viol.append((r["t"], r["M"], bound))
    tail = out[-1]
    results[name] = dict(kappa=kappa, m=m, M0=M0, gamma=gamma, mu=mu,
                         regime="Riccati (M0<=gamma)" if M0 <= gamma else "two-phase (mu)",
                         violations=viol[:5], tM_final=tail["t"] * tail["M"], one_over_B=1 / kappa,
                         table=[{k: round(v, 8) for k, v in r.items()} for r in out[::5]])
    print(f"{name}: M0={M0:.4f} gamma={gamma:.3f} mu={mu:.3f} regime={results[name]['regime']} "
          f"violations={len(viol)}  t*M(T)={tail['t'] * tail['M']:.4f} (1/B={1 / kappa:.3f})")
    for r in out[::10]:
        print(f"   t={r['t']:6.1f} M={r['M']:.5e} bound={r['bound']:.5e} sup|u|={r['sup_u']:.4f}")

with open("results.json", "w") as f:
    json.dump(results, f, indent=1, default=float)
