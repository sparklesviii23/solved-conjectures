"""Independent floating checks on the trace, derivative and WH identities. No proof input."""
from spectrum import *
def check(seed=413,N=1200):
    rng=np.random.default_rng(seed)
    P=lambda v:np.einsum("...i,...j->...ij",v,v.conj())
    def normal(z):return z/np.linalg.norm(z,axis=-1,keepdims=True)
    err=0.
    def eq(x,y):
        nonlocal err
        err=max(err,np.max(abs(x-y)))
    Ds=np.stack([np.roll(np.diag(om**(np.arange(3)*b)),a,axis=0)for a,b in product(range(3),repeat=2)])
    for it in range(N):
        t=rng.random()*np.pi/9
        V=frame(t)[0]
        v=V[0]
        S=P(v);Q=np.eye(3)-S
        Y=normal(rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)))
        A=P(Y)
        D=A-S
        T=Q@A@Q
        b=1-np.abs(Y@v.conj())**2
        B=b-b.mean()
        K=T-b[:,None,None]*S
        eq(K,(np.eye(3)-2*S)@D@D)
        K-=K.mean(axis=0)
        K2=np.linalg.norm(K)**2
        C=T.mean(axis=0)
        eq(3*K2-4*B@B,K2+36*np.linalg.det(C+S))
        y=Y[0]
        a,b,c=np.abs(y)
        y=y*np.exp(-1j*np.angle(y[0]))
        z=abs(np.einsum('i,gij,j->g',y.conj(),Ds,y))**2-.25
        eq(((a-b)**2-c**2)*((a+b)**2-c**2),4*z[1]/3)
        E=z[3:6]
        eq(np.sum((E-E.mean())**2),6*(a*b*c*abs(np.abs(y)@np.exp(3j*np.angle(y))))**2)
        if it%20==0:
            s=np.linalg.svd(derivative(t),compute_uv=False)**2
            r=3-3*np.cos(3*t+2*np.pi*np.arange(3)/3)
            eq(s[::-1],np.sort([0]*10+[4.5]*20+list(r)*2))
    print("trials",N,"max discrepancy",err)
    assert err<1.e-11
if __name__=="__main__":check()
