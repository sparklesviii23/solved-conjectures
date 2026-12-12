"""Independent finite-field check of the spectral transformation for every terminal."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as r
from angles import p,inv,vector,overlap
from itertools import product
from math import prod
def check(data):
    u=r.Q(*data['cap'])
    den=u.denominator
    e=(3,2,1)
    assert r.sortings(e)==(e,[(0,1,2)]) or list(r.sortings(e)[1])==[(0,1,2)]
    n=0
    for t in (0,1,2):
        v=[vector(a) for a in ((-3,1,0,1,4),(1,2,-2,3,t),(3,2,-5,t,-3))]
        if t==2:v[1]=v[0]
        G=[[overlap(a,b) for b in v] for a in v]
        for j in range(3):
            y=vector((1,2,t,1,-1))
            z=[[(a-overlap(v[j],y)*b)%p for a,b in zip(y[0],v[j][0])],
               [(a-overlap(y,v[j])*b)%p for a,b in zip(y[1],v[j][1])]]
            assert overlap(v[j],z)==overlap(z,v[j])==0
            s=overlap(z,z)
            def value(a,b,x):
                return ((s if a<0 else overlap(z,v[a])*overlap(v[b],z))*prod(G[h//4][h%4] for h in x))%p
            for a,b in [(-1,-1)]+list(product(range(3),repeat=2)):
                x=(1,6,8) if a<0 or a==b else (4*a+b,)
                W=r.Proof(data)
                W.test(e,'S',j,0,(a,b,x),den,spectral=True)
                M=W.C[e][j]
                total=sum(c*value(*m) for m,c in M.items())
                tr=2 if a<0 else G[b][a]-G[b][j]*G[j][a]
                expected=u.numerator*s*tr*prod(G[h//4][h%4] for h in x)-den*value(a,b,x)
                assert (total-expected)%p==0
                n+=1
    print(n,"checks, cap",u)
    print("PASS")
if __name__=="__main__":check(r.read(sys.argv[1]))
