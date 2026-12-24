import sys; sys.path.insert(0,'.')
from satfam2 import solve2, pc
from brk import cyc, unmatched
TMP='$TMPDIR'
def consec(F,G,r):
    U=unmatched(F,r); V=G&~F
    if V&~U: return False
    us=[i for i in range(r) if U>>i&1]; q=len(us); m=pc(V)
    if m==0 or m==q: return True
    inV=[(V>>u)&1 for u in us]
    # cyclically consecutive block of ones
    changes=sum(1 for i in range(q) if inV[i]!=inV[(i+1)%q])
    return changes==2
for w in range(3,8):
    r=2*w+1; t=w+1
    M=cyc(r,w,t)
    res=solve2(M,t,TMP,lambda F,G: consec(F,G,r))
    print(w,'consecutive-unmatched',('SAT' if isinstance(res,list) else res),flush=True)
