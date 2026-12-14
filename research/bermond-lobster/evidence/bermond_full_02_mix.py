"""A mixed alpha connector for E H E H H H E H E. Python 3; assertions required."""
from itertools import product,permutations
from functools import lru_cache
from random import Random

rows=[["0243568","1daa2bb354",7,[[4,"dda"],[0,"a"],[4,"b"],[7,"c"]]],
 ["0528364","1baca3c2d54",7,[[7,"bcb"],[0,"a"],[5,"c"],[11,"d"]]],
 ["0258436","1bad2a534",5,[[8,"dcc"],[0,"a"],[3,"b"],[9,"d"]]],
 ["2065438","2bbc1ac354",7,[[6,"dda"],[5,"ccb"],[0,"b"],[3,"a"]]],
 ["0685243","125ba4dccc3",3,[[7,"b"],[11,"c"]]],
 ["0358264","1c2ab3d54",7,[[5,"cb"],[0,"a"],[9,"d"]]],
 ["0523468","1ca2cabb354",7,[[8,"cbb"],[7,"db"],[0,"a"],[3,"c"]]],
 ["0256438","1ba2d53cc4",5,[]]]
def vec(w): return tuple(w.count(a) for a in 'abcd')
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def tcols(h):
    A,B,C,D,U,V,W=map(int,h)
    assert sorted([1,A,B,C,D,U,V,W,7])==list(range(9))
    return {'1':(1,A,U),'2':(U,B,V),'3':(V,C,W),'4':(W,D,7),'5':(V,),
            'a':(A,),'b':(B,),'c':(C,),'d':(D,)}
def advance(M,t):
    n=set(M)
    for b in t:
        assert b not in n
        n.add(b)
    assert 0 in n
    return {x-1 for x in n if x}
def check(r):
    h,S,y,periods=rows[r];T=tcols(h);z=S.index('5')
    assert 1<y<=7 and ''.join(sorted(c for c in S if c.isdigit()))=='12345'
    L=[set()]
    for j,c in enumerate(S):
        for b in T[c]: assert (b<y)==(j+b<z+y)
        L.append(advance(L[-1],T[c]))
    assert L[-1]==set(range(8))
    for j,w in periods:
        assert 0<=j<=len(S) and w and set(w)<=set('abcd')
        M=L[j]
        for c in w:M=advance(M,T[c])
        assert M==L[j]
        if j<=z: assert all(b<y for c in S[:j]+w for b in T[c])
        else: assert all(b>=y for c in S[j:]+w for b in T[c])

@lru_cache(None)
def combo(i,v):
    if min(v)<0:return None
    if max(v)==0:return ()
    for j,(_,w) in enumerate(rows[i][3]):
        s=combo(i,sub(v,vec(w)))
        if s!=None:return (j,)+s
    return None

def classes():
    for base in product((1,2,3,4),repeat=4):
        for pi in permutations(i for i in range(4) if base[i]>=3):
            v=list(base);prev=-1
            for j in pi:
                while prev>=0 and (v[j],j)<(v[prev],prev):v[j]+=2
                prev=j
            yield tuple(v),tuple(tuple(2*(i in pi[j:]) for i in range(4)) for j in range(len(pi)))

def chosen(basis,ds):
    for r,(_,S,*_) in enumerate(rows):
        for rev in (1,-1):
            q=combo(r,sub(basis[::rev],vec(S)))
            if q is None:continue
            u=[combo(r,d[::rev]) for d in ds]
            if None not in u:return r,rev,q,u
    raise AssertionError((basis,ds))

def verify(basis,ds,sel,ks,z):
    r,rev,q,u=sel;h,S,y,p=rows[r];T=tcols(h)
    count=[0]*len(p)
    for j in q:count[j]+=1
    for k,L in zip(ks,u):
        for j in L:count[j]+=k
    widths=tuple(b+sum(k*d[i] for k,d in zip(ks,ds)) for i,b in enumerate(basis))
    words=['']*(len(S)+1)
    for m,(j,w) in zip(count,p):words[j]+=w*m
    s=''.join(w+c for w,c in zip(words,S+' '))
    s=s[:-1]
    assert vec(s)[::rev]==widths
    A=len(s);B=9+z
    lift=lambda t:t+(z if t>=y else 0)
    edges=[(j,lift(b)) for j,c in enumerate(s) for b in T[c]]+[(s.index('5'),y+i) for i in range(z)]
    left,right=lift(1),lift(7)
    if rev<0:
        edges=[(A-1-x,B-1-y) for x,y in edges]
        left,right=B-1-right,B-1-left
    assert (left,right)==(1,B-2)
    assert {x for x,y in edges}==set(range(A))
    assert {y for x,y in edges}==set(range(B))
    assert sorted(x+y for x,y in edges)==list(range(A+B-1))
    return len(edges)

if __name__=='__main__':
    assert __debug__
    for r in range(len(rows)):check(r)
    rng=Random(23465); count=tests=edges=0;hits=set()
    for b,ds in classes():
        count+=1
        sel=chosen(b,ds);hits.add(sel[0])
        for z in [0,1,73]:
            tests+=1
            edges+=verify(b,ds,sel,[rng.randrange(80) if z else 0 for _ in ds],z)
    print('rows',len(hits),'periods',sum(len(r[3]) for r in rows),'classes',count,'trees',tests,'edges',edges)
