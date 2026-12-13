from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from weights import *
from math import lcm
def affine_maps():
    for a,b,c,d in product(ix,repeat=4):
        if (a*d-b*c)%3:
            for e,f in product(ix,repeat=2):
                t=tuple(3*((a*i+b*j+e)%3)+(c*i+d*j+f)%3 for i,j in product(ix,repeat=2))
                assert sorted(t)==list(labels)
                yield t
def image(S,p):return tuple(sorted(p[i]for i in S))
def rk(L):return len(tuple(pivots(L)))
def verify_all():
    C,E,_,_=tables()
    W=calc()
    den=lcm(*(x.denominator for v in W.values()for x in v))
    z={g:tuple(int(c*den)for c in h)for g,h in W.items()}
    assert all(interval(y)[0]>0 for y in z.values())
    assert tuple(map(sum,zip(*z.values())))==(den,0,0)
    print("base weights, denominator",den)
    for r in sorted(set(z.values())):
        print(r,format(float(interval(r)[0]/den),'.12f'),[g for g,v in z.items() if v==r])
    maps=list(affine_maps());assert len(set(maps))==432
    perms={image(base,p):p for p in maps}
    assert len(perms)==72
    for k in range(1,10):
        win=fail=0;dimensions=set()
        for S in combinations(labels,k):
            J=choose(S,C)
            rows=list(equations(S,J,C))
            rank=rk(rows)
            if k<=5 or (k==6 and affine(tuple(set(labels)-set(S)))):
                assert S not in perms and rank==len(J)
                fail+=1
                continue
            if k==6:
                assert S in perms and len(J)==17
                p=perms[S]
                w={image(g,p):v for g,v in z.items()}
                assert set(w)==set(J)
                for row in rows:
                    assert tuple(map(sum,zip(*(mul(w[g],a)for g,a in zip(J,row)))))==Z
                assert rank==16
            else:
                subs=[U for U in perms if set(U)<=set(S)]
                assert all(any(set(g)<=set(U) for U in subs) for g in J)
                assert rank==3*k
            assert rk(stationarity(S,J,E))==4*k-1
            win+=1
            dimensions.add(len(J)-rank-1)
        print("size",k,"pass",win,"fail",fail,"affine dimensions",sorted(dimensions))
    print("PASS")
if __name__=="__main__":verify_all()
