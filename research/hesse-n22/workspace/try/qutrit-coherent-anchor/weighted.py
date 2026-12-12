from anchors import *
def corrected(r,a,k,d=D,L=.0105,R=.05):
    x=abs(r@r[k].conj())**2
    B=tiltcoef(r,a,k)*d/D
    B[::4]+=a*(L*(3*x-1)+R*(a-a[k]))
    return B
def sample(r,a,sweeps=15,**kw):
    Z=[]
    for i in range(len(r)):
        B=corrected(r,a,i,**kw)
        s,C,least,bb,it=chase(r,a,i,tol=2.e-6,sweeps=sweeps,penalty=B)
        Z.append((float(s[-1]),i,float(least),float(bb),it))
    return max(Z)
def testsets(seed=12,n=40):
    yield from weighted_six()
    g=np.random.default_rng(seed)
    for it in range(n):
        X=g.normal(size=(6,3))+1j*g.normal(size=(6,3))
        if it%3==0:X=X.real+0j
        if it%3==1:X[3:]*=g.uniform(0,.35)
        u,s,w=np.linalg.svd(X,full_matrices=False)
        r=u@w
        yield 'random'+str(it),normalize(r),norm(r)**2
if __name__=='__main__':
    for name,r,a in testsets():
        v,i,least,bb,it=sample(r,a)
        print(name,round(v,8),i,round(least,8),round(bb,8),it,round(a[i],5),flush=True)
