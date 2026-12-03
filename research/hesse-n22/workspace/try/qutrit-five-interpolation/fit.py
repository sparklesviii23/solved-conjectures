from pathlib import Path
import sys,itertools,json,gzip,math
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'qutrit-disproof-hunt'))
from full_sdp import FullSDP,B
from chart import rows,phases,CENTER
P=list(itertools.combinations_with_replacement(range(5),3))
def geometry(shape):
    a,d=np.array(rows([float(t) for t in shape],math.sqrt)).transpose(1,0,2)
    z=[complex(*p) for p in phases()]
    out=[]
    for s,t in itertools.product(z,repeat=2):
        r=a+np.array([s,s,1,t,t])[:,None]*d
        assert np.max(abs(r.conj().T@r-np.eye(3)))<1e-12
        out.append(r[:,:,None]*r[:,None,:].conj())
    return np.array(out)
def fit(effects):
    S=FullSDP(5);I=np.eye(3);out=[]
    for E in effects:
        v,sol=S.solve(E,details=True);x=np.array(sol.x)
        assert np.isfinite(v)
        groups=[]
        def emit(labels,m,slots):
            if m<5e-5:return
            slots=[A/m for _,A in sorted(zip(labels,slots),key=lambda p:p[0])]
            low=min(float(np.linalg.eigvalsh(A)[0]) for A in slots)
            mix=max(1e-5,(2e-5-low)/(1/3-low)) if low<2e-5 else 1e-5
            vals=[]
            for A in slots[:2]:
                A=(1-mix)*A+mix*I/3
                y=[A[0,0].real,A[1,1].real]+[q for i,j in itertools.combinations(range(3),2) for q in (A[i,j].real,A[i,j].imag)]
                vals.append(np.rint(1e9*np.array(y)).astype(int).tolist())
            groups.append([P.index(tuple(sorted(labels))),round(m*1e9),*vals])
        for k,t in enumerate(S.tr):
            a=17*k;m=x[a];Z=[m*I/3+np.einsum('k,kij->ij',x[a+j:a+j+8],B[1:]) for j in (1,9)]
            emit(t,m,Z+[m*I-sum(Z)])
        for k,(a,b) in enumerate(S.pr):
            j=S.oP+9*k;m=x[j];Z=m*I/3+np.einsum('k,kij->ij',x[j+1:j+9],B[1:])
            emit((a,b,b),m,[Z,(m*I-Z)/2,(m*I-Z)/2])
        for a in range(5):
            m=x[S.oS+a];emit((a,a,a),m,[m*I/3]*3)
        out.append([round(v*1e7),groups])
    return out
if __name__=='__main__':
    data=fit(geometry(CENTER))
    (root/'nodes.json.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
    print('FIT_MIN',min(v for v,g in data)/1e7)
