from functools import lru_cache

A=((0,3),(3,1),(1,2),(0,4),(4,5),(5,6),(1,7),(7,8),(2,9),
   (2,10),(10,11),(11,12),(5,13),(13,14),(14,15),(13,16),(16,17),(17,18))
B=tuple(e for e in A if e!=(5,13))+((5,19),(19,13))
H=A+tuple((u+19,v+19) for u,v in B)+((0,19),)

def adjacency(n,E):
    adj=[set() for _ in range(n)]
    for u,v in E:
        assert 0<=u<n and 0<=v<n and u!=v and v not in adj[u]
        adj[u].add(v); adj[v].add(u)
    stack=[0]; seen={0}
    for v in stack:
        for w in adj[v]-seen:
            seen.add(w);stack.append(w)
    assert len(E)==n-1 and len(seen)==n
    return adj

def threads(n,E):
    adj=adjacency(n,E)
    out={"internal":[],"leaf":[]}
    for u in range(n):
        if len(adj[u])==2: continue
        for v in adj[u]:
            a,b,L=u,v,1
            while len(adj[b])==2:
                a,b=b,next(iter(adj[b]-{a})); L+=1
            if u<b:
                out["internal" if min(len(adj[u]),len(adj[b]))>=3 else "leaf"].append(L)
    assert sum(map(sum,out.values()))==len(E)
    return {k:sorted(v) for k,v in out.items()}

def solve(n,E,incoming_at_root):
    adj=adjacency(n,E)
    mask=(1<<n)-1
    bits=tuple(1<<u for u in range(n))
    neighbors=[sum(bits[w] for w in ns) for ns in adj]
    free=sum(bits[v] for v in range(1,n) if len(adj[v])==1)
    cuts=[]
    for u,v in E:
        seen={u,v}; stack=[u]
        for x in stack:
            for y in adj[x]-seen:
                seen.add(y);stack.append(y)
        side=sum(bits[w] for w in stack)
        cuts.append((bits[u],bits[v],side,mask^side,u,v))
    @lru_cache(None)
    def mex(live,inc,out):
        opts=set()
        for u,v,left,right,ux,vx in cuts:
            if live&(u|v)!=u|v: continue
            L,R=live&left,live&right
            du=(live&neighbors[ux]).bit_count()
            dv=(live&neighbors[vx]).bit_count()
            if (du>1 or inc&u) and (dv>1 or out&v):
                opts.add(mex(L,inc&L,(out|u)&L)^mex(R,(inc|v)&R,out&R))
            if (du>1 or out&u) and (dv>1 or inc&v):
                opts.add(mex(L,(inc|u)&L,out&L)^mex(R,inc&R,(out|v)&R))
        x=0
        while x in opts: x+=1
        return x
    g=mex(mask,free|int(incoming_at_root),free|int(not incoming_at_root))
    return g,mex.cache_info().currsize

if __name__=="__main__":
    geometry=threads(39,H)
    assert max(geometry["internal"])==2 and max(geometry["leaf"])==3
    leaves=[v for v,ns in enumerate(adjacency(39,H)) if len(ns)==1]
    full=H+tuple((v,39+i) for i,v in enumerate(leaves))
    adj=adjacency(39+len(leaves),full)
    actual=tuple(e for e in full if all(len(adj[v])>1 for v in e))
    assert actual==H and len(actual)==38
    assert all(len(adj[r])>=2 for r in (0,19))
    a=solve(19,A,False)
    b=solve(20,B,True)
    print("original vertices",len(adj),"markable edges",len(actual),"threads",geometry)
    print("exact SG and state totals",a,b)
    assert a[0]==b[0]==11
    print("Winning bridge opening 0 -> 19 has SG 11 XOR 11 =",a[0]^b[0])
