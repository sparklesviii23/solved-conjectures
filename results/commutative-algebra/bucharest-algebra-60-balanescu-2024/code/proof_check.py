# Replay: python3 -I proof_check.py -- checks the identity sum_{k=1}^{n+1} e_{n+1-k} beta^d_k(h) = -e_{n+1} h(0)
# for random integer polynomials h of degree <= n, and positivity of e_0..e_{n+1} for d = 3(n+1)^2.
import random
from math import comb
def e(n,d,m): return sum(comb(n+1,i)*(-2)**i*comb(d+m-i,m-i) for i in range(min(m,n+1)+1))
def beta(h,d,k): return sum((-1)**(k-j)*comb(d-j,k-j)*h(j) for j in range(k+1))
random.seed(1)
for n in range(1,9):
    for d in [n+1, 2*n+3, 4*n+1, 3*(n+1)**2, 3*(n+1)**2+7]:
        for t in range(20):
            a=[random.randint(-50,50) for _ in range(n+1)]
            h=lambda j,a=a: sum(a[i]*j**i for i in range(n+1))
            lhs=sum(e(n,d,n+1-k)*beta(h,d,k) for k in range(1,n+2))
            assert lhs==-e(n,d,n+1)*h(0), (n,d,a)
    d=3*(n+1)**2
    assert all(e(n,d,m)>0 for m in range(n+2)), n
    first=next(D for D in range(n+1,10**4) if all(e(n,D,m)>0 for m in range(n+2)))
    print('n',n,'identity ok; e_m>0 for m<=n+1 at d=3(n+1)^2; smallest such d:',first)
print('ALL CHECKS PASSED')
