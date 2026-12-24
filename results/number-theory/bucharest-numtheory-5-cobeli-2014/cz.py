# Replay: python3 -I cz.py RMAX
# Admissible valence chains = k-strings of nonempty (positive-area) cylinder sets of the BCZ map
# T(x,y)=(y, k y - x), k=floor((1+x)/y), on the Farey triangle {0<x,y<=1, x+y>1}.
# count_r(n) = #{admissible chains of length r with max <= n};  C(r) = r n - count_r(n) for large n.
import sys
from fractions import Fraction as F
def clip(poly,a,b,c):   # keep a x + b y + c >= 0
    out=[]; m=len(poly)
    for i in range(m):
        P=poly[i]; Q=poly[(i+1)%m]
        fp=a*P[0]+b*P[1]+c; fq=a*Q[0]+b*Q[1]+c
        if fp>=0: out.append(P)
        if (fp>0 and fq<0) or (fp<0 and fq>0):
            t=fp/(fp-fq); out.append((P[0]+t*(Q[0]-P[0]),P[1]+t*(Q[1]-P[1])))
    return out
def area(p):
    return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
T0=[(F(0),F(1)),(F(1),F(1)),(F(1),F(0))]
def strip(poly,k):
    p=clip(poly,F(1),F(-k),F(1))          # 1+x-k y >= 0
    p=clip(p,F(-1),F(k+1),F(-1))          # (k+1) y - 1 - x >= 0
    return p if len(p)>=3 and area(p)>0 else None
def kmax(poly):
    ymin=min(v[1] for v in poly)
    return int(2/ymin)+1 if ymin>0 else None
def count(r,n):
    tot=0
    def dfs(poly,depth):
        nonlocal tot
        if depth==r: tot+=1; return
        ymin=min(v[1] for v in poly)
        top=n if ymin==0 else min(n,int(2/ymin)+1)
        for k in range(1,top+1):
            p=strip(poly,k)
            if p is None: continue
            dfs([(v[1],k*v[1]-v[0]) for v in p],depth+1)
    dfs(T0,0); return tot
R=int(sys.argv[1])
for r in range(1,R+1):
    vals=[]
    n=4*r+10
    while True:
        c=[count(r,m)-r*m for m in (n,n+3,n+7)]
        if c[0]==c[1]==c[2]: break
        n*=2
    print(r,c[0],'(n=%d)'%n,flush=True)
