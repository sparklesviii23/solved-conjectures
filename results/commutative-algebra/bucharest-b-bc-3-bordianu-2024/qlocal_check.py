# Sanity check (not part of the proof): exact quotient coefficients gamma_k = beta^q_k(S/X_n) versus the
# two-saddle formula M_k + 2 Re Z_k of proof_quot.md Lemma Q5, at q = round(c0 n + c1), k near kappa* n.
# Replay: python3 qlocal_check.py [n]
import sys
from math import comb
import mpmath as mp
from qlib import *
mp.mp.dps = 40
n = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
c0 = (mp.mpf(QC0[0])+mp.mpf(QC0[1]))/2; ks = (mp.mpf(QKS[0])+mp.mpf(QKS[1]))/2
def C(a,b): return comb(a,b) if 0<=b<=a else 0
ind = {'SI': [C(n-j+1,j) for j in range(n+1)], 'SJ': [1]+[n*C(n-j,j)//(n-j) for j in range(1,n)]+[0]}
for name, c1, A in (('SI', mp.mpf('-0.636495'), lambda t: AI(t, mp)), ('SJ', mp.mpf('-0.994854'), lambda t: 1)):
    q = int(mp.nint(c0*n + c1)); print(name, 'n', n, 'q', q, 'x =', mp.nstr(q-c0*n, 5))
    for k in range(int(ks*n)-4, int(ks*n)+5):
        c, kap = mp.mpf(q)/n, mp.mpf(k)/n
        tr = mp.re(t_real(c, kap)); tc = t_cplx(c, kap)
        def term(t): return mp.exp(n*(mp.log(Lam(t, mp))-(1-c)*mp.log(1-t)-kap*mp.log(t)))*A(t)*mp.sqrt(2*mp.pi/(n*t*Fp(t, c, mp)))/(2*mp.pi)
        Mk = mp.re(term(mp.mpc(tr, 0))); Z = term(tc)
        g = sum(ind[name][j]*(-1)**(k-j)*C(q-j,k-j) for j in range(k+1))
        print('  k=%d  gamma/M = %s   1+2ReZ/M = %s' % (k, mp.nstr(g/Mk, 7), mp.nstr(1+2*mp.re(Z)/Mk, 7)))
