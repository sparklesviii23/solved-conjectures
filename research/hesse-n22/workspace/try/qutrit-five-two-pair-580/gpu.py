"""Full five-label feasibility solver at all corners of the interpolation box."""
from pathlib import Path
import math, gzip, json, time
import numpy as np
import torch as T
from geometry import effects, VERTICES, CORNER_LEVEL
from verify import TRIPLES, choose_alpha
from pack import pack

T.set_default_dtype(T.float64)
assert 'RTX PRO 6000' in T.cuda.get_device_name()
def gpu(a):return T.as_tensor(a,device='cuda',dtype=T.float64)
L=np.eye(5)[np.array(TRIPLES).ravel()].T
J=np.kron(np.eye(len(TRIPLES)),np.ones((3,3))/3)
def maps(k):
    r=k@L.T@np.linalg.pinv(L@k@L.T)
    return gpu(k-r@L@k),gpu(r)
P0,H0=maps(J);P1,H1=maps(np.eye(len(J))-J)
I=T.eye(3,device='cuda').reshape(1,1,3,3)
def affine(z,E):
    n=len(z)
    z=z.reshape(n,-1,9); E=E.reshape(n,5,9)
    # The scalar coordinate is trace/3. Flattening leaves the trace-free part
    # in the physical Hilbert-Schmidt metric.
    s=z[:,:,[0,4,8]].mean(-1,keepdim=True);es=E[:,:,[0,4,8]].mean(-1,keepdim=True)
    identity=I.reshape(1,1,9)
    return ((P0@s+H0@es)*identity+P1@(z-s*identity)+H1@(E-es*identity)).reshape(n,-1,3,3)
def project(z):
    w,v=T.linalg.eigh(z)
    return (v*w.clamp_min(0).unsqueeze(-2))@v.mT

def frame(vertex):
    packed=effects(tuple(map(float,vertex)),math.sqrt)
    return np.array([[[x,p,q],[p,y,r],[q,r,z]] for x,y,z,p,q,r in packed])

def run():
    batch=len(VERTICES)
    E=gpu(np.stack([frame(v) for v in VERTICES]))
    assert (E.sum(dim=1)-I.reshape(3,3)).abs().amax().item()<1e-12
    w=float(CORNER_LEVEL)+.003
    target=w*E+(1-w)*E.diagonal(dim1=-2,dim2=-1).sum(-1)[:,:,None,None]*I/3
    z=T.zeros((batch,len(J),3,3),device='cuda')
    records=[None]*batch
    pending=set(range(batch));last=0
    start=time.monotonic()
    print('TWO_PAIR_DEVICE',T.cuda.get_device_name(),T.get_default_dtype(),'labels',5,'patterns',len(TRIPLES),'vertices',batch,flush=True)
    for steps in (150,600,2000,6000):
        for _ in range(steps-last):
            cone=project(z)
            y=affine(2*cone-z,target)
            z+=y-cone
        values=y.reshape(batch,len(TRIPLES),3,3,3).cpu().numpy()
        accepted=0
        for j in sorted(pending):
            record=pack(zip(TRIPLES,values[j]))
            try:alpha=choose_alpha(VERTICES[j],record)
            except AssertionError:continue
            records[j]=[alpha,record];pending.remove(j);accepted+=1
        print('TWO_PAIR_CUDA',steps,'accepted',accepted,'remaining',len(pending),flush=True)
        if not pending:break
        last=steps
    if pending:raise RuntimeError(f'Uncertified vertices {sorted(pending)}')
    path=Path(__file__).with_name('corners.json.gz')
    path.write_bytes(gzip.compress(json.dumps(records,separators=(',',':')).encode(),mtime=0))
    print('TWO_PAIR_GPU_DONE',batch,'elapsed',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__':run()
