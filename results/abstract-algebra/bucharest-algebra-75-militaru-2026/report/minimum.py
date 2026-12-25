"""Finite witness algorithm for Remark 3.4. Tables use 0 for the identity.
Usage: python3 minimum.py [group.json]. Without a file run the small examples.
The exact formula in the paper also counts maps. This version stops at a witness.
"""
from functools import reduce
from itertools import product, permutations, combinations
import sys,json

def generate(T, S):
    U={0}
    while True:
        V=U|{T[x][s] for x in U for s in S}
        if U==V:return frozenset(U)
        U=V

def transitive_actions(T):
    m=len(T)
    G=range(m)
    inv=[row.index(0) for row in T]
    def conjugate(H,g):
        return frozenset(T[T[g][h]][inv[g]] for h in H)
    seen=set()
    Q=[frozenset({0})]
    actions=[]
    while Q:
        H=Q.pop()
        if H in seen:continue
        seen.update(conjugate(H,g) for g in G)
        Q.extend(generate(T,H|{s}) for s in G if s not in H)
        def coset(g):return frozenset(T[g][h] for h in H)
        starts=[g for g in G if min(coset(g))==g]
        image=tuple(tuple(starts.index(min(coset(T[g][x]))) for x in starts) for g in G)
        actions.append(image)
    return sorted(actions,key=lambda f:len(f[0]))

def actions(T,orbits,n):
    def extend(f,j):
        k=len(f[0])
        if k==n:
            if len(set(f))==len(T):yield set(f)
            return
        for i in range(j,len(orbits)):
            g=orbits[i]
            if k+len(g[0])>n:break
            yield from extend(tuple(s+tuple(x+k for x in u) for s,u in zip(f,g)),i)
    yield from extend(((),)*len(T),0)

def equivariant_blocks(G,n):
    done=set()
    blocks=[]
    for a,b in product(range(n),repeat=2):
        if (a,b) in done:continue
        stab=[g for g in G if (g[a],g[b])==(a,b)]
        fixed=[i for i in range(n) if all(g[i]==i for g in stab)]
        block=[{(g[a],g[b]):(g[x],g[y]) for g in G} for x,y in product(fixed,repeat=2)]
        blocks.append(block)
        done.update(block[0])
    return sorted(blocks,key=len)

def braid_or_unknown(R,triples):
    for a,b,c in triples:
        try:
            x,y=R[a,b];z,w=R[y,c];p,q=R[x,z]
            x,y=R[b,c];z,l=R[a,x];u,v=R[l,y]
        except KeyError:
            continue
        if (p,q,w)!=(z,u,v):return False
    return True

def extra(R,G,n):
    # Reject a completion if there is ANY commuting permutation outside G.
    def extend(p):
        if len(p)==n:return p not in G
        for x in range(n):
            if x in p:continue
            u=p+(x,)
            valid=True
            for i,j in product(range(len(u)),repeat=2):
                k,l=R[i,j]
                y,z=R[u[i],u[j]]
                if (k<len(u) and u[k]!=y) or (l<len(u) and u[l]!=z):
                    valid=False;break
            if valid and extend(u):return True
        return False
    return extend(())

def solve(G,n):
    triples=[]
    seen=set()
    for a,b,c in product(range(n),repeat=3):
        if (a,b,c) in seen:continue
        triples.append((a,b,c))
        seen.update((g[a],g[b],g[c]) for g in G)
    blocks=equivariant_blocks(G,n)
    # A forced transposition already proves no completion can have exact group G.
    for i,j in combinations(range(n),2):
        p=list(range(n));p[i],p[j]=j,i
        if tuple(p) in G:continue
        if all(B.get((p[a],p[b]))==(p[c],p[d]) for block in blocks for B in block for (a,b),(c,d) in B.items()):
            return None
    def dfs(R,h):
        if h==len(blocks):return None if extra(R,G,n) else R
        for B in blocks[h]:
            U=R|B
            if braid_or_unknown(U,triples):
                W=dfs(U,h+1)
                if W is not None:return W
        return None
    return dfs({},0)

def minimum(T):
    m=len(T);L=list(range(m))
    assert m and T[0]==L and all(sorted(row)==L and row[0]==i for i,row in enumerate(T))
    assert all(T[T[i][j]][k]==T[i][T[j][k]] for i,j,k in product(L,repeat=3))
    orbits=transitive_actions(T)
    D=[]
    for i in L:
        if i not in generate(T,D):D.append(i)
    p=0
    if len(D)>1:
        p=2;fact=2
        while fact<len(D)-1:p+=1;fact*=p
    N=1 if m==1 else m+len(D)+p
    for n in range(1,N+1):
        for G in actions(T,orbits,n):
            R=solve(G,n)
            if R is not None:
                return n,[[R[i,j] for j in range(n)] for i in range(n)]
    raise AssertionError("Construction upper bound violated")

def cyclic(n):
    return [[(i+j)%n for j in range(n)] for i in range(n)]

def permutation_table(P):
    return [[P.index(tuple(g[i] for i in h)) for h in P] for g in P]

def examples():
    yield "trivial",cyclic(1),1
    yield "C2",cyclic(2),2
    yield "C3",cyclic(3),3
    yield "C4",cyclic(4),4
    yield "V4",[[i^j for j in range(4)] for i in range(4)],4
    yield "S3",permutation_table(list(permutations(range(3)))),3
    yield "A4",permutation_table([g for g in permutations(range(4)) if sum(g[i]>g[j] for i,j in combinations(range(4),2))%2==0]),4

if __name__=="__main__":
    if len(sys.argv)>1:
        with open(sys.argv[1]) as f:print(json.dumps(minimum(json.load(f))))
    else:
        for name,T,expected in examples():
            n,R=minimum(T)
            print(name,n,R)
            assert n==expected
