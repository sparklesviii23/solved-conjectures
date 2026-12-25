from collections import deque, Counter
from itertools import product,combinations

def graph(edges):
    G={}
    for x,y in edges:
        G.setdefault(x,set()).add(y)
        G.setdefault(y,set()).add(x)
    return G
def bfs(G,v):
    D={v:0}
    Q=deque([v])
    while Q:
        a=Q.popleft()
        for u in G[a]:
            if u not in D: D[u]=D[a]+1;Q.append(u)
    return D
def check(G,all_bad=False):
    D={x:bfs(G,x) for x in G}
    for v in G:
        for w in G[v]:
            for x in G:
                if D[x][v]>=D[x][w]:continue
                for y in G:
                    if D[y][w]<D[y][v] and D[x][y]<D[x][v]+D[y][w]:
                        yield x,v,w,y,D[x][v],D[y][w],D[x][y]
                        if not all_bad:return
def slice_graph(n):
    E=[]
    for i in range(n):
        E.extend([(i,(i+1)%n),('y',n+i),('z',2*n+i),(i,n+i),(i,2*n+i)])
    return graph(E)
if __name__=="__main__":
    for n in (3,5):
        G=slice_graph(n)
        print(n,list(check(G,True))[:7])
