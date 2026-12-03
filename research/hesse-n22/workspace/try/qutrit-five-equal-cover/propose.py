"""Fit real rational ternary blocks from either a CUDA or a Clarabel proposal."""
from pathlib import Path
import gzip,itertools,json,sys
import numpy as np
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'qutrit-disproof-hunt'))
from full_sdp import FullSDP, B as BASIS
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
def cpu_groups(s,E):
    v,sol=s.solve(E,details=True);x=np.array(sol.x)
    assert np.isfinite(v)
    I=np.eye(3)
    for k,t in enumerate(s.tr):
        a=17*k;m=x[a];z=[m*I/3+np.einsum('k,kij->ij',x[a+j:a+j+8],BASIS[1:]) for j in (1,9)]
        yield t,z+[m*I-sum(z)]
    for k,(a,b) in enumerate(s.pr):
        j=s.oP+9*k;m=x[j];z=m*I/3+np.einsum('k,kij->ij',x[j+1:j+9],BASIS[1:])
        yield (a,b,b),[z,(m*I-z)/2,(m*I-z)/2]
    for a in range(4):yield (a,a,a),[x[s.oS+a]*I/3]*3
def save(out):
    (p/'corners.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':'),sort_keys=True).encode(),mtime=0))
def main():
    s=FullSDP(4);out={}
    for key in partition()[1]:
        group=pack(cpu_groups(s,frame(key)))
        certify(key,group)
        out[','.join(map(str,key))]=group
    save(out)
    print('CPU corner proposals',len(out),flush=True)
if __name__=='__main__':main()
