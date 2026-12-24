import sys,time; sys.path.insert(0,'.')
from satsym import solve_sym, pc
from brk import cyc
from brkj import closers
w=int(sys.argv[1]); j=1; r=2*w+1; t=w+1
TMP='$TMPDIR'%w
t0=time.time()
M=cyc(r,w,t)
CL={F:closers(F,r,j) for F in M}
res=solve_sym(M,t,r,TMP,lambda F,G: G&CL[F]==0,False)
if isinstance(res,list):
    with open(sys.argv[2],'w') as f:
        for F,G in res: f.write('%x %x\n'%(F,G))
    print('w',w,'r',r,'SAT orbits',len(res),'time',round(time.time()-t0))
else: print('w',w,res)
