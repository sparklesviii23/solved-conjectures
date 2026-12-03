"""Full, unrestricted, five-label CUDA SDP at the starting shape."""
from pathlib import Path
import sys
import numpy as np
p=Path(__file__).resolve().parent
for d in (p.parent/'qutrit-five-interpolation',p.parent/'qutrit-five-global-075',p.parent/'qutrit-disproof-hunt'):
    sys.path.insert(0,str(d))
from fit import geometry
from cloud import gpu, optimize, T
def main():
    E=geometry([.4]*6)
    vs=[];rs=[]
    print('CENTER_DEVICE',T.cuda.get_device_name(),gpu(E).dtype,flush=True)
    for group in np.array_split(E,9):
        v,r=optimize(gpu(group),1200)
        vs+=v.tolist();rs+=r.tolist()
    print('EQUAL_CENTER_144',min(vs),max(vs),max(rs),flush=True)
if __name__=='__main__':main()
