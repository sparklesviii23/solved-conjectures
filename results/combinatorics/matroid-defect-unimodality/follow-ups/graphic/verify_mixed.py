from replay import exact_graph, C
from itertools import combinations as comb
from math import prod
from collections import Counter
import subprocess as sp
def contracted(core,F,n):
    par=list(range(n))
    for a,b in F:
        x,y=par[a],par[b]
        if x==y:return None
        par=[y if i==x else i for i in par]
    V={x:i for i,x in enumerate(sorted(set(par)))}
    return len(V),sorted({tuple(sorted([V[par[a]],V[par[b]]])) for a,b in core if par[a]!=par[b]})
def replay(core,leaves):
    n=max(max(e) for e in core)+1
    s=sum(leaves.values());r=n+s-1
    hyp=[0]*(r+1);E=list(core);m=n
    for (a,b),sz in leaves.items():
        for j in range(sz):
            E+=[(a,m),(b,m)];m+=1
    for j in range(len(leaves)+1):
        for F in comb(list(leaves),j):
            Cj=contracted(core,F,n)
            if Cj is None:continue
            R=exact_graph(*Cj);mult=prod(leaves[e] for e in F)
            for a,x in enumerate(R):
                for b in range(s-j+1):
                    hyp[j+a+b]+=mult*x*C(s-j,b)
    actual=exact_graph(m,E); assert hyp==actual
    # exact weighted replay (flat lowering images over the rationals)
    cols=[((1<<i)^(1<<j))%(1<<r) for i,j in E]
    res=sp.check_output(['./matroid02/search','2',str(r),str(len(cols)),'1','1',','.join(map(str,cols)),'exact'],text=True).strip()
    assert 'classic='+','.join(map(str,hyp))+' ' in res
    print(leaves,res,flush=True)
K=list(comb(range(4),2));diamond=[e for e in K if e!=(2,3)];tri=list(comb(range(3),2))
for core,f in [(tri,{e:1 for e in tri}),(tri,{(0,1):2,(1,2):1,(0,2):1}),(K,{(0,1):1,(1,2):1}),(K,{(0,1):1,(2,3):1}),(K,{(0,1):1,(0,2):1,(1,2):1}),(diamond,{e:1 for e in [(0,1),(0,2),(1,3)]}),(K,{(0,1):2,(1,3):1})]:
    replay(core,f)
