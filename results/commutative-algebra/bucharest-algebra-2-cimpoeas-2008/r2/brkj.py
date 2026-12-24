import sys; sys.path.insert(0,'.')
from satfam2 import solve2, pc
from brk import cyc
TMP='$TMPDIR'
def closers(F,r,j):
    # elements: j up-steps (opener with multiplicity j); non-elements: closer. cyclic matching.
    seq=[F>>i&1 for i in range(r)]
    stack=[]; cl=0; done=set()
    for t in range(2*r):
        i=t%r
        if seq[i]:
            if t<r: stack.extend([i]*j)
        else:
            if stack and i not in done:
                stack.pop(); done.add(i); cl|=1<<i
    return cl
if __name__=="__main__":
    for (w,j) in [(4,2),(5,2),(6,2),(6,3),(5,1),(7,1)]:
        r=(j+1)*w+1; t=w+1
        M=cyc(r,w,t)
        CL={F:closers(F,r,j) for F in M}
        res=solve2(M,t,TMP,lambda F,G: G&CL[F]==0)
        print(w,j,'bracket-j',('SAT' if isinstance(res,list) else res),flush=True)
