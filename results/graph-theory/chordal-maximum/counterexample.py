"""Construct the chordal core and independently score the two extremal residual witnesses."""
from collections import deque

LENGTH=17
INNER_PAGES=100
OUTER_PAGES=8000


def directed(edge,mask,bit):
    return edge[::-1] if mask>>bit&1 else edge


def core(outer,inner,support,bulk):
    # The actual main path has vertices 0=w,...,17=u. Remaining names follow.
    w,u=0,LENGTH
    A,B,C=18,19,20
    spine=[A]+list(range(21,27))
    ears=list(range(27,32))
    pages=list(range(32,32+INNER_PAGES))
    arcs=[(i,i+1) for i in range(LENGTH)]+[(i,w) for i in range(2,LENGTH+1)]
    outer_edges=[(w,A),(w,B),(u,A),(u,B),(A,B),(A,C),(C,B)]
    for i in (1,2):
        x,y=spine[i-1:i+1]
        outer_edges.extend([(x,y),(y,C),(x,ears[i-1]),(ears[i-1],y)])
    arcs.extend(directed(e,outer,j) for j,e in enumerate(outer_edges))
    tail=[]
    for i in range(3,7):
        x,y=spine[i-1:i+1]
        tail.extend([(x,y),(y,C)])
        if i<6:
            tail.extend([(x,ears[i-1]),(ears[i-1],y)])
    arcs.extend(directed(e,inner,j) for j,e in enumerate(tail))
    types=[k for k in range(4) if support>>k&1]
    pattern=types+[types[bulk]]*(INNER_PAGES-len(types))
    for p,k in zip(pages,pattern):
        arcs.extend([directed((spine[5],p),k,0),directed((p,spine[6]),k,1)])
    return arcs


def bfs(adj,s):
    d=[None]*len(adj)
    d[s]=0
    todo=deque([s])
    while todo:
        u=todo.popleft()
        for v in adj[u]:
            if d[v] is None:
                d[v]=1+d[u]
                todo.append(v)
    return d


def check_structure(arcs):
    # Reverse this construction to obtain a perfect elimination order.
    # Start at the edge wu, and attach every vertex to a clique of size >=2.
    order=[0,17]+list(range(16,0,-1))+list(range(18,27))+list(range(27,132))
    edges={tuple(sorted(edge)) for edge in arcs}
    assert len(arcs)==len(edges) and len(set(order))==len(order)==132
    done=set(order[:2])
    assert (0,17) in edges
    for x in order[2:]:
        earlier={y for y in done if tuple(sorted((x,y))) in edges}
        assert len(earlier)>=2
        assert all(tuple(sorted((y,z))) in edges for y in earlier for z in earlier if y!=z)
        done.add(x)


def score(witness):
    arcs=core(*witness)
    check_structure(arcs)
    adj=[[] for _ in range(132)]
    for a,b in arcs:
        adj[a].append(b)
    d=[bfs(adj,x) for x in range(132)]
    w,u=0,17
    assert d[w][u]==LENGTH
    A=sum(1+k for k in d[w] if k is not None)+sum(1+row[u] for row in d if row[u] is not None)
    W=sum(k for row in d for k in row if k is not None)
    strong=all(k is not None for row in d for k in row)
    return strong,A,W


if __name__=='__main__':
    strong=score((6563,4915,9,1))
    witness=score((26179,273,9,0))
    print('core (strong,A,W)',strong,witness)
    assert strong[:2]==(True,6586) and witness[:2]==(False,6663)
    n,m=132,OUTER_PAGES
    distance_bound=35
    value=(LENGTH+2)*m*(m-1)+m*witness[1]+witness[2]
    upper_full=(LENGTH+2)*m*(m-1)+m*strong[1]+distance_bound*n*(n-1)
    upper_short=(LENGTH+1)*m*(m-1)+2*n*m*distance_bound+distance_bound*n*(n-1)
    print('vertices',n+m,'W(witness)',value,'strong upper bounds',upper_full,upper_short)
    assert value>max(upper_full,upper_short)
    import sys
    if '--full' in sys.argv[1:]:
        adj=[[] for _ in range(n+m)]
        for x,y in core(26179,273,9,0):
            adj[x].append(y)
        for p in range(n,n+m):
            adj[17].append(p)
            adj[p].append(0)
        direct=sum(sum(k for k in bfs(adj,x) if k is not None) for x in range(n+m))
        print('full graph BFS',direct)
        assert direct==value
