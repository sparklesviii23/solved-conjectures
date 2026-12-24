# independent check: direct beta from alpha (dens.py ok()) for chosen n
import json,sys
from math import comb
def ok(a,q):
    c=[0]*(q+1)
    for j in range(q+1):
        if a[j]:
            m=q-j
            for i in range(m+1): c[j+i]+=a[j]*(-1)**i*comb(m,i)
    return all(x>=0 for x in c)
R={}
for l in open('./hd2000.jsonl'):
    r=json.loads(l); R[r['n']]=r
for n in map(int,sys.argv[1:]):
    indP=[comb(n-j+1,j) for j in range(n+1)]
    indC=[(n*comb(n-j,j)//(n-j) if j<n else 0) if j>0 else 1 for j in range(n+1)]
    mods={'SI':indP,'I':[comb(n,j)-indP[j] for j in range(n+1)],'SJ':indC,'J':[comb(n,j)-indC[j] for j in range(n+1)]}
    for k,a in mods.items():
        h=R[n]['h'+k]
        assert ok(a,h) and not any(ok(a,q) for q in range(h+1,n+1)), (n,k)
    print(n,'verified',[R[n]['h'+k] for k in ('I','SI','J','SJ')])
