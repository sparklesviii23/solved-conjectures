"""Direct pairwise sums on actual unitary resolutions."""
from features import *
def check(n,seed):
    rng=np.random.default_rng(seed)
    q=np.linalg.qr(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))[0]
    q*=np.exp(-1j*np.angle(q[:,:1]))
    p=np.linalg.norm(q,axis=1)**2/3
    x=np.abs(q[:,0])**2/(3*p)
    w=q[:,1:]/np.linalg.norm(q[:,1:],axis=1)[:,None]
    e=np.column_stack([-w[:,1].conj(),w[:,0].conj()])
    R=rng.normal(size=(n,2,2))+1j*rng.normal(size=(n,2,2))
    A=R@R.conj().transpose(0,2,1)
    v=A[:,0,0].real;u=A[:,1,1].real;r=A[:,0,1]
    z=np.zeros(0)
    for i,j in product(range(n),repeat=2):
        c=np.vdot(w[i],w[j]);a=np.vdot(e[i],w[j])
        b=np.vdot(e[j],w[i])
        if i==j:c=1.+0j;a=1;b=-1
        g=(r[i]*a/abs(a),-r[j]*b/abs(b))
        g0,g1=g
        y=np.array([1.,v[i],u[i],g0.real,g0.imag,v[j],u[j],g1.real,g1.imag])
        row=(x[i],x[j],c.real,c.imag)
        W=profile(row,3,6,2,1)
        if not len(z):z=np.zeros(len(W))
        z+=p[i]*p[j]*np.einsum('iab,a,b->i',W,y,y)
    print(n,len(z),'largest identity',abs(z[:81]).max(),'kernel maximum',z[81:].max())
    assert abs(z[:81]).max()<1.e-8 and z[81:].max()<1.e-8
if __name__=="__main__":
    for n in [5,6,8,11]:check(n,42+n)
