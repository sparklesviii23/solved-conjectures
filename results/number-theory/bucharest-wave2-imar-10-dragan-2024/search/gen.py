"""Graph family generators; print blocks 'name n m' + edges for ./ad."""
import sys, random, itertools
def out(name, n, E):
    E = sorted(set((min(a,b),max(a,b)) for a,b in E if a!=b))
    print(name, n, len(E)); print("\n".join(f"{a} {b}" for a,b in E))
def relabel(V, E):
    idx = {v:i for i,v in enumerate(V)}; return len(V), [(idx[a],idx[b]) for a,b in E if a in idx and b in idx]
def tri_triangle(k):  # triangular grid, triangle shape, side k (k+1 vertices per side)
    V=[(a,b) for a in range(k+1) for b in range(k+1-a)]; S=set(V)
    E=[(p,q) for p in V for q in [(p[0]+1,p[1]),(p[0],p[1]+1),(p[0]+1,p[1]-1)] if q in S]; return relabel(V,E)
def tri_rect(r,c):  # triangular (r,c)-grid: grid plus one diagonal
    V=[(a,b) for a in range(r) for b in range(c)]; S=set(V)
    E=[(p,q) for p in V for q in [(p[0]+1,p[1]),(p[0],p[1]+1),(p[0]+1,p[1]+1)] if q in S]; return relabel(V,E)
def tri_hex(k):  # hexagon of radius k in triangular lattice
    V=[(a,b) for a in range(-k,k+1) for b in range(-k,k+1) if abs(a+b)<=k]; S=set(V)
    E=[(p,q) for p in V for q in [(p[0]+1,p[1]),(p[0],p[1]+1),(p[0]+1,p[1]-1)] if q in S]; return relabel(V,E)
def king(r,c):
    V=[(a,b) for a in range(r) for b in range(c)]; S=set(V)
    E=[(p,q) for p in V for q in [(p[0]+1,p[1]),(p[0],p[1]+1),(p[0]+1,p[1]+1),(p[0]+1,p[1]-1)] if q in S]; return relabel(V,E)
def subdiv(n,E):
    E2=[]; k=n
    for a,b in E: E2+= [(a,k),(k,b)]; k+=1
    return k,E2
def cycle(n): return n,[(i,(i+1)%n) for i in range(n)]
def strong(n1,E1,n2,E2):
    A1=[set() for _ in range(n1)]; A2=[set() for _ in range(n2)]
    for a,b in E1: A1[a].add(b);A1[b].add(a)
    for a,b in E2: A2[a].add(b);A2[b].add(a)
    E=[]
    for a in range(n1):
        for b in range(n2):
            for c in A1[a]|{a}:
                for e in A2[b]|{b}:
                    if (c,e)!=(a,b): E.append((a*n2+b,c*n2+e))
    return n1*n2,E
def cart(n1,E1,n2,E2):
    E=[(a*n2+b,c*n2+b) for a,c in E1 for b in range(n2)]+[(a*n2+b,a*n2+e) for b,e in E2 for a in range(n1)]
    return n1*n2,E
def power(n,E,k):
    A=[set() for _ in range(n)]
    for a,b in E: A[a].add(b);A[b].add(a)
    E2=[]
    for s in range(n):
        dist={s:0}; fr=[s]
        for _ in range(k):
            nf=[]
            for u in fr:
                for v in A[u]:
                    if v not in dist: dist[v]=dist[u]+1; nf.append(v)
            fr=nf
        E2+=[(s,t) for t in dist if t>s]
    return n,E2
def tiling(p,q,layers):
    """{p,q} hyperbolic tiling patch via combinatorial growth: build faces layer by layer (BFS on planar map).
    Simple method: use vertex-degree q, faces p-gons; implement via the 'tree of faces' is complex, so use
    Coxeter group words: vertices = cosets; here approximate with ball in Cayley-like graph of triangle group.
    """
    raise NotImplementedError
if __name__=="__main__":
    fam=sys.argv[1]
    if fam=="tri":
        for k in range(2,13): out(f"tritri{k}",*tri_triangle(k))
        for k in range(1,7): out(f"trihex{k}",*tri_hex(k))
        for r in range(2,9):
            for c in range(r,13): out(f"trirect{r}x{c}",*tri_rect(r,c))
    if fam=="sub":
        for k in range(2,8): out(f"sub_tritri{k}",*subdiv(*tri_triangle(k)))
        for k in range(1,5): out(f"sub_trihex{k}",*subdiv(*tri_hex(k)))
    if fam=="prod":
        for a in range(2,12):
            for b in range(a,12):
                n1,E1=cycle(a); n2,E2=cycle(b); out(f"strongC{a}C{b}",*strong(n1,E1,n2,E2))
        for a in range(3,16):
            for k in range(2,6): out(f"C{a}pow{k}",*power(*cycle(a),k))
