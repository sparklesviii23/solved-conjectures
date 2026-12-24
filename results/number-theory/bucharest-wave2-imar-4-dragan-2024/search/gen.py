"""gen.py FAMILY PARAMS... : print an edge list "n m / a b" for bow.c."""
import sys, itertools, math, random
def out(n, E):
    E = sorted(set((min(a,b),max(a,b)) for a,b in E if a!=b))
    print(n, len(E)); print("\n".join(f"{a} {b}" for a,b in E))
def relabel(V, E):
    idx = {v:i for i,v in enumerate(V)}; return len(V), [(idx[a],idx[b]) for a,b in E]
f = sys.argv[1]; p = [int(x) if x.lstrip('-').isdigit() else float(x) for x in sys.argv[2:]]
if f == 'grid':      # a x b vertices
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    E=[((i,j),(i+1,j)) for i in range(a-1) for j in range(b)]+[((i,j),(i,j+1)) for i in range(a) for j in range(b-1)]
    out(*relabel(V,E))
elif f == 'king':
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    E=[((i,j),(i+di,j+dj)) for i,j in V for di in (0,1) for dj in (-1,0,1) if (di,dj)>(0,0) and 0<=i+di<a and 0<=j+dj<b]
    out(*relabel(V,E))
elif f == 'tri':
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    E=[((i,j),(i+di,j+dj)) for i,j in V for di,dj in ((1,0),(0,1),(1,1)) if i+di<a and j+dj<b]
    out(*relabel(V,E))
elif f == 'cycle':
    n,=p; out(n,[(i,(i+1)%n) for i in range(n)])
elif f == 'cube':
    d,=p; n=1<<d; out(n,[(v,v^(1<<k)) for v in range(n) for k in range(d)])
elif f == 'linegrid':  # line graph of a x b grid
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    G=[((i,j),(i+1,j)) for i in range(a-1) for j in range(b)]+[((i,j),(i,j+1)) for i in range(a) for j in range(b-1)]
    E=[(e,f2) for e,f2 in itertools.combinations(G,2) if set(e)&set(f2)]
    out(*relabel(G,E))
elif f == 'subgrid':  # 1-subdivision of a x b grid
    a,b = p; V=[(i,j) for i in range(2*a-1) for j in range(2*b-1) if i%2==0 or j%2==0]
    E=[((i,j),(i+1,j)) for i,j in V if (i+1,j) in set(V)]+[((i,j),(i,j+1)) for i,j in V if (i,j+1) in set(V)]
    out(*relabel(V,E))
elif f == 'disk':     # unit-disk graph on grid of spacing 1/s inside disk radius R (Euclidean units); edge iff dist<=1
    R,s = p; pts=[(i/s,j/s) for i in range(-int(R*s),int(R*s)+1) for j in range(-int(R*s),int(R*s)+1) if (i*i+j*j)<=(R*s)**2]
    E=[(a,b) for a in range(len(pts)) for b in range(a+1,len(pts)) if (pts[a][0]-pts[b][0])**2+(pts[a][1]-pts[b][1])**2<=1+1e-9]
    out(len(pts),E)
elif f == 'rr':       # random d-regular-ish (configuration, simple), n, d, seed
    n,d,sd = p; random.seed(sd)
    while True:
        st=[v for v in range(n) for _ in range(d)]; random.shuffle(st); E=set(); ok=True
        for k in range(0,len(st),2):
            a,b=st[k],st[k+1]
            if a==b or (min(a,b),max(a,b)) in E: ok=False;break
            E.add((min(a,b),max(a,b)))
        if ok: break
    out(n,list(E))
elif f == 'torus':
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    E=[((i,j),((i+1)%a,j)) for i,j in V]+[((i,j),(i,(j+1)%b)) for i,j in V]
    out(*relabel(V,E))
elif f == 'hex':      # hexagonal (brick) lattice a x b
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    E=[((i,j),(i,j+1)) for i,j in V if j+1<b]+[((i,j),(i+1,j)) for i,j in V if i+1<a and (i+j)%2==0]
    out(*relabel(V,E))
elif f == 'sq':       # unit-distance graph on grid (1/s)Z^2 in [0,R]^2: edge iff Euclidean distance <= 1
    R,s = p; N=R*s; pts=[(i,j) for i in range(N+1) for j in range(N+1)]
    r=[(di,dj) for di in range(-s,s+1) for dj in range(-s,s+1) if (di,dj)>(0,0) and di*di+dj*dj<=s*s]
    idx={q:k for k,q in enumerate(pts)}
    E=[(idx[(i,j)],idx[(i+di,j+dj)]) for (i,j) in pts for di,dj in r if (i+di,j+dj) in idx]
    out(len(pts),E)
elif f == 'rook':     # K_n x K_n = line graph of K_{n,n}
    a,b = p; V=[(i,j) for i in range(a) for j in range(b)]
    E=[(x,y) for x,y in itertools.combinations(V,2) if x[0]==y[0] or x[1]==y[1]]
    out(*relabel(V,E))
elif f == 'linesubgrid':  # line graph of the 1-subdivision of the a x b grid
    a,b = p; V=[(i,j) for i in range(2*a-1) for j in range(2*b-1) if i%2==0 or j%2==0]; S=set(V)
    G=[((i,j),(i+1,j)) for i,j in V if (i+1,j) in S]+[((i,j),(i,j+1)) for i,j in V if (i,j+1) in S]
    E=[(e,f2) for e,f2 in itertools.combinations(G,2) if set(e)&set(f2)]
    out(*relabel(G,E))
elif f == 'linecube':
    d,=p; G=[(v,v^(1<<k)) for v in range(1<<d) for k in range(d) if v<v^(1<<k)]
    E=[(e,f2) for e,f2 in itertools.combinations(G,2) if set(e)&set(f2)]
    out(*relabel(G,E))
