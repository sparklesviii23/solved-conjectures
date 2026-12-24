import sys; sys.path.insert(0,'.')
from satsym import solve_sym, pc
from brk import cyc
from brkj import closers
TMP='$TMPDIR'
for (w,j,refl) in [(4,1,False),(5,1,False),(6,1,False),(7,1,False),(4,2,False),(5,2,False)]:
    r=(j+1)*w+1; t=w+1
    M=cyc(r,w,t)
    CL={F:closers(F,r,j) for F in M}
    res=solve_sym(M,t,r,TMP,lambda F,G: G&CL[F]==0,refl)
    print(w,j,'refl' if refl else '','sym-bracket',('SAT %d orbits'%len(res) if isinstance(res,list) else res),flush=True)
