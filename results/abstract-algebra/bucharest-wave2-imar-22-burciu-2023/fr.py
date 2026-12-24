# Search commutative Z/2-graded fusion rings R = Z[A] + Z X (A abelian acting on X, involution *),
# x*y = sum_{a : a.(y*) = x} a.  Check fusion-ring axioms, commutativity, then dual Krein numbers
# q_{jkl} = sum_i chi_j(b_i) chi_k(b_i) conj(chi_l(b_i)) / d_i  (RN dual iff all >= 0 up to normalisation).
import itertools, cmath, sys
def cyc(n): return [(i,) for i in range(n)]
def groups(N):
    # abelian groups as tuples of cyclic orders
    out=[]
    for n1 in range(1,N+1):
        out.append((n1,))
        for n2 in range(2,N+1):
            if n1*n2<=N and n2>=2 and n1%n2==0: out.append((n1,n2))
    return out
def elems(G): return list(itertools.product(*[range(n) for n in G]))
def add(G,a,b): return tuple((x+y)%n for x,y,n in zip(a,b,G))
def neg(G,a): return tuple((-x)%n for x,n in zip(a,G))
def search(G,m):
    A=elems(G); zero=tuple(0 for _ in G)
    gens=[tuple(1 if i==j else 0 for i in range(len(G))) for j in range(len(G))]
    found=[]
    perms=list(itertools.permutations(range(m)))
    for imgs in itertools.product(perms,repeat=len(G)):
        # action: generator j acts by imgs[j]; check orders
        ok=all(all(_pow(imgs[j],G[j])[x]==x for x in range(m)) for j in range(len(G)))
        if not ok: continue
        if not all(compose(imgs[i],imgs[j])==compose(imgs[j],imgs[i]) for i in range(len(G)) for j in range(len(G))): continue
        act={}
        for a in A:
            p=tuple(range(m))
            for j,e in enumerate(a):
                for _ in range(e): p=compose(imgs[j],p)
            act[a]=p
        for star in involutions(m):
            if not all(star[act[a][x]]==act[neg(G,a)][star[x]] for a in A for x in range(m)): continue
            ring=build(G,A,act,star,m)
            if ring: found.append(ring)
    return found
def _pow(p,k):
    q=tuple(range(len(p)))
    for _ in range(k): q=compose(p,q)
    return q
def compose(p,q): return tuple(p[q[i]] for i in range(len(q)))
def involutions(m):
    for p in itertools.permutations(range(m)):
        if all(p[p[i]]==i for i in range(m)): yield p
def build(G,A,act,star,m):
    nA=len(A); n=nA+m; idx={a:i for i,a in enumerate(A)}
    N=[[[0]*n for _ in range(n)] for _ in range(n)]
    for a in A:
        for b in A: N[idx[a]][idx[b]][idx[add(G,a,b)]]=1
        for x in range(m):
            N[idx[a]][nA+x][nA+act[a][x]]=1; N[nA+x][idx[a]][nA+act[a][x]]=1
    for x in range(m):
        for y in range(m):
            for a in A:
                if act[a][star[y]]==x: N[nA+x][nA+y][idx[a]]+=1
    # commutativity
    if any(N[i][j]!=N[j][i] for i in range(n) for j in range(n)): return None
    # associativity
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    if sum(N[i][j][s]*N[s][k][l] for s in range(n))!=sum(N[j][k][s]*N[i][s][l] for s in range(n)): return None
    return (G,m,N)
def chars(N):
    import numpy  # not available -> fallback below
