# Exact checks of the t-form used in proof_H.md (ideals of paths and cycles).
#  (1) beta^q_k(I_n) = C(m+k-1,k) - [t^k] p_n(t),  p_n(t) = (1-t)^q I(P_n; t/(1-t))   (n/2 <= q <= n-1, k <= q)
#  (2) the same for the cycle with I(C_n; u)
#  (3) gamma^J(m,b,k) = gamma(m,b,k) - gamma(m-2,b,k-2) with gamma(m,b,k) = sum_s (-1)^s C(b+s-1,s) C(m-s,k-2s) (k <= 2m+1; for the cycle k <= 2m-1)
#  (4) real-rootedness: I(P_n;u) = prod_{l=1}^{floor((n+1)/2)} (1 + 4 cos^2(l pi/(n+2)) u),
#      I(C_n;u) = prod_{l=1}^{floor(n/2)} (1 + 4 cos^2((2l-1) pi/(2n)) u)   (numerically, 40 digits)
# Replay: python3 tform_check.py [NMAX]   (needs mpmath only for (4))
import sys
from math import comb
from fractions import Fraction
def C(a,b): return comb(a,b) if 0<=b<=a else 0
NMAX = int(sys.argv[1]) if len(sys.argv)>1 else 30
def ind_path(n): return [C(n-j+1,j) for j in range(n+1)]
def ind_cyc(n):  return [1]+[Fraction(n,n-j)*C(n-j,j) if j<n else 0 for j in range(1,n+1)]
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pform(ind,q):
    # (1-t)^q * sum_j i_j (t/(1-t))^j = sum_j i_j t^j (1-t)^(q-j)   (q >= deg)
    out=[0]*(q+1)
    for j,ij in enumerate(ind):
        if ij==0: continue
        assert j<=q
        for i in range(q-j+1): out[j+i]+=ij*(-1)**i*C(q-j,i)
    return out
def gam(m,b,k): return sum((-1)**s*C(b+s-1,s)*C(m-s,k-2*s) for s in range(0,k//2+1))
bad=0
for n in range(3,NMAX+1):
    for name,ind in (('I',ind_path(n)),('J',ind_cyc(n))):
        ind=[int(x) for x in ind]
        alpha=[C(n,j)-ind[j] for j in range(n+1)]
        deg=max(j for j in range(n+1) if ind[j])
        for q in range((n+1)//2,n):
            if q<deg: continue
            p=pform(ind,q); m=n-q
            for k in range(q+1):
                beta=sum((-1)**(k-j)*C(q-j,k-j)*alpha[j] for j in range(k+1))
                if beta!=C(m+k-1,k)-p[k]: bad+=1; print('t-form mismatch',name,n,q,k)
                b=q+1-k
                if (k<=2*m+1 if name=="I" else k<=2*m-1) and m>=2:
                    g=gam(m,b,k) if name=='I' else gam(m,b,k)-(gam(m-2,b,k-2) if k>=2 else 0)
                    if g!=p[k]: bad+=1; print('single-sum mismatch',name,n,q,k)
print('tform_check (1)-(3): n <= %d, mismatches = %d'%(NMAX,bad))
try:
    import mpmath as mp
    mp.mp.dps=40; worst=0
    for n in range(3,41):
        for name,ind,roots in (('I',ind_path(n),[4*mp.cos(l*mp.pi/(n+2))**2 for l in range(1,(n+1)//2+1)]),
                               ('J',ind_cyc(n),[4*mp.cos((2*l-1)*mp.pi/(2*n))**2 for l in range(1,n//2+1)])):
            pr=[mp.mpf(1)]
            for a in roots: pr=polymul(pr,[mp.mpf(1),a])
            ind=[mp.mpf(int(x)) for x in ind]
            for j in range(n+1):
                v=pr[j] if j<len(pr) else 0
                worst=max(worst,abs(v-ind[j])/max(1,abs(ind[j])))
    print('(4) product formulas: max relative error %s (n <= 40)'%mp.nstr(worst,3)); assert worst<1e-30
except ImportError:
    print('(4) skipped (no mpmath)')
sys.exit(1 if bad else 0)
