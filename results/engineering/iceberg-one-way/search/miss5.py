import numpy as np, miss2 as M
from sym import *
D=15; bad=5; nm=idx([n for n in range(2,D+1) if n!=bad]); E=M.E
for DD in (17,):
    nm=idx([n for n in range(2,DD+1) if n!=bad]); r=M.imp(E,nm); E=r[3]; print(DD,len(nm),'m %.4f'%r[1],'min|g|/s grid %.4f'%r[2],'fine %.4f'%crit(r[0],nm,2400,1400),flush=True)
np.savez('miss_5.npz',c=r[0],nm=np.array(nm))
