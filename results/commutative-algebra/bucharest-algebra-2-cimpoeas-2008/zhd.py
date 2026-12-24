# Z-graded Hilbert depth of m^k in K[x1..xn] via Uliczka: hdepth>=d iff (1-t)^d H(t) has nonneg coefficients.
# H(t)=sum_{j>=k} C(n-1+j,n-1) t^j ; (1-t)^d H = sum_j c_j t^j, eventually polynomial; check up to large degree.
import sys
from math import comb
def zh(n,k,D=None):
    D=D or (k+3*n+20)
    best=0
    for d in range(0,n+1):
        ok=True
        for j in range(k,D):
            c=sum((-1)**i*comb(d,i)*comb(n-1+j-i,n-1) for i in range(0,min(d,j-k)+1))
            if c<0: ok=False;break
        if ok: best=d
    return best
for n in range(2,int(sys.argv[1])+1):
    print(n,[ (zh(n,k), -(-n//(k+1))) for k in range(1,6)])
