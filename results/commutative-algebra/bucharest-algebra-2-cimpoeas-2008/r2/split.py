# best min-top obtainable by recursive splitting on variables (exploratory)
import sys
from functools import lru_cache
sys.setrecursionlimit(10000)
def fam(r,w,maxsize):
    out=[]
    for m in range(1<<r):
        if bin(m).count('1')>maxsize: continue
        pts=[i for i in range(r) if m>>i&1]
        if not pts: continue
        ok=all(((pts[(k+1)%len(pts)]-pts[k])%r or r)<=w for k in range(len(pts)))
        if ok: out.append(m)
    return frozenset(out)
def run(r,w,target):
    # only sets of size<=target matter: sets of size>=target are singletons OK.
    U=fam(r,w,target)
    full=(1<<r)-1
    memo={}
    def v(M,R):
        # M: frozenset of masks within R ; returns best min-top (capped at target)
        if not M: return 99
        mn=min(bin(m).count('1') for m in M)
        if mn>=target: return 99
        key=(M,R)
        if key in memo: return memo[key]
        best=mn
        for x in range(r):
            if not R>>x&1: continue
            b=1<<x
            M0=frozenset(m for m in M if not m&b)
            M1=frozenset(m^b for m in M if m&b)
            K=M0&M1
            R2=R&~b
            # parts: K +1 ; M0-K ; M1-K +1   (sizes of sets in M1 measured without x so +1)
            val=min(v(K,R2)+1 if K else 99, v(M0-K,R2) if M0-K else 99, v(M1-K,R2)+1 if M1-K else 99)
            # sets in M1-K: their true size is +1, singleton bound handled by +1
            if val>best: best=val
            if best>=target: break
        memo[key]=best
        return best
    # top-level: sets of size exactly target count; we need min top >= target (v measures |G| within R)
    return v(U,full)
for (w,j) in [(3,1),(4,1),(5,1),(4,2)]:
    r=(j+1)*w+1; d=w+1
    print(w,j,r,'d',d,'split-best',min(run(r,w,d),99),flush=True)
