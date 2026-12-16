# Replay: python3 -I od.py N  -- o_j(n), d_j(n) for j=2,3: number of partitions in pre_j(P(n)) (as a set) with odd / distinct parts
import sys, itertools, math
N=int(sys.argv[1])
def parts(n, maxp=None, ok=lambda a: True):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for a in range(min(n,maxp),0,-1):
        if ok(a):
            for r in parts(n-a,a,ok): yield (a,)+r
def pre(l,k): return tuple(sorted((math.prod(c) for c in itertools.combinations(l,k)),reverse=True))
res=[]
for n in range(0,N+1):
    row=[n]
    for k in (2,3):
        odd={pre(l,k) for l in parts(n,None,lambda a:a%2) if len(l)>=k}
        # distinct images: lambda can have at most... just scan all partitions with few repeated parts
        dist=set()
        for l in parts(n):
            if len(l)<k: continue
            # quick reject: a part repeated >= k times gives repeated product when len(l)>k
            if len(l)>k and max(l.count(x) for x in set(l))>=2 and k==2: continue
            im=pre(l,k)
            if len(set(im))==len(im): dist.add(im)
        row+= [len(odd),len(dist)]
    res.append(row); print(*row, 'o2>=d2' if row[1]>=row[2] else 'FAIL2', 'o3>=d3' if row[3]>=row[4] else 'o3<d3', flush=True)
