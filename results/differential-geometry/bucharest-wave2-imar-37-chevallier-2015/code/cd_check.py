# Independent check of c_d = |S^{d-2}| / ∫_{S^{d-1}} ρ_Q, Q = [-1/2,1/2]^d, ρ_Q(u) = 1/(2 max|u_i|).
# For f homogeneous of degree -1: ∫_{R^d} f e^{-|x|^2/2} dx = 2^{(d-3)/2} Γ((d-1)/2) ∫_S f dσ,
# and ∫_{R^d} e^{-|x|^2/2}/max|x_i| dx = (2π)^{d/2} E[1/M], M = max of d iid |N(0,1)|.
from mpmath import mp, mpf, quad, erf, sqrt, exp, pi, gamma, inf
mp.dps = 30
def c(d):
    F = lambda m: erf(m/sqrt(2)); f = lambda m: sqrt(2/pi)*exp(-m*m/2)
    EinvM = quad(lambda m: (1/m)*d*F(m)**(d-1)*f(m), [0, 1, 3, 8, inf])
    intS_f = (2*pi)**(mpf(d)/2)*EinvM / (2**(mpf(d-3)/2)*gamma(mpf(d-1)/2))   # ∫_S 1/max|u_i|
    intS_rho = intS_f/2
    Sd2 = 2*pi**(mpf(d-1)/2)/gamma(mpf(d-1)/2)
    return Sd2/intS_rho
for d in range(3, 17): v = c(d); print(d, mp.nstr(v, 12), 'YES > sqrt2' if v > sqrt(2) else 'no')
