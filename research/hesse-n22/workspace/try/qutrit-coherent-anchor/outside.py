from validate import *
from scipy.optimize import differential_evolution
def newlaw():
    return np.array([0,-.001058,0,-.023983,0,0,.020252,.018691,0,0,0,0])
def outside(n0=100,seed=774):
    g=np.random.default_rng(seed)
    for it in range(n0):
        c=it%6
        X=g.normal(size=(6,3))+1j*g.normal(size=(6,3))
        if c==0:
            # Arbitrary sixth direction at very low weight around a flagged tetrahedron.
            V=n.F.T[[0,1,2,3,4,0]].copy()*np.sqrt([.5,.5,.5,.5,1,0])[:,None]
            V[5]=normalize(X[5])*10**g.uniform(-5,-1)
            V[:5]+=X[:5]*10**g.uniform(-6,-1)
        elif c==1:
            # Low-weight outliers of a split coordinate frame
            V=np.vstack([I,X[3:]*10**g.uniform(-6,-1)])
        elif c==2:
            V=n.F.T[[0,1,2,3,4,4]].copy()
            a=np.array([.5]*4+[1.,0.])
            j=g.integers(5)
            t=g.random()
            a[5]=t*a[j];a[j]*=1-t;V[5]=V[j]
            V*=np.sqrt(a)[:,None]
            V+=X*10**g.uniform(-5,-1)
        elif c==3:
            V=X.copy()
            V[:4,2]=0.;V[4:,0:2]=0.
            s=g.exponential(size=6)
            V*=np.sqrt(s[:,None])
            if it%12==3:V=V.real+0j
        elif c==4:
            V=g.normal(size=(6,3))+1j*g.normal(size=(6,3))
            V[:4,2]*=.001
            V[4:,:2]*=10**g.uniform(-6,-1)
            V[5]*=10**g.uniform(-3,0)
        else:
            V=X.copy()
            if it%12==5:V=V.real+0j
            V*=10**g.uniform(-2,1,(6,1))
        r,a=frame(V)
        yield 'outer%d'%it,r,a
def run():
    idx=int(sys.argv[1]) if len(sys.argv)>1 else 0
    n0=int(sys.argv[2]) if len(sys.argv)>2 else 240
    rows=outside(n0,774+idx*7907)
    w=newlaw() if len(sys.argv)<4 else weight(sys.argv[3])
    failures=test(w,rows)
    if failures:np.savez('extra%d.npz'%idx,r=np.array([z[1] for z in failures]),a=np.array([z[2] for z in failures]),k=[z[3] for z in failures])
if __name__=='__main__':run()
