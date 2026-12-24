import sys
from math import comb
def hdepth(n,d):
    al=[comb(n,j) if j>=d else 0 for j in range(n+1)]
    best=0
    for q in range(0,n+1):
        if all(sum((-1)**(k-j)*comb(q-j,k-j)*al[j] for j in range(k+1))>=0 for k in range(q+1)): best=q
    return best
N=int(sys.argv[1]); bad=0
for d in range(1,N//2+1):
    for n in range(2*d,N+1):
        f=(n-d)//(d+1)+d; h=hdepth(n,d)
        if h<f: bad+=1; print('hdepth < formula: n',n,'d',d,'hdepth',h,'formula',f)
print('checked up to n =',N,'violations',bad)
