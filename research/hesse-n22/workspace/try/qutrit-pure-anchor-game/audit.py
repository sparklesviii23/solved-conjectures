from constrained import *
from pathlib import Path
for f in sorted(Path('.').glob('p*.npz')):
    d=np.load(f)
    t=d['a']+d['b'];w,r,A=d['u'],d['r'],d['A']
    a,b,u,q=val(d['x'],t,view=True)
    np.testing.assert_allclose(q,r,atol=1.e-10)
    np.testing.assert_allclose(u,w,atol=1.e-10)
    E=np.diag([0,a,b])+r[1:].T@(w[:,None]*r[1:].conj())-I
    err=np.linalg.norm(E)
    assert err<1.e-10 and b>=-1.e-10 and a>=b-1.e-10
    assert np.linalg.norm(np.einsum('tij,tj->ti',A[1:],r[1:]))<1.e-7
    assert np.min(np.linalg.eigvalsh(A))>-1.e-6
    assert abs(np.trace(A,axis1=-1,axis2=-2).sum()-6)<1.e-7
    L=game.game(r,range(6) if f.stem.endswith('a') else [0],al=(1-.79313)/3)[0][-1]
    assert abs(L-d['s'][-1])<2.e-6
    print(f.stem,'residual',err,'min weight',min(w),'best gap',L)
