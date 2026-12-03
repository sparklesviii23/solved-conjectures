"""Generate the direct-sum tetrahedron bridge fixtures for rotations_exact."""
from fractions import Fraction as F
from pathlib import Path
import gzip, json
import numpy as np
from fit_rotations import proposal

def main():
    den=10**15
    points=[1000000]
    while points[-1]<41500000:
        p=points[-1]
        points.append(min(41500000,p*1045//1000,p+800000))
    records=[]
    for p in points:
        t=F(p,10**8)
        w=F(int((F('0.78558330493')+F(7,100)*t*t)*10**12),10**12)
        U,labels,masses,err=proposal(t,float(w),iters=30,tetra=True)
        assert err<1e-11
        weights=np.rint(masses*den).astype(np.int64)
        weights[weights.argmax()]+=den-weights.sum()
        records.append(dict(t=str(t),v=str(w),den=den,labels=labels.tolist(),weights=weights.tolist(),
                            bases=np.rint(np.stack((U.real,U.imag),axis=-1)*den).astype(np.int64).tolist()))
    Path(__file__).with_name('tetra-rotation-simulators.json.gz').write_bytes(
        gzip.compress(json.dumps(records,separators=(',',':')).encode(),mtime=0))

if __name__=='__main__':
    main()
