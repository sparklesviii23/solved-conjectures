from pathlib import Path
import sys,numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'qutrit-five-global-075'))
from fit import geometry,CENTER
from cloud import gpu,optimize,T
print('DEVICE',T.cuda.get_device_name(),flush=True)
E=geometry(CENTER);vs=[];rs=[]
for x in np.array_split(E,9):
    v,r=optimize(gpu(x),1200)
    vs.extend(v.tolist());rs.extend(r.tolist())
print('GPU_144',min(vs),max(vs),max(rs),flush=True)
