"""Re-evaluate saved scores directly on the displayed cost matrices, in floating point."""
from pathlib import Path
import numpy as np
import psd,average,learn
from triples import P,gram
from features import expand,tr
root=Path(__file__).resolve().parent
sibling=root.parent/'qutrit-iid-cost-grams'
def run(p,k,training=True):
    d=np.load(p/(k+'.npz'))
    R=d['rows'][d['idx']];C=d['cost'];z=d['z']
    opts=tuple(d['opts'])
    if k=='pilot':G=learn.matrix(R,C,opts,int(d['lvl']))[0]
    else:G=(psd if p==sibling else average).packed(R,C,opts)[0]
    if G.shape[1]!=len(z):G=G[:,d['cols']]
    a=G@z
    print(k,'geometry',len(d['rows']),'rows',len(R),'min',a.min(),'below -1e-7',sum(a<-1.e-7))
    if training:
        print('  stored restricted gap',float(d['gap']))
        assert abs(a.min()-d['gap'])<2.e-6
        return
    assert np.max(abs(a-d['vals']))<2.e-7
    H=np.einsum("nik,krs->nirs",C[:,:12].reshape(-1,3,4),P)
    print("  lowest plane eigenvalue",np.linalg.eigvalsh(H).min(),"max trace normalization residual",abs(tr(H).sum(1)-1.).max())
    j=a.argmin()
    print('  coordinates',R[j],'overlaps and determinant',np.array(gram(R[j])))
    print('  cost',C[j])
    assert len(R)==1138 and a.min()<-1.e-3
    assert sum(a<-1.e-7)==(43 if p==sibling else 119)
if __name__=="__main__":
    for k in ('pilot','cones','dense','a1'):run(sibling,k)
    run(sibling,'fresha',False)
    run(root,'base')
    run(root,'fresh',False)
    print("PASS floating replay only")
