"""Complex unrestricted ternary-slot feasibility on all residual weight strata."""
from pathlib import Path
import itertools, math, json, gzip, time, sys
import numpy as np
import torch as T
from domain import strata, shapes
from chart import rows, phases

ROOT=Path(__file__).resolve().parent
TRIPLES=list(itertools.combinations_with_replacement(range(5),3))
PAIRS=list(itertools.combinations(range(3),2))
PHS=phases()
SEED=580750
T.set_default_dtype(T.float64)
T.manual_seed(SEED)
assert 'RTX PRO 6000' in T.cuda.get_device_name(0)
dev='cuda'
def real(x): return T.as_tensor(x,device=dev,dtype=T.float64)
L=np.eye(5)[np.array(TRIPLES).ravel()].T
J=np.kron(np.eye(len(TRIPLES)),np.ones((3,3))/3)
def maps(K):
    R=K@L.T@np.linalg.pinv(L@K@L.T)
    return (real(K-R@L@K).to(T.complex128),real(R).to(T.complex128))
P0,H0=maps(J)
P1,H1=maps(np.eye(len(J))-J)
ID=T.eye(3,device=dev,dtype=T.complex128)
def affine(z,E):
    n=len(z)
    z=z.reshape(n,-1,9); E=E.reshape(n,5,9)
    s=z[:,:,[0,4,8]].mean(-1,keepdim=True);es=E[:,:,[0,4,8]].mean(-1,keepdim=True)
    identity=ID.reshape(1,1,9)
    return ((P0@s+H0@es)*identity+P1@(z-s*identity)+H1@(E-es*identity)).reshape(n,-1,3,3)
def frames(shape,ij):
    a,b=np.array(rows(list(map(float,shape)),math.sqrt)).transpose(1,0,2)
    result=[]
    for i,j in ij:
        v=a+np.array([complex(*PHS[t]) for t in (i,i,0,j,j)])[:,None]*b
        E=v[:,:,None]*v[:,None,:].conj()
        assert np.max(abs(sum(E)-np.eye(3)))<1e-10
        result.append(E)
    return np.array(result)
def pack(group):
    records=[]
    for k,S in enumerate(group):
        m=np.trace(S.sum(axis=0)).real/3
        if m<1e-6: continue
        A=S.copy()/m
        for h in (0,1): A[h]+=np.eye(3)*(1-A[h].trace().real)/3
        A[2]=np.eye(3)-A[0]-A[1]
        l=np.linalg.eigvalsh(A).min()
        mix=max(.00001,(.00003-l)/(1/3-l)) if l<.00003 else .00001
        pair=[]
        for a in A[:2]:
            a=(1-mix)*a+mix*np.eye(3)/3
            vals=[a[0,0].real,a[1,1].real]+[q for h,j in PAIRS for q in (a[h,j].real,a[h,j].imag)]
            pair.append(np.rint(1e9*np.array(vals)).astype('int64').tolist())
        records.append([k,round(m*1e9),*pair])
    return records
def solve(shape,ij,steps,w):
    E=T.as_tensor(frames(shape,ij),device=dev,dtype=T.complex128)
    tr=E.diagonal(dim1=-2,dim2=-1).sum(-1)
    target=w*E+(1-w)*tr[:,:,None,None]*ID/3
    z=T.zeros((len(ij),len(L.T),3,3),device=dev,dtype=T.complex128)
    for it in range(steps):
        l,V=T.linalg.eigh(z)
        cone=(V*l.clamp_min(0).unsqueeze(-2))@V.mH
        y=affine(2*cone-z,target);z+=y-cone
    return (y-cone).abs().amax(dim=(1,2,3)).cpu().numpy(),y.reshape(-1,len(TRIPLES),3,3,3).cpu().numpy()
def main():
    start=time.monotonic()
    report={'seed':SEED,'device':T.cuda.get_device_name(0),'torch':T.__version__,'precision':['float64','complex128'],'strata':[]}
    print('MAP_DEVICE',report['device'],flush=True)
    for k in range(1,len(strata())):
        cases=list(shapes(k))
        if not cases: continue
        ranking=[]
        for shape in cases:
            ij=[(0,0),(3,3),(1,4),(2,8),(5,11),(0,6),(4,7),(9,2)]
            err,_=solve(shape,ij,96,.82)
            ranking.append(float(err.max()))
        index=int(np.argmax(ranking));shape=cases[index]
        # Cover the full phase torus around the hardest representative.
        keys=list(itertools.product(range(12),repeat=2))
        records=[];residuals=[]
        for off in range(0,len(keys),24):
            part=keys[off:off+24]
            err,groups=solve(shape,part,240,.815)
            if max(err)>.0007:err,groups=solve(shape,part,800,.815)
            residuals.extend(err.tolist());records.extend(pack(v) for v in groups)
        blob=gzip.compress(json.dumps(records,separators=(',',':')).encode(),mtime=0)
        (ROOT/f'phase-{k}.json.gz').write_bytes(blob)
        report['strata'].append({'k':k,'shape':list(map(str,shape)),'candidate_residuals':ranking,'residual_max':max(residuals),'vertices':len(keys),'bytes':len(blob)})
        report['seconds']=time.monotonic()-start
        (ROOT/'gpu.json').write_text(json.dumps(report,indent=2))
        print('MAP_STRATUM',k,index,len(records),max(residuals),len(blob),flush=True)
    print('MAP_DONE',round(time.monotonic()-start,2),flush=True)
if __name__=='__main__': main()
