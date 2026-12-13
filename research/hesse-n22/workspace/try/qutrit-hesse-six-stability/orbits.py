from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spectrum import *
def orbits():
    sets=list(distributions()[0]);idx={t:i for i,t in enumerate(sets)}
    perm=[[idx[image(s,p)] for s in sets]for p in affine_maps()]
    U=set(combinations_with_replacement(range(72),2))
    seq=[]
    while U:
        i,j=min(U)
        M={tuple(sorted((p[i],p[j])))for p in perm}
        assert M<=U;U-=M
        col=sorted(M|{(j,i)for i,j in M})
        k=len(col)//72
        assert all(sum(a==i for a,b in col)==k for i in range(72))
        seq.append((k,col))
    return seq
from itertools import combinations_with_replacement
if __name__=="__main__":
    N,L=gradients()
    for i,(k,M)in enumerate(orbits()):
        vals=set(N[a][b]for a,b in M)
        assert len(vals)==1
        print(i,k,float(interval(next(iter(vals)))[0]/interval(L)[1]))
