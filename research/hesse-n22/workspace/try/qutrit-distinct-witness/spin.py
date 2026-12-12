"""Full coupling for two output coordinates and symmetric powers of the marked plane."""
from family import *
import family
from math import comb
old=family.raw
def R(w):
    return np.stack((w,np.stack((-w[:,1].conj(),w[:,0].conj()),axis=1)),axis=2)
def powers(U,l):
    # normalized polynomial basis
    z=np.zeros((len(U),l+1,l+1),complex)
    for k in range(l+1):
        for i in range(l-k+1):
            for j in range(k+1):
                z[:,i+j,k]+=np.sqrt(comb(l,k)/comb(l,i+j))*comb(l-k,i)*comb(k,j)*U[:,0,0]**(l-k-i)*U[:,1,0]**i*U[:,0,1]**(k-j)*U[:,1,1]**j
    return z
def radial(u,s,level,n):
    r=R(u)
    x=abs(s)**2
    z=np.sum(abs(u)**2,axis=1)
    for l in range(level+1):
        a=powers(r,l)
        for k in range(-1,l+1):
            h=1-l+2*k
            f=s.conj()**h if h>=0 else s**(-h)
            # scale by approximate maximal magnitude of x^(h/2) (1-x)^(l/2)
            v=(abs(h)+.02)/(abs(h)+l+1.04)
            f=f/(v**(abs(h)/2)*(1-v)**((l+1)/2))
            T=[]
            if k>=0:T.append(r[:,:,0,None]*a[:,None,:,k].conj())
            if k<l:T.append(r[:,:,1,None]*a[:,None,:,k+1].conj())
            if len(T)>1:
                b=np.sqrt(l-k);c=np.sqrt(k+1)
                low=(b*T[0]+c*T[1])/np.sqrt(l+1)/np.maximum(z,1.e-12)[:,None,None]
                low[z<1.e-12]=np.eye(2)/np.sqrt(2) if l==1 else 0
                T=[low,(c*T[0]-b*T[1])/np.sqrt(l+1)]
            def series():
                for j,q in enumerate(T):
                    for t in range(n+1):
                        yield q*(f*(2*x-1)**t)[:,None,None]
            yield (l,k),np.stack(list(series()),axis=1)
def spinraw(VV,deg=3,level=4,n=1):
    yield next(old(VV,deg,0,0))
    V=np.array(VV).reshape((-1,3,3))
    v=V.reshape((-1,3))
    U=np.array([ortho(u) for u in v])
    def args(j):
        a=np.roll(V,-j,axis=1).reshape((-1,3))
        return radial(np.einsum('iab,ia->ib',U.conj(),a),np.sum(v.conj()*a,axis=-1),level,n)
    for (key,a),(key1,b) in zip(args(1),args(2)):
        assert key==key1
        H=herm(a[:,:,None,:,:]@adj(b[:,None,:,:,:]))
        H+=(a[:,:,None,:,:]@adj(a[:,None,:,:,:])+b[:,:,None,:,:]@adj(b[:,None,:,:,:]))/14
        H=(H+H.swapaxes(1,2))*.5
        w=vec(H).transpose(0,3,1,2).reshape(len(V),12,H.shape[1],H.shape[1])
        yield key,w
family.raw=spinraw
if __name__=='__main__':
    from learn import fit
    import sys
    fit(*map(int,sys.argv[1:]))
