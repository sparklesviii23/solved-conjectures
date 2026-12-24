# bmatch.py d q: tight case; b-matching test at the bottom of the remainder: can every A in R_{d+2} get q-2 private
# (d+3)-supersets (necessary for intervals [A, A u X], |X| = q-2, to be disjoint)? Max-flow by augmenting paths.
import sys, itertools, os
from collections import deque
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layer import Y
d,q=int(sys.argv[1]),int(sys.argv[2]); n=d+q*(d+1); b=q-2
bm=lambda s: sum(1<<i for i in s)
L=set()
for F in itertools.combinations(range(n),d):
    Fm=bm(F); y=bm(Y(n,F,q))
    for j in (1,2,3):
        for J in itertools.combinations([i for i in range(n) if y>>i&1],j): L.add(Fm|bm(J))
RA=[bm(A) for A in itertools.combinations(range(n),d+2) if bm(A) not in L]
print("n",n,"|R_{d+2}|",len(RA))
idx={}; 
adj=[]
for A in RA:
    nb=[]
    for i in range(n):
        if not A>>i&1:
            B=A|1<<i
            if B not in idx: idx[B]=len(idx)
            nb.append(idx[B])
    adj.append(nb)
# split each A into b copies; Kuhn's algorithm with BFS augmenting paths
left=[adj[i] for i in range(len(RA)) for _ in range(b)]
mB=[-1]*len(idx); mL=[-1]*len(left); flow=0
for s0 in range(len(left)):
    par={}; dq=deque([s0]); end=None
    while dq and end is None:
        x=dq.popleft()
        for B in left[x]:
            if B in par: continue
            par[B]=x
            if mB[B]<0: end=B; break
            dq.append(mB[B])
    if end is None: continue
    B=end
    while True:
        x=par[B]; nxt=mL[x]; mB[B]=x; mL[x]=B
        if x==s0: break
        B=nxt
    flow+=1
print("max b-matching",flow,"needed",b*len(RA), "OK" if flow==b*len(RA) else "HALL FAILS")
