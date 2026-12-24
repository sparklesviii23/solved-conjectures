import sys; sys.path.insert(0,'.')
from satsym import solve_sym, pc
from brk import cyc
from brkj import closers
TMP='$TMPDIR'
w=int(sys.argv[1]); j=int(sys.argv[2])
r=(j+1)*w+1; t=w+1
M=cyc(r,w,t)
CL={F:closers(F,r,j) for F in M}
res=solve_sym(M,t,r,TMP,lambda F,G: G&CL[F]==0,False)
def desc(F,G):
    full=(1<<r)-1
    U=full&~CL[F]&~F
    # arcs: start right after an unmatched closer
    us=[i for i in range(r) if U>>i&1]
    start=(us[-1]+1)%r
    out=[]
    cur=''
    for k in range(r):
        i=(start+k)%r
        if F>>i&1: cur+='('
        elif U>>i&1:
            out.append(cur+('V' if G>>i&1 else 'u')); cur=''
        else: cur+=')'
    # canonical rotation of arc list
    q=len(out)
    rots=[tuple(out[k:]+out[:k]) for k in range(q)]
    return ' '.join(min(rots))
rows=sorted((pc(F),desc(F,G)) for F,G in res)
for s,d in rows: print(s,d)
