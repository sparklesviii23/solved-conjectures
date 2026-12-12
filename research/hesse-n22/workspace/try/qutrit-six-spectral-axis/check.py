"""Independent physical contractions with one distinguished spectral axis."""
from axis import *
import axis
rng=np.random.default_rng(744)
def evaluator():
    assert not fix and not band and L==0 and B==2
    W=np.linalg.qr(rng.normal(size=(5,3))+1j*rng.normal(size=(5,3)))[0]@np.diag([np.sqrt(1-float(a)),1,1])
    W=np.vstack(([np.sqrt(float(a)),0,0],W))
    V=W/np.linalg.norm(W,axis=1)[:,None]
    u=2*np.sum(abs(W)**2,axis=1)
    Q0=np.eye(3)-V[:,:,None]*V[:,None,:].conj()
    Y=rng.normal(size=(N,3,3))+1j*rng.normal(size=(N,3,3))
    C=Q0@Y@Y.conj().transpose(0,2,1)@Q0
    C[0]=np.diag([0,float(R),1-float(R)])
    V=np.vstack((V,[0,1,0]))
    p=np.array([r+(N,) for r in itertools.permutations(range(N))])
    g=V.conj()@V.T
    z=V.conj()[None]@C@V.T
    S=np.trace(C,axis1=-1,axis2=-2).real
    @memo(None)
    def direct(k,t,e,a,b,x):
        r=p[p[:,t]==0]
        if k:
            fixed=[0,1,2] if t<3 else [1,2,3]
            r=r[np.all(np.sort(r[:,:3],axis=1)==fixed,axis=1)]
            if k==2:r=r[r[:,0]==int(t!=0)]
        assert len(r)
        y=np.prod(u[r[:,:6]]**e,axis=1).astype(complex)
        if k==0:
            if a<0:y*=S[r[:,0]]
            else:y*=z[r[:,0],r[:,b],r[:,a]]
        elif k==1:
            if a<0:y*=S[-1]
            else:y*=z[-1,r[:,b],r[:,a]]
        else:assert a==-1
        for i,j in x:y*=g[r[:,i],r[:,j]]
        return np.mean(y).real
    return direct
def test(d,D):
    axis.alpha=Q(0)
    p=sdp.wt.assemble(blocks(d,D))

    C,B,s,keys,sc,tr,ids=p
    print(len(s),'blocks',len(ids),'terms')
    val=evaluator()
    y=np.array([val(*t) if t[0]==0 else 0 for t in ids])
    v=(y@B)*sc
    order=[]
    a0=0
    for name,n in zip(keys,s):
        l=n*(n+1)//2
        k,h=np.tril_indices(n)
        M=np.zeros((n,n));M[k,h]=M[h,k]=v[a0:a0+l]
        a0+=l
        order.append((np.linalg.eigvalsh(M)[0],str(name)))
    print('min in alpha=0 physical frame',min(order),'negative count',sum(x<-1.e-6 for x,n in order))
    assert min(order)[0]>-1.e-6
    v=np.array([val(*t) for t in ids])
    q=np.max(abs(v@C[:,:-1]),initial=0)
    print('zero discrepancy',q)
    assert q<1.e-7
    worst=0.
    for _ in range(600):
        k=int(rng.integers(3))
        t=int(rng.integers(N))
        v=rng.integers(0,N+1,size=int(rng.integers(1,8)))
        e=tuple(int(x) for x in rng.choice([0,1,1,1,2],size=N))
        if k==2 or rng.random()<.5:
            g=unit(canon(-1,-1,tuple(zip(v,np.roll(v,1)))))
        else:g=unit(canon(int(v[0]),int(v[-1]),tuple(zip(v[:-1],v[1:]))))
        h=red(k,e,g,t)
        a1=val(k,t,e,*g)
        a2=sum(float(q)*val(*m) for m,q in h.items())
        worst=max(worst,abs(a1-a2)/(1+abs(a1)))
    print('random contractions',worst)
    assert worst<1.e-8
    print('PASS')
if __name__=='__main__':test(*map(int,sys.argv[1:3]))
