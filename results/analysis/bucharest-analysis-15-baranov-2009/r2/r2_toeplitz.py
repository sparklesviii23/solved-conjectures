"""N7: Theta = z^N (and, by Theorem A, every Frostman shift of z^N, i.e. N simple zeros on a
circle |z| = r^(1/N)). Toeplitz matrices T = (c_{i-j}); ||T|| versus rho(T) for symbol families
whose L^infinity norm is unbounded or infinite. rho is computed on radii 1-2^-t and r=1 with
an FFT over 16N angles (a lower estimate of the sup; boundary values are limits of lambda in D)."""
import numpy as np, time
def rho_r(T):
    N = T.shape[0]; L = 16*N; best = 0.0
    radii = [0.0, 0.3, 0.6] + [1-2.0**(-t) for t in np.arange(1, np.log2(N)+5, 0.5)] + [1.0]
    for r in radii:
        w = r**np.arange(N); X = T*w[None, :]
        Y = np.fft.fft(X, n=L, axis=1)
        best = max(best, np.sqrt((abs(Y)**2).sum(0)).max()/np.linalg.norm(w))
    return best
def toep(c, N):   # c: function k -> coefficient, k in (-N, N)
    k = np.arange(-(N-1), N); ck = c(k)
    i = np.arange(N)
    return ck[(i[:, None]-i[None, :])+N-1]
fams = {
 "|k|^-0.6 (phi in L2, unbounded)": lambda k: np.where(k == 0, 0, np.abs(k+0.0)**-0.6),
 "|k|^-0.5": lambda k: np.where(k == 0, 0, np.abs(k+0.0)**-0.5),
 "i sgn(k)|k|^-0.5": lambda k: 1j*np.sign(k)*np.where(k == 0, 0, np.abs(k+0.0)**-0.5),
 "e^{i k^2/7}|k|^-0.5 (chirp)": lambda k: np.exp(1j*k**2/7.0)*np.where(k == 0, 0, np.abs(k+0.0)**-0.5),
 "1/k (Hilbert, bounded)": lambda k: np.where(k == 0, 0, 1.0/np.where(k == 0, 1, k)),
}
rng = np.random.default_rng(3)
print(f"{'family':34s} {'N':>5s} {'||T||':>9s} {'rho':>9s} {'ratio':>7s}")
t0 = time.time()
for name, c in fams.items():
    for N in (16, 64, 256, 1024):
        T = toep(c, N)
        nr = np.linalg.norm(T, 2); rr = max(rho_r(T), rho_r(T.conj().T))
        print(f"{name:34s} {N:5d} {nr:9.4f} {rr:9.4f} {nr/rr:7.4f}")
for N in (16, 64, 256, 1024):
    vals = []
    for s in range(3):
        ck = (rng.normal(size=2*N-1)+1j*rng.normal(size=2*N-1))/np.sqrt(2*N)
        T = toep(lambda k: ck[k+N-1], N)
        vals.append(np.linalg.norm(T, 2)/max(rho_r(T), rho_r(T.conj().T)))
    print(f"{'random Gaussian c_k/sqrt(2N)':34s} {N:5d} ratio max over 3 draws {max(vals):.4f}")
print(f"time {time.time()-t0:.0f}s")
