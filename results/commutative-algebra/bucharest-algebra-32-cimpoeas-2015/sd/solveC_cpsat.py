# Encoding C (normal form + beta constraints, CP-SAT): as encoding A, plus the redundant equalities
# #{chosen intervals with |F| = k} = beta_k (k < d), valid for every normal-form partition (result.md §2).
# Usage: solveC_cpsat.py GRAPHFILE DOFF OUTFILE [TIMELIMIT] [WORKERS]
import sys, time; sys.path.insert(0,__file__.rsplit('/',1)[0])
from math import comb
from ortools.sat.python import cp_model
from poset import *
def test(n,E,d,tl,w):
    P=poset(n,E); N=2*n
    al=[sum(1 for H in P if pc(H)==k) for k in range(N+1)]; beta=[]
    for k in range(d): beta.append(al[k]-sum(beta[j]*comb(d-j,k-j) for j in range(k)))
    if min(beta)<0: return 'UNSAT(beta)',None
    m=cp_model.CpModel(); cov={H:[] for H in P if pc(H)<d}; byk=[[] for _ in range(d)]; var=[]
    for G in P:
        if pc(G)!=d: continue
        top=[]; F=G
        while True:
            if F!=G:
                v=m.NewBoolVar(''); var.append((F,G,v)); top.append(v); byk[pc(F)].append(v); X=G&~F; Y=X
                while True:
                    H=F|Y
                    if H!=G: cov[H].append(v)
                    if Y==0: break
                    Y=(Y-1)&X
            if F==0: break
            F=(F-1)&G
        if top: m.AddAtMostOne(top)
    for H,l in cov.items():
        if not l: return 'UNSAT(trivial)',None
        m.AddExactlyOne(l)
    for k in range(d): m.Add(sum(byk[k])==beta[k])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=w
    st=s.Solve(m)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE): return 'SAT',[(F,G) for F,G,v in var if s.Value(v)]
    if st==cp_model.INFEASIBLE: return 'UNSAT',None
    return 'UNKNOWN',None
gf,doff,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
tl=float(sys.argv[4]) if len(sys.argv)>4 else 600; w=int(sys.argv[5]) if len(sys.argv)>5 else 8
fo=open(out,'w')
for line in open(gf):
    n,E=parse(line); g=len(indsets(n,E)); gam=gamma(n,g); d=gam+doff; t=time.time()
    res,sol=test(n,E,d,tl,w)
    print(n,[(u+1,v+1) for u,v in E],'g',g,'gamma',gam,'d',d,res,'%.1fs'%(time.time()-t),flush=True)
    if sol is not None:
        fo.write('G %d %d %s D %d K %d %s\n'%(n,len(E),' '.join('%d %d'%e for e in E),d,len(sol),' '.join('%d:%d'%s for s in sol))); fo.flush()
