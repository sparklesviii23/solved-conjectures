"""Verify loss of both weighted averages for every admissible conditioning witness."""
import sys,zipfile,tempfile,subprocess
from pathlib import Path
# In isolated mode a script's parent is absent from sys.path.
if not __package__:sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify import F,I,real,ctr,scale,form,root,prod,adj,sub,add,pd,norm,cols,sandwich
from itertools import permutations,combinations
from functools import lru_cache
import json,copy
grid=10**10
def unpack(z):return scale(real(*z),F(1,grid))
def column(a,b):return real([[F(i)] for i in a],[[F(i)] for i in b])
def check(d):
    r=[column(a,b) for a,b in zip(*d['r'])]
    P=[scale(form(z),1/ctr(form(z))) for z in r];Q=[sub(I,p) for p in P]
    units=[scale(z,1/root(ctr(form(z)))) for z in r]
    Y=[sandwich(q,unpack(y)) for q,y in zip(Q,d['cost'])]
    assert all(pd(add(p,y)) for p,y in zip(P,Y))
    w=d['w'];m=F(d['m'],grid);S=scale(I,0)
    assert m>0 and min(w)>=0 and sum(w)>0
    for p,x in zip(P,w):S=add(S,scale(p,F(x,sum(w))))
    assert pd(sub(S,scale(I,m))) and pd(sub(scale(I,2*m),S))
    s=list(map(ctr,Y))
    for i,j in permutations(range(7),2):
        assert pd(sub(scale(I,(10*s[i]-s[j])/12-F(1,200000)),sub(Y[i],Y[j])))
    @lru_cache(None)
    def overlaps(a,b):
        col=column(a,b);p=scale(form(col),1/ctr(form(col)))
        return [ctr(prod(q,p)) for q in P]
    box=[[F(x,100000) for x in pair] for pair in d['box']]
    for i,pair in enumerate(d['cuts']):
        for sign,terms in zip((1,-1),pair):
            coeff=[F(sign*(i==j)) for j in range(7)]
            for (ar,ai),(br,bi),mult in terms:
                assert mult>=0
                vals=zip(overlaps(tuple(ar),tuple(ai)),overlaps(tuple(br),tuple(bi)))
                coeff=[a+F(mult,grid)*(u-2*v) for a,(u,v) in zip(coeff,vals)]
            assert min(coeff)>=(box[i][0] if sign==1 else -box[i][1])
    gap=[0,0]
    for k,t in enumerate(combinations(range(7),3)):
        i,j,l=t;st=sum(s[j] for j in t);D=1-sum(ctr(prod(P[a],P[b])) for a,b in combinations(t,2))+2*ctr(prod(P[i],prod(P[j],P[l])))
        assert D>0
        A=[list(row) for row in zip(*[adj(units[i])[u] for u in (0,1) for i in t])]
        B=unpack(d['bases'][k]);H=prod(adj(B),A);H=scale(add(H,adj(H)),F(1,2))
        h=F(1,10000);assert pd(sub(H,scale(I,h)))
        delta=norm(sub(prod(adj(B),B),I))
        eps=delta+2*(norm(sub(A,prod(B,H)))+delta*norm(H)+F(1,10**12))/h
        assert eps<F(1,1000)
        pol=sum(ctr(prod(form(cols(B,a)),Y[j])) for a,j in enumerate(t))-eps*(2+eps)*st
        anc=0
        for a in t:
            b,c=[z for z in t if z!=a]
            H=sandwich(Q[a],sub(Y[b],Y[c]))
            anc+=ctr(prod(Q[a],Y[c]))+(ctr(H)-root(2*ctr(prod(H,H))-ctr(H)**2))/2
        for j,L in enumerate((pol,anc/3)):
            # Score strictly below .73 at this cost if normalized loss exceeds .09.
            v=(L-F(9,100)*st)*D*st
            for i in t:v*=box[i][int(v<0)]
            gap[j]+=v
    assert min(gap)>0
    print('exact: every conditioned witness; both weighted component visibilities < 73/100; all repeats lose')
if __name__=='__main__':
    assert __debug__
    d=json.loads(Path(__file__).with_name('box.json').read_text());check(d)
    if '--mutations' in sys.argv:
        for label in ('weight bound','cost','polar'):
            a=copy.deepcopy(d)
            if label=='weight bound':a['box'][1][0]=80000
            if label=='cost':a['cost'][0]=[[[0]*3 for _ in range(3)] for _ in range(2)]
            if label=='polar':a['bases'][0][0][0][0]+=grid
            try:check(a)
            except AssertionError:print('rejected',label)
            else:raise ValueError(label)
