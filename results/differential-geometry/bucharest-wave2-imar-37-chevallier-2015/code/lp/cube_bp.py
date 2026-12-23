# First-order test: K = unit cube [-1/2,1/2]^d, perturbation q = const (radial increment h ~ rho^{2-d}).
# Counterexample (near alpha=1/2) exists if max_u A_Q(u) = sqrt(2) < c_d := |S^{d-2}| |Q| / int_S rho_Q.
import numpy as np
from scipy import integrate, special, stats
for d in range(2, 16):
    # E[1/max|G_i|]
    F = lambda s: (2*stats.norm.cdf(s)-1)**d
    f = lambda s: d*(2*stats.norm.cdf(s)-1)**(d-1)*2*stats.norm.pdf(s)
    E, _ = integrate.quad(lambda s: f(s)/s, 0, 40, limit=400)
    # int_S ||th||_inf^{-1} dth = (2pi)^{d/2} E / int_0^inf r^{d-2} e^{-r^2/2} dr
    rad = 2**((d-3)/2)*special.gamma((d-1)/2)
    I = (2*np.pi)**(d/2)*E/rad
    intrho = I/2              # rho_Q = 1/(2||th||_inf)
    Sd2 = 2*np.pi**((d-1)/2)/special.gamma((d-1)/2)
    cd = Sd2/intrho
    print(d, f'c_d={cd:.4f}  sqrt2={2**0.5:.4f}  ok_counterexample={cd>2**0.5}')
