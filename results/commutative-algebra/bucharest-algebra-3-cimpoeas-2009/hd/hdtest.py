# Exact squarefree Hilbert depth test for I_{n,d}: alpha_j = C(n,j) for j>=d, else 0.
# beta_k^q = sum_{j<=k} (-1)^{k-j} C(q-j,k-j) alpha_j ; hdepth >= q iff beta_k^q >= 0 for all 0<=k<=q.
# For each (n,d): f = floor((n-d)/(d+1)) + d. Report beta^f status, and beta^{f+1} (should fail: upper bound).
import sys
from math import comb
def ok(n,d,q):
    for k in range(q+1):
        s=0
        for j in range(d,k+1):
            s+=(-1)**(k-j)*comb(q-j,k-j)*comb(n,j)
        if s<0: return False,k,s
    return True,None,None
D=int(sys.argv[1]); N=int(sys.argv[2])
viol=0; cnt=0
for d in range(1,D+1):
    for n in range(2*d,N+1):
        f=(n-d)//(d+1)+d
        a,k,s=ok(n,d,f); b,_,_=ok(n,d,f+1)
        cnt+=1
        if not a: viol+=1; print('VIOLATION n',n,'d',d,'f',f,'k',k,'beta',s)
        if b: print('NOTE hdepth > f at n',n,'d',d)
print('pairs checked',cnt,'violations',viol,'(d<=%d, 2d<=n<=%d)'%(D,N))
