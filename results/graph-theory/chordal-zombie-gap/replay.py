from collections import deque, defaultdict
from itertools import combinations

def instance():
    # 0,1,2 central; each of the three subsequent triples consists of
    # root, child with smaller singleton support, larger singleton support.
    edges=set(combinations(range(3),2))
    for r in range(3):
        x=3+3*r
        a,b=[i for i in range(3) if i!=r]
        edges.update(((a,x),(b,x),(x,x+1),(x,x+2),(a,x+1),(b,x+2)))
    return edges

def verify_dominating(A, n):
    def dominates(S):
        return len(S | set().union(*(A[i] for i in S))) == n
    assert dominates(set(range(3)))
    assert not any(dominates(set(q)) for q in combinations(range(n),2))

def bfs(A, x):
    D={x:0}; todo=deque([x])
    while todo:
        t=todo.popleft()
        for y in A[t]-D.keys():
            D[y]=D[t]+1; todo.append(y)
    return D

def threshold(A, k, zombie):
    # Action-level attractor: even phase is pursuer's turn, odd phase is
    # survivor's reply to a noncapturing move. Winning terminal T records
    # hitting the budget; losing terminal F records pursuer capture.
    S0=[(0,z,s,0) for z in A for s in A if z!=s]
    T='TARGET'
    F='CAPTURE'
    D={x:bfs(A,x) for x in A}
    rev=defaultdict(list); count={}; todo=deque(S0); seen=set(S0)
    while todo:
        state=todo.popleft()
        turn,z,s,m=state
        if turn==0:
            moves={x for x in A[z] if D[x][s]==D[z][s]-1} if zombie else A[z]|{z}
            out={F if x==s else (1,x,s,m) for x in moves}
        else:
            after=m|(1<<s)
            out={T} if after.bit_count()>=k else {
                (0,z,x,after) for x in (A[s]|{s})-{z}}
        count[state]=len(out)
        for x in out:
            rev[x].append(state)
            if x not in seen and x not in (T,F):
                seen.add(x); todo.append(x)
    win={T}; todo=deque([T])
    while todo:
        rank=todo.popleft()
        for p in rev[rank]:
            count[p]-=1
            if p not in win and (p[0]==1 or count[p]==0):
                win.add(p); todo.append(p)
    return [z for z in A if any((0,z,s,0) in win for s in A if z!=s)]

E=instance(); n=12; A={x:set() for x in range(n)}
for x,y in E: A[x].add(y); A[y].add(x)
verify_dominating(A,n)
peo=[4,5,7,8,10,11,3,6,9,0,1,2]
for i,x in enumerate(peo):
    assert all(v in A[u] for u,v in combinations(A[x].intersection(peo[i+1:]),2))
for zombie in (False,True):
    assert threshold(A,2,zombie)==list(range(n))
    exceptions=threshold(A,3,zombie)
    assert not set(range(3)).intersection(exceptions)
    print('zombie' if zombie else 'cop', 'value 2; starts allowing 3 damage:', exceptions)
print('Chordality and connected domination number 3 verified.')
