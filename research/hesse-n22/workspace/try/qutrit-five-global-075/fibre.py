"""Generate exact rational center, two folding circles and rounded full-SDP simulators."""
from fractions import Fraction as F
import itertools,json,gzip,sys
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'qutrit-disproof-hunt'))
from full_sdp import FullSDP,B
def center():
    for seed in range(5100,5200):
        rng=np.random.default_rng(seed)
        G=[[F(i==j) for j in range(3)] for i in range(5)]
        for _ in range(23):
            i,j=rng.choice(5,2,replace=False);t=F(int(rng.choice([-5,-3,-2,2,3,5])),7)
            c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
            G[i],G[j]=[c*x+s*y for x,y in zip(G[i],G[j])],[c*y-s*x for x,y in zip(G[i],G[j])]
        G.sort(key=lambda row:-sum(x*x for x in row));g=np.array(G,float)
        weights=(g*g).sum(1)
        if min(weights)>.33 and max(weights)<.89 and np.min(-np.diff(weights))>.015:
            return [G[k] for k in (0,1,3,4,2)],seed
    raise ValueError('no eligible interior seed')
def geometries():
    G,seed=center();g=np.array(G,float);proj=[]
    for off in (0,2):
        a=g[off:off+2];w,U=np.linalg.eigh(a@a.T)
        assert np.diff(w).item()>1e-4
        proj.append(np.outer(U[:,1],U[:,1]))
    nodes=[rot*((1-t*t)+2j*t)/(1+t*t) for rot in (1,1j,-1,-1j) for t in (0,4/15,11/19)]
    for i,j in itertools.product(range(12),repeat=2):
        rows=g.astype(complex)
        for off,H,z in zip((0,2),proj,(nodes[i],nodes[j])):
            rows[off:off+2]=(np.eye(2)+(z-1)*H)@rows[off:off+2]
        yield i,j,rows,G,proj
def encode(A):
    A=(1-2e-6)*A+2e-6*np.eye(3)/3
    vals=[A[0,0].real,A[1,1].real]+[q for i,j in itertools.combinations(range(3),2) for q in (A[i,j].real,A[i,j].imag)]
    return np.rint(1e9*np.array(vals)).astype(int).tolist()
def run():
    model=FullSDP(5);I=np.eye(3);nodes={};patterns=list(itertools.combinations_with_replacement(range(5),3))
    for i,j,r,G,proj in geometries():
        v,sol=model.solve(r[:,:,None]*r[:,None,:].conj(),details=True)
        assert np.isfinite(v),(i,j)
        x=np.array(sol.x);blocks=[[0] for _ in patterns]
        def emit(labels,m,slots):
            if m<5e-5:return
            slots=[A/m for _,A in sorted(zip(labels,slots),key=lambda p:p[0])]
            low=min(float(np.linalg.eigvalsh(A)[0]) for A in slots)
            if low<1e-5:
                mix=(1e-5-low)/(1/3-low)
                slots=[(1-mix)*A+mix*I/3 for A in slots]
            blocks[patterns.index(tuple(sorted(labels)))]=[round(1e9*m),encode(slots[0]),encode(slots[1])]
        for k,t in enumerate(model.tr):
            a=17*k;m=x[a];Z=[m*I/3+np.einsum('k,kij->ij',x[a+j:a+j+8],B[1:]) for j in (1,9)]
            emit(t,m,Z+[m*I-sum(Z)])
        for k,(a,b) in enumerate(model.pr):
            j0=model.oP+9*k;m=x[j0];Z=m*I/3+np.einsum('k,kij->ij',x[j0+1:j0+9],B[1:])
            emit((a,b,b),m,[Z,(m*I-Z)/2,(m*I-Z)/2])
        for a in range(5):
            m=x[model.oS+a];emit((a,a,a),m,[m*I/3]*3)
        nodes[f'{i},{j}']=[round(v*1e7),blocks]
    data=dict(frame=[[str(x) for x in row] for row in G],projectors=[np.rint(p*1e12).astype(int).tolist() for p in proj],nodes=nodes)
    (root/'fibre.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
    print('FIBRE_PROPOSALS',min(z[0] for z in nodes.values())/1e7,flush=True)
if __name__=='__main__':run()
