# Encoding B (no normal form, OR-tools CP-SAT): sdepth(P) >= d iff all of P is partitioned by
# intervals [F,G] with G in P, |G| >= d (any F subset of G). Exact cover of every element of P.
# Usage: solveB_cpsat.py GRAPHFILE DOFF OUTFILE (DOFF integer: d = gamma+DOFF; DOFF=B: d = colon bound B(G)) [TIMELIMIT] [WORKERS]
import sys, time; sys.path.insert(0,__file__.rsplit('/',1)[0])
from ortools.sat.python import cp_model
from poset import *
def test(n,E,d,tl,w):
    P=poset(n,E); cover={H:[] for H in P}; var=[]
    mdl=cp_model.CpModel()
    for G in P:
        if pc(G)<d: continue
        F=G
        while True:
            v=mdl.NewBoolVar(''); j=len(var); var.append((F,G,v)); X=G&~F; Y=X
            while True:
                cover[F|Y].append(v)
                if Y==0: break
                Y=(Y-1)&X
            if F==0: break
            F=(F-1)&G
    for H,l in cover.items():
        if not l: return 'UNSAT(trivial)',None
        mdl.AddExactlyOne(l)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=w
    st=s.Solve(mdl)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        return 'SAT',[(F,G) for F,G,v in var if s.Value(v) and F!=G or (s.Value(v) and F==G and pc(G)<d)]
    if st==cp_model.INFEASIBLE: return 'UNSAT',None
    return 'UNKNOWN',None
gf,doff,out=sys.argv[1],sys.argv[2],sys.argv[3]
import colon
tl=float(sys.argv[4]) if len(sys.argv)>4 else 600; w=int(sys.argv[5]) if len(sys.argv)>5 else 4
fo=open(out,'w')
for line in open(gf):
    n,E=parse(line); g=len(indsets(n,E)); gam=gamma(n,g); d=colon.bound(n,E)[2][0] if doff=='B' else gam+int(doff); t=time.time()
    res,sol=test(n,E,d,tl,w)
    print(n,[(u+1,v+1) for u,v in E],'g',g,'gamma',gam,'d',d,res,'%.1fs'%(time.time()-t),flush=True)
    if sol is not None:
        fo.write('G %d %d %s D %d K %d %s\n'%(n,len(E),' '.join('%d %d'%e for e in E),d,len(sol),' '.join('%d:%d'%s for s in sol))); fo.flush()
