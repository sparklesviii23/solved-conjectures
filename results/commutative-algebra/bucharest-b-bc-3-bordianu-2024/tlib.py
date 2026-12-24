# Shared t-plane functions for proof_H.md (ideals of paths/cycles).
#   p_n(t) t^{-k} = exp(n phi(t; c, kappa)) * A_X(t) * (1 - rho^{n+2})   (path),   (1 + rho^n)   (cycle),  A_J = 1,
#   phi = log Lam(t) - (1-c) log(1-t) - kappa log t,  Lam = ((1-t) + sqrt((1-t)(1+3t)))/2,  rho = Lam_-/Lam.
import mpmath as mp
from mpmath import iv
def csqrt(z, M):
    # principal square root, works for mp.mpc and iv.mpc (needs Im z of definite sign or Re z > 0 for iv)
    if M is mp: return mp.sqrt(z)
    a = abs(z); re = z.real; im = z.imag
    x = iv.sqrt((a + re)/2)
    y2 = (a - re)/2
    y2 = iv.mpf([max(mp.mpf(0), y2.a), y2.b]) if y2.a < 0 else y2
    y = iv.sqrt(y2)
    if im.a >= 0: return iv.mpc(x, y)
    if im.b <= 0: return iv.mpc(x, -y)
    raise ValueError('csqrt: Im sign undetermined')
def Lam(t, M):  return ((1-t) + csqrt((1-t)*(1+3*t), M))/2
def Lamm(t, M): return ((1-t) - csqrt((1-t)*(1+3*t), M))/2
def T0(t, M):
    s = csqrt((1-t)*(1+3*t), M)
    dL = (-1 + (2-6*t)/(2*s))/2
    return t*dL/Lam(t, M)
def T1(t, M): return t/(1-t)
def AI(t, M):  # prefactor for the path: Lam^2 / ((1-t) sqrt((1-t)(1+3t)))
    return Lam(t, M)**2/((1-t)*csqrt((1-t)*(1+3*t), M))
def h0(c, k, M):
    mu = 1-c; return (mu+k)*M.log(mu+k) - mu*M.log(mu) - k*M.log(k)
def rephi(t, c, k, M):
    return M.log(abs(Lam(t, M))) - (1-c)*M.log(abs(1-t)) - k*M.log(abs(t))
def tphip(t, c, k, M):  # t phi'(t)
    return T0(t, M) + (1-c)*T1(t, M) - k
