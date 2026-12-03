"""Fit real rational ternary blocks from either a CUDA or a Clarabel proposal."""
from pathlib import Path
import gzip,itertools,json,sys
import numpy as np
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'qutrit-disproof-hunt'))

from verify import certify,TRIPLES
from cover import vectors,partition
def frame(key):
    d,r=vectors(key);F=np.asarray(r)/d
    return F[:,:,None]*F[:,None,:]
def pack(groups):
    output=[];I=np.eye(3)
    for labels,slots in groups:
        order=np.argsort(labels,kind='stable')
        s=np.asarray(slots).real[order]
        m=np.trace(s.sum(axis=0))/3
        if m<5e-7:continue
        # Recover exact equal traces and a scalar slot sum, then move inside PSD.
        s=s/m
        for j in (0,1):s[j]+=I*(1-np.trace(s[j]))/3
        s[2]=I-s[0]-s[1]
        l=np.linalg.eigvalsh(s).min()
        mix=max(1e-5,(2e-5-l)/(1/3-l)) if l<2e-5 else 1e-5
        mass=round(1e12*m)
        pair=[]
        for a in s[:2]:
            a=(1-mix)*a+mix*I/3
            pair.append(np.rint(mass*a[(0,1,0,0,1),(0,1,1,2,2)]).astype('int64').tolist())
        output.append([TRIPLES.index(tuple(sorted(labels))),mass,*pair])
    return output
def save(out):
    (p/'corners.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':'),sort_keys=True).encode(),mtime=0))
