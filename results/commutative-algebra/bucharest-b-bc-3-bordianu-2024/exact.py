# Exact beta^Q_k for the four modules via the single sums of B-BC-1 (1.1) and B-BC-2 Lemma 1 (valid for k <= 2m+1).
from math import comb
def gam(m,b,k):
    # [w^k] (1+w)^m R(w)^b = sum_s (-1)^s C(b+s-1,s) C(m-s,k-2s)
    if k<0: return 0
    tot=0; s=0
    while 2*s<=k and s<=m:
        tot+= (-1)**s*comb(b+s-1,s)*comb(m-s,k-2*s); s+=1
    return tot
def beta(mod,n,Q,k):
    m=n-Q; b=Q+1-k; assert k<=2*m-1
    qI=gam(m,b,k)
    q = qI if mod in ('SI','I') else qI-gam(m-2,b,k-2)
    return comb(m+k-1,k)-q if mod in ('I','J') else q
