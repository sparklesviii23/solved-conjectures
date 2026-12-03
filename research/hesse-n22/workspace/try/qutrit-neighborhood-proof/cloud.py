"""Run from notebook/project parent with the three proof folders and original cases archive."""
import itertools, json, subprocess, sys
from pathlib import Path
from fractions import Fraction
import torch as T

here=Path(__file__).resolve().parent
device=T.cuda.get_device_name()
assert 'RTX PRO 6000' in device
print('GPU_DEVICE',device,flush=True)
def z(x):
    return T.view_as_complex(T.tensor(x,device='cuda',dtype=T.float64).contiguous())
def project(x):
    x=x/T.linalg.vector_norm(x,dim=-1,keepdim=True)
    return x.unsqueeze(-1)*x.conj().unsqueeze(-2)
T.manual_seed(20261202)
for case in '26 8 15 30 11 28 9 4 22 19 14'.split():
    cmd=[sys.executable,'-IS',str(here/'verify_tube.py'),case]
    line=subprocess.check_output(cmd,cwd='/tmp',text=True).splitlines()[-1]
    print(line,flush=True)
    rho=float(Fraction(line.split()[-1]))
    p=here.parent/('qutrit-irreducible-frame-proof/certificate.json' if case=='15' else f'qutrit-ten-frame-proof/{case}.json')
    cert=json.loads(p.read_text())
    r=z(cert['r'])
    c=T.tensor(cert['c'],device='cuda',dtype=T.float64)
    I=T.eye(3,device='cuda',dtype=r.dtype)
    X=c.sqrt()[:,None]*r
    delta=T.randn((64,*X.shape),device='cuda',dtype=r.dtype)
    delta=delta/delta.abs().amax(dim=(1,2),keepdim=True)
    X=X+rho*c.min().sqrt()*delta/12
    eig,U=T.linalg.eigh(X.mT@X.conj())
    X=((U*eig.rsqrt().unsqueeze(-2))@U.mH@X.mT).mT
    weights=X.abs().square().sum(-1)
    rays=X/weights.sqrt().unsqueeze(-1)
    displacement=max(float((weights-c).abs().max()),float(T.linalg.vector_norm(rays-r,dim=-1).max()))
    assert displacement<rho and (X.mT@X.conj()-I).abs().max()<1e-12
    Q=I-project(rays)
    M=T.zeros_like(Q)
    for t,choices in zip(itertools.combinations(range(len(c)),3),cert['rows']):
        X=rays[:,list(t)].mT
        mass=weights[:,list(t)].prod(-1)*T.linalg.det(X).abs().square()
        for k,w,v in choices:
            weight=(mass*w/sum(entry[1] for entry in choices))[:,None,None]
            if k==162:
                u,_,vh=T.linalg.svd(X)
                P=project((u@vh).mT)
                for j,i in enumerate(t):
                    M[:,i]+=weight*P[:,j]
            else:
                a,b,d=[t[(k//54+j)%3] for j in range(3)]
                B=project(Q[:,a]@z(v))
                M[:,b]+=weight*B
                M[:,d]+=weight*(Q[:,a]-B)
    worst=float(T.linalg.eigvalsh(Q@M@Q/weights[:,:,None,None]).max())
    assert worst<1/12
    print('GPU_TUBE',case,64,displacement,worst,flush=True)
print('NEIGH_DONE',flush=True)
