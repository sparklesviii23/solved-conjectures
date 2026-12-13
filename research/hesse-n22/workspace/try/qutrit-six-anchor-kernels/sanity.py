"""Numerical evaluation over all choices of the marked and two unmarked slots."""
from mixed import *
from itertools import permutations
from functools import lru_cache
import scipy.linalg as la
os.environ.update(VIS="1",ALL="1",CROSS="6",A=".4",B=".6",MIN=".4",MAX=".6",LOC="6")
def test(seed):
    r=np.random.default_rng(seed)
    def draw(n):return r.normal(size=n)+1j*r.normal(size=n)
    F=np.exp((2j*np.pi/6)*np.outer(np.arange(3),np.arange(6)))/np.sqrt(6)
    H0=draw((6,6))
    v=F@la.expm(.025*(H0-H0.conj().T))
    assert np.max(abs(v@v.conj().T-np.eye(3)))<1.e-12
    a=np.linalg.norm(v,axis=0)**2
    assert a.min()>.4 and a.max()<.6
    v=v/np.sqrt(a)
    A=[]
    for j in range(6):
        B=draw((3,2));B-=np.outer(v[:,j],v[:,j].conj()@B)
        A.append(B@B.conj().T/5)
    A=np.array(A)
    W=np.array(list(permutations(range(6),3)))
    V0=v.T[W]
    G0=(V0.conj()@V0.transpose(0,2,1))
    w=a[W]
    labels=[(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]
    @lru_cache(None)
    def evalkey(i,j,t,q,m):
        if t<2:return 0
        y=w[:,0]**i*w[:,1]**j+0j
        for g,(l,h) in enumerate(labels):
            y*=G0[:,l,h]**((m>>(4*g))&15)
        L=A[W[:,t-2]]
        if q:
            b,c=divmod(q-1,3)
            y*=np.einsum('bi,bij,bj->b',V0[:,c].conj(),L,V0[:,b])
        else:y*=L.trace(axis1=1,axis2=2)
        return y.mean()
    def entry(d):return sum(float(y)*evalkey(*k) for k,y in d.items())
    err=0;worst=0;nz=0;ng=0
    for desc,n,cols in stronger(Q(0)):
        if not n:
            if desc[0]=='goal':continue
            err=max(err,abs(entry(cols[0])))
            nz+=1
        else:
            Y=np.zeros((n,n))
            ix=np.tril_indices(n)
            C=np.array([entry(c) for c in cols])
            assert max(abs(C.imag))<2.e-10
            Y[ix]=C.real
            Y=(Y+Y.T)*.5
            worst=min(worst,np.linalg.eigvalsh(Y)[0])
            ng+=1
    print(seed,'weight range',a.min(),a.max(),'zero columns',nz,err,'positive blocks',ng,worst)
    assert err<2.e-10 and worst>-2.e-10
for seed in [42,91]:test(seed)
