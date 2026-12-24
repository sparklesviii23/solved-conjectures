import sys, random
sys.path.insert(0,'.')
from gen import out
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
for t in range(N):
    n=random.randint(8,22); kind=random.random()
    if kind<0.4:  # random geometric-ish: points on grid, connect close ones
        pts=[(random.random(),random.random()) for _ in range(n)]; r=random.uniform(0.25,0.45)
        E=[(a,b) for a in range(n) for b in range(a+1,n) if (pts[a][0]-pts[b][0])**2+(pts[a][1]-pts[b][1])**2<r*r]
    elif kind<0.7:  # random chordal-ish: subtree intersection
        E=[]; 
        for v in range(1,n):
            nb=random.sample(range(v),min(v,random.randint(1,3))); E+=[(v,w) for w in nb]
    else:
        p=random.uniform(0.15,0.4); E=[(a,b) for a in range(n) for b in range(a+1,n) if random.random()<p]
    out(f"r{t}",n,E)
