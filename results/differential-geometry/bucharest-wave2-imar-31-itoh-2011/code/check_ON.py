"""Replays: theta example of Itoh-Vilcu; toggle lemma (orientable strip + any
toggle = strip); O(G) < N(G) on random graphs; test of paper's Lemma 5.1 in the
non-orientable case."""
import random, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ribbon import *
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)

# theta graph, planar frame
edges=[(0,1),(0,1),(0,1)]
rot=[[(0,0),(1,0),(2,0)],[(0,1),(2,1),(1,1)]]
print("theta planar frame: faces of all signatures")
for s in itertools.product((0,1),repeat=3):
    print(" s=",s,"faces=",faces(2,edges,rot,list(s)),"orientable=",is_orientable(2,edges,s))

viol_toggle=0; viol_ON=0; viol_51=0; tests=0; rows=[]
for trial in range(400):
    nv=random.randint(1,6)
    degs=random.choice([(3,),(3,4),(3,4,5),(4,)])
    edges=random_graph(nv,degs)
    m=len(edges)
    if m>12: continue
    q=m-nv+1
    rot=random_rot(nv,edges)
    br=set(bridges(nv,edges))
    nb=[e for e in range(m) if e not in br]
    O=N=0
    strips=[]
    for bits in itertools.product((0,1),repeat=len(nb)):
        s=[0]*m
        for e,b in zip(nb,bits): s[e]=b
        if faces(nv,edges,rot,s)==1:
            strips.append(s)
            if is_orientable(nv,edges,s): O+=1
            else: N+=1
    tests+=1
    if q>=1 and not O<N: viol_ON+=1; print("O<N violated",edges,O,N)
    for s in strips:
        ori=is_orientable(nv,edges,s)
        for e in nb:
            t=s[:]; t[e]^=1
            f=faces(nv,edges,rot,t)
            if ori and f!=1: viol_toggle+=1
            if (not ori) and s[e]==0 and f!=1: viol_51+=1
    rows.append((nv,m,q,len(br),O,N))
print("graphs tested:",tests)
print("toggle-lemma violations (orientable strips):",viol_toggle)
print("O<N violations with q>=1:",viol_ON)
print("Lemma 5.1-type failures for NON-orientable strips (toggle unswitched edge -> not strip):",viol_51)
print("sample (n,m,q,#bridges,O,N):",rows[:25])
print("max O/N ratio over graphs with O>0:",max((O/N,(a,b,c,d)) for a,b,c,d,O,N in rows if O>0))
