"""Generate new primal corner records by batched CUDA feasibility projection."""
import time
import numpy as np
import torch as T
from cover import corner_level,partition
from propose import frame,pack,save,cpu_groups,FullSDP
from verify import certify,TRIPLES
T.set_default_dtype(T.float64)
assert 'RTX PRO 6000' in T.cuda.get_device_name()
def gpu(a):return T.as_tensor(a,device='cuda',dtype=T.float64)
L=np.eye(4)[np.array(TRIPLES).ravel()].T
J=np.kron(np.eye(len(TRIPLES)),np.ones((3,3))/3)
def maps(k):
    r=k@L.T@np.linalg.pinv(L@k@L.T)
    return gpu(k-r@L@k),gpu(r)
P0,H0=maps(J);P1,H1=maps(np.eye(len(J))-J)
I=T.eye(3,device='cuda').reshape(1,1,3,3)
def affine(z,E):
    n=len(z)
    z=z.reshape(n,-1,9); E=E.reshape(n,4,9)
    # The scalar coordinate is trace/3. Flattening leaves the trace-free part
    # in the physical Hilbert-Schmidt metric.
    s=z[:,:,[0,4,8]].mean(-1,keepdim=True);es=E[:,:,[0,4,8]].mean(-1,keepdim=True)
    identity=I.reshape(1,1,9)
    return ((P0@s+H0@es)*identity+P1@(z-s*identity)+H1@(E-es*identity)).reshape(n,-1,3,3)
def project(z):
    w,v=T.linalg.eigh(z)
    return (v*w.clamp_min(0).unsqueeze(-2))@v.mT
def run():
    start=time.monotonic()
    leaves,keys,_=partition()
    print('ADAPTIVE_DEVICE',T.cuda.get_device_name(),'dtype',T.get_default_dtype(),'leaves',len(leaves),'keys',len(keys),flush=True)
    archive={};cpu=FullSDP(4);repairs=0;steps_count={}
    for i in range(0,len(keys),32):
        batch=keys[i:i+32]
        E=gpu(np.stack([frame(k) for k in batch]))
        # The lowest corner class includes nearly flagged trines.
        levels=np.array([float(corner_level(k)) for k in batch])
        overshoot=np.where(levels<.85,.00075,.0025)
        w=gpu(levels+overshoot).reshape(-1,1,1,1)
        target=w*E+(1-w)*E.diagonal(dim1=-2,dim2=-1).sum(-1)[:,:,None,None]*I/3
        z=T.zeros((len(batch),len(J),3,3),device='cuda')
        pending=set(range(len(batch)));previous=0
        for steps in (120,480,1600):
            for _ in range(steps-previous):
                cone=project(z)
                y=affine(2*cone-z,target)
                z+=y-cone
            previous=steps
            values=y.reshape(-1,len(TRIPLES),3,3,3).cpu().numpy()
            for j in sorted(pending):
                key=batch[j];record=pack(zip(TRIPLES,values[j]))
                try:certify(key,record)
                except AssertionError:continue
                pending.remove(j)
                archive[','.join(map(str,key))]=record
                steps_count[steps]=steps_count.get(steps,0)+1
            if not pending:break
        for j in pending:
            key=batch[j];record=pack(cpu_groups(cpu,frame(key)));certify(key,record)
            archive[','.join(map(str,key))]=record
            repairs+=1
        if i%128==0:print('ADAPTIVE_PROGRESS',len(archive),'fallbacks',repairs,flush=True)
    save(archive)
    print('ADAPTIVE_COMPLETE',len(archive),'CUDA accepted',steps_count,'Clarabel repairs',repairs,'seconds',round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':run()
