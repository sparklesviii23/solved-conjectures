# Replay: python3 -I lc.py N J
# e_jp(n) = sum over partitions of n of e_j(parts) = [y^j q^n] prod_k 1/(1-(1+k y) q^k)
import sys
from fractions import Fraction as F
N,J=int(sys.argv[1]),int(sys.argv[2])
c=[[0]*(J+1) for _ in range(N+1)]; c[0][0]=1
for k in range(1,N+1):
    for n in range(k,N+1):
        a=c[n-k]; r=c[n]
        for j in range(J+1):
            r[j]+=a[j]
            if j+1<=J: r[j+1]+=k*a[j]
p=[c[n][0] for n in range(N+1)]
bad=[]
for j in range(1,J+1):
    for n in range(1,N):
        e=lambda m: c[m][j]
        if p[n-1]==0: continue
        A=F(e(n),p[n]); Am=F(e(n-1),p[n-1]); Ap=F(e(n+1),p[n+1])
        if A*A<Am*Ap: bad.append(('i',j,n))
        if n>=2:
            B=A/n; Bm=Am/(n-1); Bp=Ap/(n+1)
            if B*B<Bm*Bp: bad.append(('ii',j,n))
print('violations (part, j, n):',len(bad),bad[:20])
