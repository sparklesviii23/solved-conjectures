# r2_topvertex.py : enumerate tiles of order r (max <= n) in ORIGINAL coordinates,
# record top vertex (max y, then max x) and its level Q; compare with the gap formula
#   T_r(Q) = sum over consecutive denominator-Q fractions of F_Q of (r+2-g)^+ ,  Q>=2;  2 tiles at (1,1).
# Replay: python -I r2_topvertex.py R N
import sys
from fractions import Fraction as F
from math import gcd
from collections import Counter
def clip(poly,a,b,c):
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
def tiles(r,n):
    res=[]
    T0=[(F(0),F(1)),(F(1),F(1)),(F(1),F(0))]
    def dfs(poly,qa,qb,ch):   # qa=q_{j-1}, qb=q_j as (cx,cy)
        if len(ch)==r: res.append((tuple(ch),poly)); return
        for k in range(1,n+1):
            # 1+qa-k qb >=0 ; (k+1)qb-1-qa >0
            p=clip(poly,qa[0]-k*qb[0],qa[1]-k*qb[1],F(1))
            if len(p)<3: continue
            p=clip(p,(k+1)*qb[0]-qa[0],(k+1)*qb[1]-qa[1],F(-1))
            if len(p)<3 or area(p)==0: continue
            dfs(p,qb,(k*qb[0]-qa[0],k*qb[1]-qa[1]),ch+[k])
    dfs(T0,(1,0),(0,1),[]); return res
def level(z):
    from math import lcm
    return lcm(z[0].denominator,z[1].denominator)
def gapformula(r,Q):
    a,b=1,Q; i=1; pos=[]
    while True:
        if b==Q: pos.append(i)
        a,b=b,((Q+a)//b)*b-a; i+=1
        if a==1 and b==Q: break
    per=i-1; pos2=pos+[pos[0]+per]
    return sum(max(0,r+2-(pos2[k+1]-pos2[k])) for k in range(len(pos)))
R=int(sys.argv[1]); N=int(sys.argv[2])
for r in range(1,R+1):
    ts=tiles(r,N); cnt=Counter(); peak={}
    for ch,p in ts:
        top=max(p,key=lambda v:(v[1],v[0])); L=level(top); cnt[L]+=1
    bad=[(Q,cnt[Q],gapformula(r,Q) if Q>1 else 2) for Q in sorted(cnt) if Q<=N//3 and cnt[Q]!=(gapformula(r,Q) if Q>1 else 2)]
    print(r,'tiles',len(ts),'levels<=%d mismatches:'%(N//3),bad[:12])
