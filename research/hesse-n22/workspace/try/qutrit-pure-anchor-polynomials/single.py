from inspectdual import *
from math import prod
@lru_cache(None)
def constraints():
    D,B,L=make()
    return D+B+L
def linear(sign,point):
    vals=[a for i,u in enumerate(point)for a in trig(u,i)]
    vals[6]*=sign
    for A in constraints():
        n=int(len(A)**.5)
        R=np.zeros((n*n,19),complex)
        for k,r in enumerate(A):
            for (p,I,Q),c in r.a.items():
                R[k,I[0]]+=(1j**p)*float(c)*prod(v**a for v,a in zip(vals,Q))
        yield R.reshape((n,n,19))
def svec(R):
    n=len(R)
    T=np.concatenate([np.concatenate([R.real,-R.imag],1),np.concatenate([R.imag,R.real],1)],0)
    i,j,w=sq(len(T))
    return T[i,j]*w[:,None]
def test(sign,x,quiet=False,tol=0.):
    data=inputs(sign,x)
    if not quiet:X=primal(data,500,0)
    else:
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()):X=primal(data,500,0)
    H=matrix(data[0][:,0]*np.where(hm()[0],1.,.5))+np.eye(19)/margin
    R=list(linear(sign,x))
    y=X[:,0]/X[0,0]
    def spec(z):
        return np.array([np.linalg.eigvalsh(A@z)[0]for A in R])
    if not quiet:print('raw',y@H@y,np.round(spec(y),6))
    # Iteratively linearize the negative part of H.
    g=np.vstack((np.eye(19)[0],*(svec(T)for T in R)))
    cones=[cl.ZeroConeT(1)]+[cl.PSDTriangleConeT(2*len(T))for T in R]
    s=cl.DefaultSettings();s.verbose=False
    s.max_iter=200;s.max_threads=1
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=1.e-10
    d,U=np.linalg.eigh(H);B=(U*np.maximum(d,1.e-5))@U.T;C=H-B
    for i in range(80):
        q=cl.DefaultSolver(sp.csc_matrix(B),C@y,sp.csc_matrix(-g),np.r_[-1.,np.concatenate([svec(np.eye(len(T))[:,:,None])[:,0]for T in R])*(-tol)],cones,s).solve()
        z=np.array(q.x);e=z@H@z
        if not quiet and i%20==0:print(i,e,e/(z@z),spec(z).min(),q.status)
        if abs(e-y@H@y)<1.e-9:break
        y=z
    if not quiet:print('fixed',i,e,e/(z@z),np.round(spec(z),6));print(np.round(z,6))
    return e/(z@z),z,spec(z)
if __name__=="__main__":
    for x in [(.4492,.4492,.375,.78125),(.453125,.453125,.3125,.78125)]:
        print(x);test(-1,x)
