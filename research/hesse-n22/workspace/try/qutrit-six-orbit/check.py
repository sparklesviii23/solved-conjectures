"""Independent sum over all 720 permutations of a random physical frame."""
from together import *
rng=np.random.default_rng(763)
def evaluator():
    W=np.linalg.qr(rng.normal(size=(N,3))+1j*rng.normal(size=(N,3)))[0]
    V=W/np.linalg.norm(W,axis=1)[:,None]
    u=3*np.sum(abs(W)**2,axis=1)
    Q=np.eye(3)-V[:,:,None]*V[:,None,:].conj()
    Y=rng.normal(size=(N,3,3))+1j*rng.normal(size=(N,3,3))
    A=Q@Y@Y.conj().transpose(0,2,1)@Q
    p=np.array(list(itertools.permutations(range(N))))
    g=V.conj()@V.T
    z=V.conj()[None]@A@V.T
    S=np.trace(A,axis1=-1,axis2=-2).real
    @memo(None)
    def direct(k,e,a,b,x):
        r=p[::1]
        if k==1:r=r[np.all(np.sort(r[:,:3],axis=1)==np.arange(3),axis=1)]
        if k==2:r=r[(r[:,0]==0)&(np.all(np.sort(r[:,:3],axis=1)==np.arange(3),axis=1))]
        y=np.prod(u[r]**e,axis=1).astype(complex)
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
def test(d,a,b,c):
    start()
    p=sdp.wt.assemble(blocks(d,a,b,c,Q(0)))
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
        v=rng.integers(0,N,size=int(rng.integers(1,8)))
        e=tuple(int(x) for x in rng.choice([0,1,1,1,2],size=N))
        if k==2 or rng.random()<.5:
            g=unit(canon(-1,-1,tuple(zip(v,np.roll(v,1)))))
        else:g=unit(canon(int(v[0]),int(v[-1]),tuple(zip(v[:-1],v[1:]))))
        h=reduced(k,e,g)
        a1=val(k,e,*g)
        a2=sum(float(t)*val(*m) for m,t in h.items())
        worst=max(worst,abs(a1-a2)/(1+abs(a1)))
    print('random contractions',worst)
    assert worst<1.e-8
    print('PASS')
if __name__=='__main__':test(*map(int,sys.argv[1:5]))
