from curvature import *
def local(g):
    ok=g['ok'];B=g['B'][ok]
    q=np.einsum("tjljj->tjl",B).real
    grad=(2/3)*np.einsum('akj,tjlkj->tjla',K.conj(),B).real
    return q,grad
def hess(step=.0002,power=2):
    z,Q=directions()
    ref=get(*rayframe(z),power,True)
    n=len(Q)
    ok=ref['ok'];p=ref['p'][ok];inv=ref['inv'][ok]
    def fields(x):
        g=get(*rayframe(z+x),power,True)
        assert np.array_equal(g['J'][g['ok']],ref['J'][ok])
        return g['c'], g['cm'], g['g0'][g['ok']],local(g)[0][:,:,0]
    obs=[(fields(step*w),fields(-step*w))for w in Q]
    a=np.array([(u[0]+v[0])/(2*step*step)for u,v in obs])
    D,F,R=[np.stack([(u[k]-v[k])/(2*step)for u,v in obs])for k in range(1,4)]
    A=np.diag(a)
    for i,j in combinations(range(n),2):
        x=(Q[i]+Q[j])*step
        A[i,j]=A[j,i]=((get(*rayframe(z+x),power)+get(*rayframe(z-x),power))/(2*step*step)-a[i]-a[j])/2
    T=np.concatenate([F.transpose(1,0,2),ref['variants']['B'][1][ok]],1)
    H=-np.block([[A,-D*.5],[-D.T*.5,np.zeros((27,27))]])-.5*np.einsum('tja,tab,tkb,t->jk',T,inv,T,p,optimize=True)
    q,grad=local(ref)
    C=np.einsum("tjl,tji->tilj",q[:,:,1:],np.eye(9)[ref['J'][ok]]).reshape(len(q),-1,3)
    G=grad[:,:,0]*3
    L=np.concatenate([R.transpose(1,0,2),C],axis=1)-np.einsum("tja,tab,tkb->tjk",T,inv,G)
    S=np.einsum("tja,tab,tkb->tjk",G,inv,G)
    W=np.linalg.pinv(S,rcond=1.e-9)
    B=.5*np.einsum('tja,tab,tkb,t->jk',L,W,L,p,optimize=True)
    V=H+B
    eig,U=np.linalg.eigh(V)
    print(power,step,'equal-trace',np.linalg.eigvalsh(H)[-1],'geometry only',np.linalg.eigvalsh(V[:28,:28])[-1],'bias only',np.linalg.eigvalsh(V[28:,28:])[-1],'joint',np.round(eig[-16:],8),flush=True)
    return z,Q,U[:,-1],V
def finite(z,Q,v,power):
    for h in [.001,.005,.01,.025,.05,.1,.2]:
        r,u=rayframe(z+h*(v[:28]@Q))
        C=pieces(r)
        b=h*v[28:].reshape(-1,3)
        A=C[:,0]+np.einsum('nijk,ni->njk',C[:,1:],b)
        d=np.linalg.eigvalsh(A)[:,1].min()
        win=values(r,u,A,np.ones(len(r)),'M',power,tol=2.e-11)
        print(h,'d',d,'loss',win,'curvature',win/h**2)
if __name__=="__main__":
    for power in [2,1.5,2.5]:
        z,Q,v,H=hess(.0002,power)
        finite(z,Q,v,power)
        np.savez('mode'+str(power),z=z,Q=Q,v=v,H=H)
