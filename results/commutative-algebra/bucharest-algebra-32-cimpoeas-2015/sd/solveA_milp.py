# Encoding A (normal form, HiGHS MILP via scipy): sdepth(P) >= d iff P_{<d} is partitioned by
# intervals [F,G], G in P, |G| = d.  x_{F,G} binary; sum over intervals containing H = 1 for |H|<d;
# sum_F x_{F,G} <= 1 for each top G.  Usage: solveA_milp.py GRAPHFILE DOFF OUTFILE (DOFF integer: d = gamma+DOFF; DOFF=B: d = colon bound B(G)) [TIMELIMIT]
import sys, time; sys.path.insert(0,__file__.rsplit('/',1)[0])
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
from poset import *
def test(n,E,d,tl):
    P=poset(n,E); Ps=set(P)
    low=[H for H in P if pc(H)<d]; idx={H:i for i,H in enumerate(low)}
    tops=[G for G in P if pc(G)==d]; tid={G:i for i,G in enumerate(tops)}
    if any(pc(H)<d and not any(H&~G==0 for G in tops) for H in low): return 'UNSAT(trivial)',None
    rows=[];cols=[];var=[]
    for G in tops:
        F=G
        while True:
            if F!=G:
                j=len(var); var.append((F,G)); X=G&~F; Y=X
                while True:
                    H=F|Y
                    if H!=G: rows.append(idx[H]); cols.append(j)
                    if Y==0: break
                    Y=(Y-1)&X
                rows.append(len(low)+tid[G]); cols.append(j)
            if F==0: break
            F=(F-1)&G
    nv=len(var)
    if nv==0: return ('SAT',[]) if not low else ('UNSAT(trivial)',None)
    A=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(low)+len(tops),nv)).tocsr()
    lb=np.r_[np.ones(len(low)),np.zeros(len(tops))]; ub=np.ones(len(low)+len(tops))
    r=milp(c=np.zeros(nv),constraints=LinearConstraint(A,lb,ub),integrality=np.ones(nv),bounds=Bounds(0,1),
           options={'time_limit':tl,'disp':False})
    if r.status==0:
        sol=[var[j] for j in range(nv) if r.x[j]>0.5]; return 'SAT',sol
    if r.status==2: return 'UNSAT',None
    return 'UNKNOWN(status %d)'%r.status,None
gf,doff,out=sys.argv[1],sys.argv[2],sys.argv[3]
import colon; tl=float(sys.argv[4]) if len(sys.argv)>4 else 600
fo=open(out,'w')
for line in open(gf):
    n,E=parse(line); g=len(indsets(n,E)); gam=gamma(n,g); d=colon.bound(n,E)[2][0] if doff=='B' else gam+int(doff); t=time.time()
    res,sol=test(n,E,d,tl)
    print(n,[(u+1,v+1) for u,v in E],'g',g,'gamma',gam,'d',d,res,'%.1fs'%(time.time()-t),flush=True)
    if sol is not None:
        fo.write('G %d %d %s D %d K %d %s\n'%(n,len(E),' '.join('%d %d'%e for e in E),d,len(sol),' '.join('%d:%d'%s for s in sol))); fo.flush()
