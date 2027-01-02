from geometry import *
def get_triples():
    tris=list(product(range(4),range(4,8),range(8,12)))
    perms=list(permute())
    imgs={e:[tuple(sorted((p[i],p[j],p[k]))) for p in perms] for e in tris for i,j,k in [e]}
    seen=set()
    Q=[((),[0]*12,distance(()))]
    for t,ds,d in Q:
        if len(t)==8: continue
        for e in tris:
            i,j,k=e
            if ds[i]>=2 or ds[j]>=2 or ds[k]>=2 or min(d[i][j],d[i][k],d[j][k])<5: continue
            t2=tuple(sorted(t+(e,)))
            if t2 in seen:continue
            seen.update(tuple(sorted(v)) for v in zip(*(imgs[y] for y in t2)))
            dd=[min(d[y][i],d[y][j],d[y][k]) for y in range(12)]
            d2=[[min(d[a][b],dd[a]+dd[b]+2) for b in range(12)] for a in range(12)]
            Q.append((t2,[r+(a in e) for a,r in enumerate(ds)],d2))
    return Q
def completions(ds,d):
    allowed=[(i,j) for i,j in combinations(range(12),2) if ds[i]<2 and ds[j]<2 and d[i][j]>=5]
    def f(ds,d,i0,dbl):
        yield tuple((i,) for i,c in enumerate(ds) for j in range(2-c))+dbl
        for n in range(i0,len(allowed)):
            i,j=allowed[n]
            if ds[i]==2 or ds[j]==2 or d[i][j]<5: continue
            dd=[min(d[y][i],d[y][j]) for y in range(12)]
            d2=[[min(d[a][b],dd[a]+dd[b]+2) for b in range(12)] for a in range(12)]
            yield from f([c+(a in (i,j)) for a,c in enumerate(ds)],d2,n+1,dbl+((i,j),))
    return list(f(ds,d,0,()))
