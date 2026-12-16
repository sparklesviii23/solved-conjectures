"""Signed rotation systems (ribbon graphs) = patches on a graph in the
Itoh-Vilcu sense: a fixed frame rotation (vertex discs drawn 'face up' in the
plane) plus a companion function s: E -> {0,1} (1 = switched = half-twisted band).
Boundary components are counted by Mohar-Thomassen face tracing."""
import random, itertools

def faces(nv, edges, rot, s):
    """edges: list of (u,v); rot[v]: list of darts (e,end) in cyclic order,
    end=0 at edges[e][0], end=1 at edges[e][1]. s: list of 0/1.
    Returns number of boundary components."""
    pos = {}
    for v in range(nv):
        for i, d in enumerate(rot[v]):
            pos[d] = (v, i)
    seen = set(); orbits = 0
    for start in pos:
        for eps in (1, -1):
            if (start, eps) in seen: continue
            orbits += 1
            d, ep = start, eps
            while (d, ep) not in seen:
                seen.add((d, ep))
                e, end = d
                d2 = (e, 1 - end)               # arrive at other end
                if s[e]: ep = -ep               # twisted band flips the sense
                v, i = pos[d2]
                L = len(rot[v])
                d = rot[v][(i + ep) % L]
    assert orbits % 2 == 0
    return orbits // 2

def is_orientable(nv, edges, s):
    # every cycle has an even number of switched edges <=> s is a cut (2-colouring)
    col = [None]*nv
    adj = [[] for _ in range(nv)]
    for e,(u,v) in enumerate(edges):
        adj[u].append((v,s[e])); adj[v].append((u,s[e]))
    for r in range(nv):
        if col[r] is not None: continue
        col[r] = 0; st=[r]
        while st:
            x = st.pop()
            for y,w in adj[x]:
                c = col[x]^w
                if col[y] is None: col[y]=c; st.append(y)
                elif col[y]!=c: return False
    return True

def bridges(nv, edges):
    out=[]
    for e in range(len(edges)):
        # e is a bridge iff removing it disconnects its endpoints
        u,v = edges[e]
        if u==v: continue
        adj=[[] for _ in range(nv)]
        for f,(a,b) in enumerate(edges):
            if f!=e: adj[a].append(b); adj[b].append(a)
        seen={u}; st=[u]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        if v not in seen: out.append(e)
    return out

def random_graph(nv, deg_choices=(3,), extra=0):
    """random connected multigraph (loops allowed) via configuration model"""
    if nv%2 and all(d%2 for d in deg_choices):
        deg_choices=tuple(deg_choices)+(4,)   # odd n with only odd degrees is impossible
    while True:
        degs=[random.choice(deg_choices) for _ in range(nv)]
        if sum(degs)%2: continue
        pts=[v for v in range(nv) for _ in range(degs[v])]
        random.shuffle(pts)
        edges=[(pts[2*i],pts[2*i+1]) for i in range(len(pts)//2)]
        # connected?
        adj=[[] for _ in range(nv)]
        for a,b in edges: adj[a].append(b); adj[b].append(a)
        seen={0}; st=[0]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        if len(seen)==nv: return edges

def random_rot(nv, edges):
    rot=[[] for _ in range(nv)]
    for e,(u,v) in enumerate(edges):
        rot[u].append((e,0)); rot[v].append((e,1))
    for v in range(nv): random.shuffle(rot[v])
    return rot
