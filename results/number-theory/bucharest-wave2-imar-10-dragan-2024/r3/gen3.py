"""Round-3 graph generators; print blocks 'name n m' + edges (format of ../r2/rside2.c).
usage: gen3.py chordal SEED COUNT NMIN NMAX   (random chordal graphs = intersection graphs of subtrees of a random tree)
       gen3.py trisub SEED COUNT R            (random connected induced subgraphs of the triangular lattice in a box R x R)
"""
import sys, random
def out(name, n, E):
    E = sorted(set((min(a,b),max(a,b)) for a,b in E if a!=b))
    print(name, n, len(E)); print("\n".join(f"{a} {b}" for a,b in E))
def connected(n,E):
    A=[[] for _ in range(n)]
    for a,b in E: A[a].append(b); A[b].append(a)
    seen={0}; st=[0]
    while st:
        u=st.pop()
        for w in A[u]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen)==n
def chordal(rng, n):
    T=rng.randint(max(3,n//2), 3*n)          # host tree size
    par=[-1]+[rng.randrange(i) for i in range(1,T)]
    A=[[] for _ in range(T)]
    for i in range(1,T): A[i].append(par[i]); A[par[i]].append(i)
    subs=[]
    for _ in range(n):
        s=rng.randrange(T); size=rng.randint(1, max(1,T//rng.choice([2,3,4,6,8])))
        S={s}; fr=[s]
        while len(S)<size and fr:
            u=rng.choice(fr); nb=[w for w in A[u] if w not in S]
            if not nb: fr.remove(u); continue
            w=rng.choice(nb); S.add(w); fr.append(w)
        subs.append(S)
    E=[(i,j) for i in range(n) for j in range(i+1,n) if subs[i]&subs[j]]
    return E
def trisub(rng,R):
    V=[(a,b) for a in range(R) for b in range(R)]
    keep=set(v for v in V if rng.random()<rng.choice([0.6,0.75,0.9]))
    # largest component
    S=set(keep); comps=[]
    while S:
        s=S.pop(); C={s}; st=[s]
        while st:
            p=st.pop()
            for q in [(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1),(p[0]+1,p[1]+1),(p[0]-1,p[1]-1)]:
                if q in S: S.remove(q); C.add(q); st.append(q)
        comps.append(C)
    C=max(comps,key=len); L=sorted(C); idx={v:i for i,v in enumerate(L)}
    E=[(idx[p],idx[q]) for p in L for q in [(p[0]+1,p[1]),(p[0],p[1]+1),(p[0]+1,p[1]+1)] if q in idx]
    return len(L),E
if __name__=="__main__":
    fam=sys.argv[1]; rng=random.Random(int(sys.argv[2])); cnt=int(sys.argv[3])
    if fam=="chordal":
        lo,hi=int(sys.argv[4]),int(sys.argv[5]); k=0
        while k<cnt:
            n=rng.randint(lo,hi); E=chordal(rng,n)
            if connected(n,E): out(f"chordal{k}",n,E); k+=1
    if fam=="trisub":
        R=int(sys.argv[4])
        for k in range(cnt):
            n,E=trisub(rng,R)
            if n>=4: out(f"trisub{k}",n,E)
