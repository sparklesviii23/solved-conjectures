"""Compare uniform, strongest affine anti-volume, and all determinant prefixes."""
import itertools
from pathlib import Path
import numpy as np
from verify import rotation, F
HERE=Path(__file__).resolve().parent
T=np.array(list(itertools.combinations(range(9),3)))
def scan(name,Y):
    assert np.linalg.norm(Y.conj().T@Y-np.eye(3))<1e-8
    c=np.sum(abs(Y)**2,axis=1)
    A=Y[:,:,None]*Y[:,None,:].conj()
    e=np.linalg.eigvalsh(A[T].sum(1))
    coef=np.column_stack([np.ones(84),-e.sum(1),e[:,0]*e[:,1]+e[:,1]*e[:,2]+e[:,2]*e[:,0],-e.prod(1)])
    D=-coef[:,3]/c[T].prod(1)
    def root(w):
        roots=np.roots(w@coef/w.sum())
        return max(roots.real) if abs(roots.imag).max()<2e-7 else np.nan
    for label,metric in [('D',D),('detS',-coef[:,3])]:
        keys=np.unique(np.round(metric,10))
        cases=[]
        for k in keys:
            weights=metric<=k+1e-10
            value=root(weights)
            if np.isfinite(value):
                cases.append((value,int(weights.sum())))
        best,count=min(cases)
        affine=root(np.maximum(0,1-metric/metric.max()))
        print(f'float {name:12s} {label:4s} uniform {root(np.ones(84)):.8f} affine {affine:.8f} best-prefix {best:.8f} ({count}) leaf {e[:,2].min():.8f} nonreal {len(keys)-len(cases)}')
if __name__=='__main__':
    om=np.exp(2j*np.pi/3)
    H=np.array([np.roll(np.array([0,1,-om**b]),a) for a in range(3) for b in range(3)])/np.sqrt(6)
    scan('Hesse',H)
    for name in ('tau','inherited'):
        scan(name,np.load(HERE.parent/f'qutrit-k6-bridge-proof/trackA_max_{name}.npy'))
    scan('rational',np.array(sum((rotation(F(j,300)) for j in range(3)),[]),float)/np.sqrt(3))
