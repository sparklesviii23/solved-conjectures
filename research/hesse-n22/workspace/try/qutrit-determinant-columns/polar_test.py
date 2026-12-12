"""Independent floating checks at the interior parametrization and both sharp cases."""
import numpy as np
rng=np.random.default_rng(763)
def check(L,d):
    q=np.sqrt(1-d)
    assert np.max(abs(np.diag(L)-q))<1e-14
    G=L.conj().T@L
    assert np.max(abs(np.diag(G)-1))<1e-13
    S=np.sum(abs(G[np.triu_indices(3,k=1)])**2)
    a=4*d*(1-d);b=3*(np.sqrt(2*d*(1-d))-d/2)**2
    assert S>=min(a,b)-2e-13
    return S,a,b
for d in np.linspace(0,1/3,101):
    q=np.sqrt(1-d)
    x=np.array([[q,np.sqrt(d),0],[np.sqrt(d),q,0],[0,0,1.+0j]])
    assert abs(abs(x[:,1]@x[:,0])**2-4*d*(1-d))<2e-13
    assert abs(np.linalg.svd(x[:2,:2],compute_uv=False).mean()-q)<2e-13
    y=np.full((3,3),-np.sqrt(d/2))
    np.fill_diagonal(y,q)
    s,a,b=check(y,d)
    assert abs(s-b)<2e-13 and abs(np.linalg.svd(y,compute_uv=False).mean()-q)<2e-13
print("101 parameters checked on both extremal families")
for i in range(5000):
    d=rng.uniform(0,1/3)
    w=rng.dirichlet([.5,.5,.5])
    u=np.sqrt(np.roll(w,1)+np.roll(w,2))
    L=np.zeros((3,3),complex)
    for k in range(3):
        j,h=(k+1)%3,(k+2)%3
        z=-1 if i%2 else np.exp(2j*np.pi*rng.random())
        L[j,h]=z*np.sqrt(d*w[k])/u[h]
        L[h,j]=z.conjugate()*np.sqrt(d*w[k])/u[j]
    np.fill_diagonal(L,np.sqrt(1-d))
    s,a,b=check(L,d)
    p=np.prod(w/u**2)
    c=np.sum(w*u)/np.prod(u)
    z=np.sqrt(p)*(u.sum()*(1/u).sum()-3)
    test=d*(1-d)*(3+2*c)-2*d*np.sqrt(d*(1-d))*z+d*d*(1-2*p)
    assert s>=test-2e-13 and (i%2==0 or abs(s-test)<2e-13)
print("5000 weighted polar tests checked, 2500 with the worst phase")
print("floating checks passed")
