from itertools import combinations, product
from fractions import Fraction as Q

# Verify the exact four route lengths in a genuine original theta.
def local_theta(b1,b2,c1,c2):
    G={0:set(),1:set()}
    route=lambda k:[0]+[len(G)+i for i in range(k-1)]+[1]
    def add(P):
        for i,j in zip(P,P[1:]):
            G.setdefault(i,set()).add(j)
            G.setdefault(j,set()).add(i)
    P=route(b1+b2);add(P);x=P[b1]
    P=route(c1+c2);add(P);y=P[c1]
    add([0,1])
    lengths=set()
    def dfs(u,V):
        if u==y:
            lengths.add(len(V)-1);return
        for w in G[u]-V:dfs(w,V|{w})
    dfs(x,{x})
    return lengths

for D in range(2,13):
    for b1,b2,c1,c2 in product(range(1,5),repeat=4):
        A=b1+c1;B=b2+c2;C=b1+1+c2;E=b2+1+c1
        assert local_theta(b1,b2,c1,c2)=={A,B,C,E}
        for bump in (-2,-1,0,1,2):
            assert ((C-A)+(E-B)-bump*D)%D==2%D
    for arc in product(range(1,5),repeat=3):
        c=sum(arc)-1
        deltas=[c+1-2*a for a in arc]
        assert sum(deltas)+1-c==2
        bumps=(2*D,-D,3*D)
        assert (sum(x+y for x,y in zip(deltas,bumps))+1-c)%D==2%D
    assert len({(2*s)%D for s in range(D)})==D//__import__('math').gcd(2,D)
print('2816 exact theta and route-length cases; Type-I/II +2 residues and parity subgroup verified.')

# Exhaust small cubic graphs for the positive-penalty separator identity and induced expansion.
def guard_checks(n,E):
    U=(1<<n)-1
    counts=[S.bit_count() for S in range(U+1)]
    boundary=[sum(((S>>i)^(S>>j))&1 for i,j in E) for S in range(U+1)]
    h=min(Q(boundary[S],counts[S]) for S in range(1,U) if counts[S]<=n//2)
    alpha=h/4
    value=[boundary[i]+alpha*counts[i] for i in range(U+1)]
    def minset(D):
        return min((S for S in range(U+1) if S&D==D and counts[S]<=n//2),key=lambda S:(value[S],S))
    guards=[1<<i for i in range(n)]+[(1<<i)|(1<<j) for i,j in E]
    Xs=[minset(D) for D in guards]
    cases=0
    for i in range(len(guards)):
        X=Xs[i]
        for j in range(i):
            Y=Xs[j]
            if X&guards[j] or Y&guards[i]:continue
            assert not X&Y
            cases+=1
        for S in range(1,U):
            if S&X or counts[S]>(n-counts[X])/2 or counts[S|X]>n//2:continue
            inside=sum(((S>>i)^(S>>j))&1 for i,j in E if not (X>>i&1 or X>>j&1))
            assert 2*inside>=(h-alpha)*counts[S]
            cases+=1
    return cases
E1=[(i,i^b) for i in range(8) for b in (1,2,4) if i<(i^b)]
E2=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(i+5,(i+2)%5+5) for i in range(5)]
print(sum(guard_checks(n,E) for n,E in ((8,E1),(10,E2))),'exact disjoint-minimizer and expansion inequality cases.')
