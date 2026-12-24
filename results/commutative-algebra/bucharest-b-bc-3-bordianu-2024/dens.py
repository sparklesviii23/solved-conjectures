# hdepth of I_n (path), J_n (cycle) and quotients via alpha_j; densities of equality (Conjecture 3.17 of arXiv:2411.10844).
import sys
from math import comb
def ok(a,q):
    c=[0]*(q+1)
    for j in range(q+1):
        if a[j]:
            m=q-j
            for i in range(m+1): c[j+i]+=a[j]*(-1)**i*comb(m,i)
    return all(x>=0 for x in c)
def hd(a,start):
    q=min(len(a)-1,start)
    while q>0 and not ok(a,q): q-=1
    return q
M=int(sys.argv[1]); P=[0,0,0,0]; e1=e2=0; out=[]
for n in range(3,M+1):
    indP=[comb(n-j+1,j) for j in range(n+1)]                      # independent j-sets of path P_n
    indC=[(n*comb(n-j,j)//(n-j) if j<n else 0) if j>0 else 1 for j in range(n+1)]
    SI=indP; I=[comb(n,j)-indP[j] for j in range(n+1)]
    SJ=indC; J=[comb(n,j)-indC[j] for j in range(n+1)]
    h=[hd(SI,P[0]+3),hd(I,P[1]+3),hd(SJ,P[2]+3),hd(J,P[3]+3)]; P=h
    e1+=h[0]==h[2]; e2+=h[1]==h[3]
    out.append((n,h[0]-h[2],h[1]-h[3]))
    if n%100==0: print(n,'quot equal frac %.4f'%(e1/(n-2)),'ideal equal frac %.4f'%(e2/(n-2)),flush=True)
import json; json.dump(out,open('diffs.json','w'))
