import sys
from math import comb
def alphaI(n):  # squarefree monomials of degree j in edge ideal of path P_n
    return [comb(n,j)-comb(n-j+1,j) for j in range(n+1)]
def beta(a,q,k): return sum((-1)**(k-j)*comb(q-j,k-j)*a[j] for j in range(k+1))
def hd(a,n):
    best=0
    for q in range(n+1):
        if all(beta(a,q,k)>=0 for k in range(q+1)): best=q
    return best
N=int(sys.argv[1])
for n in range(2,N+1):
    a=alphaI(n); q=-(-(2*n+1)//3)
    bs=[beta(a,q,k) for k in range(q+1)]
    mn=min(bs); argk=[k for k,b in enumerate(bs) if b==mn]
    if n<=40 or n%50==0: print(n,'q',q,'hdepth',hd(a,n) if n<=60 else '-','min beta',mn,'at k',argk[:3])
    if mn<0: print('FAIL',n); break
