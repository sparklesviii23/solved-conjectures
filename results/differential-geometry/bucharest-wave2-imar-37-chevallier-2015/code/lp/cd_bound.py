# Certificate for c_d > sqrt(2), d >= 11, where c_d = |S^{d-2}| / int_{S^{d-1}} rho_Q,  Q=[-1/2,1/2]^d.
# (a) direct value of c_d by 1-D quadrature (E[1/M] form) for 11 <= d <= 60;
# (b) monotone lower bound  B_d = sqrt(2d-3) / sqrt(pi d E[M_d^{-2}])  (Cauchy-Schwarz + Gautschi), M_d = max_i |G_i|;
#     B_d is increasing in d, so B_{d0} > sqrt 2 settles all d >= d0.
import numpy as np
from scipy import integrate, stats, special
def EMinv(d, p):
    # E[M^{-p}] = int_0^inf p s^{-p-1} P(M<=s) ds
    F = lambda s: (2*stats.norm.cdf(s)-1)**d
    v1, e1 = integrate.quad(lambda s: p*s**(-p-1)*F(s), 0, 1, limit=500, epsabs=1e-13)
    v2, e2 = integrate.quad(lambda s: p*s**(-p-1)*F(s), 1, 60, limit=500, epsabs=1e-13)
    return v1+v2+60.0**(-p), e1+e2   # tail int_60^inf p s^{-p-1} ds (F=1 there to 1e-700)
for d in list(range(10, 31))+[40, 60, 100]:
    # E[|G|/M]: E[1/M] with |G| ... use exact: int_S ||th||_inf^{-1} = (2pi)^{d/2} E[1/M] / (2^{(d-3)/2} Gamma((d-1)/2))
    E1, err = EMinv(d, 1)
    I = (2*np.pi)**(d/2)*E1/(2**((d-3)/2)*special.gamma((d-1)/2))
    Sd2 = 2*np.pi**((d-1)/2)/special.gamma((d-1)/2)
    cd = Sd2/(I/2)
    E2, _ = EMinv(d, 2)
    Bd = np.sqrt(2*d-3)/np.sqrt(np.pi*d*E2)
    print(f'd={d:3d} c_d={cd:.5f} (quad err {err:.1e})  B_d={Bd:.4f}  c_d>sqrt2:{cd>2**.5}  B_d>sqrt2:{Bd>2**.5}')
