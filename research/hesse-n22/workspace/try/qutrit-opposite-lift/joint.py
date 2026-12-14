"""Fit once, then refine positive late iterates in the same model."""
import sys,os,inspect
from pathlib import Path
import polish
from polish import solver,spherical
s=inspect.getsource(solver.solve)
key='        if err<best:'
assert s.count(key)==1
s=s.replace(key,'''        if it>=36 and f<0 and (it%2==0 or it==45):
            np.savez(os.environ['SAVE']+'_'+str(it),z=Z@z,x=np.concatenate([b.x[:-1]*b.sc for b in blocks]))
'''+key)
exec(s,vars(solver))
v=float(sys.argv[1])
al=(1-v)/3
P=spherical.setup().joint(4,0,al,.4,1/al-2,12,10,6)
solver.solve(P,52,1.e-8)
prefix=os.environ["SAVE"]
seeds=[prefix+'_'+str(j) for j in (44,46,48,50,42,40,45)]
seeds=[seed for seed in seeds if Path(seed+'.npz').exists()]
if seeds:
    b=inspect.getsource(polish.load)
    exec(b[:b.index('    engine=')].replace('load(v)','reuse(P)')+b[b.index('    blocks='):],vars(polish))
    problem=polish.reuse(P)
    for seed in seeds:
        polish.polish(problem,seed+'.npz',seed+'p',.65,1e-10,15)
