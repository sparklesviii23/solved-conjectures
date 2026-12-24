# Sanity check (not part of the proof): exact gamma_k = [t^k] p(t) versus the local saddle formula 2 Re Z_k of
# proof_H.md Lemma 5, for the path and the cycle at q = round(c0 n + c1), k near kappa* n.
# Replay: python3 local_check.py [n]
import sys
from math import comb
from fractions import Fraction
import mpmath as mp
from tlib import Lam, AI, csqrt
mp.mp.dps = 40
n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
c0 = mp.mpf('0.784240817821717608645460823553078613436'); ks = mp.mpf('0.2395542041624290556695682693278184280622')
def C(a,b): return comb(a,b) if 0<=b<=a else 0
def gam(ind, q, k): return sum(ind[j]*(-1)**(k-j)*C(q-j,k-j) for j in range(0, k+1))
ind_I = [C(n-j+1,j) for j in range(n+1)]
ind_J = [1]+[n*C(n-j,j)//(n-j) for j in range(1,n)]+[0]
def Fp(t, c):
    s = csqrt((1-t)*(1+3*t), mp); L = ((1-t)+s)/2
    sp = (1-3*t)/s; spp = (-3*s*s-(1-3*t)**2)/s**3
    Lp = (-1+sp)/2; Lpp = spp/2
    return Lp/L + t*Lpp/L - t*(Lp/L)**2 + (1-c)/(1-t)**2
for name, ind, c1, A in (('I', ind_I, mp.mpf('-0.9413065'), lambda t: AI(t, mp)), ('J', ind_J, mp.mpf('-1.0959343'), lambda t: 1)):
    q = int(mp.nint(c0*n + c1)); m = n-q
    print(name, 'n', n, 'q', q, ' x = q - c0 n =', mp.nstr(q-c0*n, 6))
    for k in range(int(ks*n)-3, int(ks*n)+4):
        c, kap = mp.mpf(q)/n, mp.mpf(k)/n
        F = lambda t: t*((Lam(t, mp)-1)*0 + 0) if False else None
        tc = mp.findroot(lambda t: ((lambda s: t*(-1+(1-3*t)/s)/2/(((1-t)+s)/2))(csqrt((1-t)*(1+3*t), mp)) + (1-c)*t/(1-t) - kap), mp.mpc('-0.058','0.523'))
        phi = mp.log(Lam(tc, mp)) - (1-c)*mp.log(1-tc) - kap*mp.log(tc)
        Z = mp.exp(n*phi)*A(tc)*mp.sqrt(2*mp.pi/(n*tc*Fp(tc, c)))/(2*mp.pi)
        g = gam(ind, q, k); Ck = C(m+k-1, k)
        print('  k=%d  gamma/C = %s   2ReZ/C = %s   (C-gamma sign %+d)' % (k, mp.nstr(mp.mpf(g)/Ck, 8), mp.nstr(2*mp.re(Z)/Ck, 8), 1 if Ck-g >= 0 else -1))
