"""A_5 equivariant map certificate on every relevant action through degree 11."""
from itertools import permutations,combinations,product
S=list(permutations(range(5)))
I=S[0]
A=[g for g in S if sum(g[i]>g[j] for i,j in combinations(range(5),2))%2==0]
odd=next(g for g in S if g not in A)

def mul(g,h):return tuple(g[j] for j in h)
def closure(T):
    U={I}
    while True:
        V=U|{mul(u,t) for u in U for t in T}
        if U==V:return frozenset(U)
        U=V

def conjugate(g,x):
    return mul(mul(g,x),tuple(g.index(i) for i in range(5)))
def conj_sub(g,H):
    return frozenset(conjugate(g,h) for h in H)
def subgroup_check():
    reps={frozenset({I})}
    todo=list(reps)
    while todo:
        H=todo.pop()
        for g in A:
            if g in H:continue
            K=closure(H|{g})
            if K not in reps:
                reps.add(K);todo.append(K)
    for n in range(1,12):
        T={H for H in reps if len(H)*n==60}
        if T:
            H=next(iter(T))
            assert T=={conj_sub(g,H) for g in A}
            print(f'degree {n}, one action, {len(T)} stabilizers')
        assert bool(T)==(n in (1,5,6,10))

six=list({closure([g]) for g in A if len(closure([g]))==5})
ten=list(combinations(range(5),2))
def action(g,sizes):
    out=[]
    for n in sizes:
        if n==1:f=[0]
        if n==5:f=list(g)
        if n==6:f=[six.index(conj_sub(g,H)) for H in six]
        if n==10:f=[ten.index(tuple(sorted((g[i],g[j])))) for i,j in ten]
        off=len(out)
        out.extend(x+off for x in f)
    return tuple(out)

def test(sizes):
    n=sum(sizes)
    G=[action(g,sizes) for g in A]
    s=action(odd,sizes)
    assert len(set(G))==60 and s not in G
    # The unique conjugacy class of each transitive action is realized.
    for i in range(n):
        assert len({g[i] for g in G}) in sizes
    pairs=list(product(range(n),repeat=2))
    opt=[]
    covered=set()
    all_forced=True
    for a,b in pairs:
        if (a,b) in covered:continue
        stab=[g for g in G if (g[a],g[b])==(a,b)]
        fixed=[v for v in range(n) if all(g[v]==v for g in stab)]
        block=[]
        for x,y in product(fixed,repeat=2):
            T={(g[a],g[b]):(g[x],g[y]) for g in G}
            covered.update(T)
            block.append(T)
            if any(T.get((s[i],s[j]))!=(s[k],s[l]) for (i,j),(k,l) in T.items()):
                all_forced=False
        opt.append(block)
    if all_forced:
        print(sizes,"odd extension forced on every pair orbit")
        return
    assert 10 in sizes
    triples=[]
    seen=set()
    for a,b,c in product(range(n),repeat=3):
        if (a,b,c) in seen:continue
        triples.append((a,b,c))
        seen.update((g[a],g[b],g[c]) for g in G)
    def braid(a,b,c):
        x,y=R[a,b];z,w=R[y,c];p,q=R[x,z]
        x,y=R[b,c];z,l=R[a,x];u,v=R[l,y]
        return (p,q,w)==(z,u,v)
    count=wins=0
    for parts in product(*opt):
        R={}
        for T in parts:R.update(T)
        count+=1
        if not all(braid(*p) for p in triples):continue
        wins+=1
        assert all(R[s[i],s[j]]==(s[k],s[l]) for (i,j),(k,l) in R.items())
    print(sizes,count,'equivariant maps,',wins,'braid maps, all with odd extension')

if __name__=='__main__':
    subgroup_check()
    for base in [[5],[6],[5,5],[5,6],[10]]:
        for j in range(12-sum(base)):
            test(base+[1]*j)
