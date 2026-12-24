import sys, itertools
sys.path.insert(0,'.')
from nsg import NS
g=[int(x) for x in sys.argv[1:]]
for i,gi in enumerate(g):
    others=[x for j,x in enumerate(g) if j!=i]
    O=NS(others) if __import__('math').gcd(*others)==1 else None
    for k in range(1,200):
        x=k*gi
        # representation of x in others (search)
        def rep(x, idx):
            if x==0: return []
            if idx==len(others): return None
            for c in range(x//others[idx],-1,-1):
                r=rep(x-c*others[idx], idx+1)
                if r is not None: return [c]+r if r else [c]+[0]*(len(others)-idx-1)
            return None
        r=rep(x,0)
        if r is not None:
            print(gi,'*',k,'=',dict(zip(others,r))); break
