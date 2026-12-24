import sys; sys.path.insert(0,'.')
from satfam2 import solve2, pc
TMP='$TMPDIR'
def cyc(r,w,maxs):
    out=[]
    for m in range(1<<r):
        if pc(m)>maxs or m==0: continue
        pts=[i for i in range(r) if m>>i&1]
        if all(((pts[(k+1)%len(pts)]-pts[k])%r or r)<=w for k in range(len(pts))): out.append(m)
    return out
def unmatched(F,r):
    # elements of F = '(' ; others ')'. cyclic matching; return mask of unmatched ')'
    # start the scan right after a point where walk attains its minimum
    seq=[1 if F>>i&1 else -1 for i in range(r)]
    # find start s with all prefix sums from s ... use standard: stack over two passes
    stack=[]; matched=set()
    for t in range(2*r):
        i=t%r
        if seq[i]==1:
            if t<r: stack.append(i)
        else:
            if stack and i not in matched:
                matched.add(i); matched.add(stack.pop())
    U=0
    for i in range(r):
        if seq[i]==-1 and i not in matched: U|=1<<i
    return U
if __name__=="__main__":
 for w in range(3,8):
    r=2*w+1; t=w+1
    M=cyc(r,w,t)
    res=solve2(M,t,TMP,lambda F,G: (G&~F)&~unmatched(F,r)==0)
    print(w,'unmatched-only',('SAT' if isinstance(res,list) else res),flush=True)
