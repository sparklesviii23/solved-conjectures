"""Independent numerical audit of both basis rotations, and exploratory SDP samples."""
import numpy as np
rng=np.random.default_rng(202612142)
def check(a,n):
    r0=max(np.roots([(2-a)**2,-10*a*(2-a)+16*a,25*a*a-16*a]))
    r=np.r_[np.sqrt(.24),r0,rng.uniform(np.sqrt(.24),r0,n-2)]
    c=((1+r)/2)**.5;d=((1-r)/2)**.5
    q=np.maximum(0,r0**2-r**2)
    t=a-q
    measure=rng.dirichlet([.25,.25,.25],n)
    measure[:2]=[1,0,0]
    x=q*measure[:,0]/(1+r);y=q*measure[:,1]/(1-r)
    W=np.sqrt(np.stack([x,y,1-x-y],axis=1))*np.exp(2j*np.pi*rng.random((n,3)))
    w0=np.exp(1j*(np.angle(W[:,2])-np.angle(W[:,1])))
    loc=np.sqrt((.1+.5*q)*q/t)
    P=np.zeros((n,3,3,3),complex)
    V=np.stack([np.column_stack([c,d,np.zeros(n)]),np.column_stack([c,-d,np.zeros(n)]),W],axis=1)
    for k in [1,-1]:
        phase=k*w0;T=np.sqrt(t);p=np.sqrt(1-t)
        U=np.stack([np.column_stack([np.ones(n),p,-T*phase])/np.sqrt(2),
                    np.column_stack([np.ones(n),-p,T*phase])/np.sqrt(2),
                    np.column_stack([np.zeros(n),T,p*phase])],axis=1)
        assert np.max(abs(U@U.conj().transpose(0,2,1)-np.eye(3)))<1.e-12
        P+=((1+k*loc)/2)[:,None,None,None]*U[...,None]*U.conj()[:,:,None,:]
    Q=np.eye(3)-V[...,None]*V.conj()[:,:,None,:]
    assert np.max(abs(P.sum(axis=1)-np.eye(3)))<1.e-12
    z=np.linalg.eigvalsh(Q@P@Q)[:,:,-1]
    assert z.max()<=a+1.e-12
    print(n,'triples',a,'max excess',z.max()-a,'endpoint',z[1])
if __name__=='__main__':
    for a in [20687/300000,(1-(1+4*np.cos(np.pi/9))/6)/3,.068958]:check(a,40000)
    from volume import stress
    for x in [.29738,.29,.28,.26,.23,.21,.18,.15,.13,.09913]:
        r=x**.5;c=np.sqrt((1+r)/2);d=np.sqrt((1-r)/2);f=np.sqrt((.29738-x)/(1-r))
        V=np.array([[c,d,0],[c,-d,0],[0,f,np.sqrt(1-f*f)]],complex)
        u,A,w,m=stress(V,np.ones(3),np.ones(1))
        print(x,round((1-u)/3,7),np.linalg.eigvalsh(A)[:,1:].round(5).ravel())
