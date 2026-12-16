# Replay: python3 -I o3d3.py A B -- exact o_3(n), d_3(n) for A<=n<=B (nonempty images; the empty image counts in both and cancels).
# An image with distinct parts comes from a partition with distinct parts, or with exactly 3 parts.
import sys, itertools, math
A,B=int(sys.argv[1]),int(sys.argv[2])
def parts(n, maxp, ok, distinct):
    if n==0: yield (); return
    for a in range(min(n,maxp),0,-1):
        if ok(a):
            for r in parts(n-a,a-1 if distinct else a,ok,distinct): yield (a,)+r
def pre(l): return tuple(sorted((a*b*c for a,b,c in itertools.combinations(l,3)),reverse=True))
for n in range(A,B+1):
    odd={pre(l) for l in parts(n,n,lambda a:a%2,False) if len(l)>=3}
    dist=set()
    for l in parts(n,n,lambda a:True,True):
        if len(l)>=3:
            im=pre(l)
            if len(set(im))==len(im): dist.add(im)
    for a in range(1,n+1):
        for b in range(1,a+1):
            c=n-a-b
            if 1<=c<=b: dist.add((a*b*c,))
    print(n,len(odd),len(dist),'ok' if len(odd)>=len(dist) else 'FAIL',flush=True)
