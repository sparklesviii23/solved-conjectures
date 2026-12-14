from polish import *
from pathlib import Path
problem=load(float(sys.argv[1]))
prefix='h'+sys.argv[1].split('.')[1]
for j in [44,42,45,48,51,39,-1]:
    seed=prefix+('_'+str(j) if j>=0 else '')
    if not Path(seed+'.npz').exists():continue
    data=np.load(seed+'.npz')
    if data['z'][-1]<=0:continue
    polish(problem,seed+'.npz',seed+'p',.65,1e-10,15)
