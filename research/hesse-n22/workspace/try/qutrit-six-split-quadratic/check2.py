"""Independent moment evaluation over all permutations of six actual contacts."""
from products2 import *
rng=np.random.default_rng(625)
def example():
    v=rng.normal(size=(N,3))+1j*rng.normal(size=(N,3))
    W=np.linalg.qr(v)[0]
    u=3*np.sum(abs(W)**2,axis=1)
    V=W*np.sqrt(3/u)[:,None]
    P=V[:,:,None]*V[:,None,:].conj()
    Q0=np.eye(3)-P
    Y=rng.normal(size=(N,3,3))+1j*rng.normal(size=(N,3,3))
    C=Q0@Y@Y.conj().transpose(0,2,1)@Q0
    S=np.trace(C,axis1=-1,axis2=-2).real
    if ETA is not None:
        assert 0<=ETA<=Q(1,2)
        r=Q0@Y[:,:,0,None]
        r=r/np.linalg.norm(r,axis=1,keepdims=True)
        a=float(ETA)
        C=S[:,None,None]*(a*Q0+(1-2*a)*(r@r.conj().transpose(0,2,1)))
    C*=9/(u@S)
    assert np.linalg.norm(np.einsum("i,ijk->jk",u,P)-3*np.eye(3))<1.e-12
    return V,u,C
def evaluator(V,u,C):
    h=np.linalg.eigvalsh(C)[:,1]
    if ETA is not None:
        assert abs(u@h-9*float(ETA))<1e-8
    x=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    T=x+x.conj().T
    p=np.asarray(list(permutations(range(N))))
    r=p[np.all(np.sort(p[:,:3],axis=1)==np.arange(3)[None],axis=1)]
    sets=[p,r,r[r[:,0]==0]]
    @memo(None)
    def edge(k,w):
        t=sets[k]
        i,j=w[0],w[-1]
        if i==-1 and len(w)==3 and w[1]>H:
            return h[t[:,w[1]-H-1]]
        z=np.broadcast_to(np.eye(3),(len(t),3,3))
        for a in w[1:-1]:
            z=z@(T if a==H else C[t[:,a-N]])
        if i==-1:return np.trace(z,axis1=-1,axis2=-2)
        return np.einsum('bi,bij,bj->b',V[t[:,i]].conj(),z,V[t[:,j]])
    @memo(None)
    def direct(k,e,g):
        t=sets[k]
        c=np.prod(u[t]**e,axis=1).astype(complex)
        for w in g:c*=edge(k,w)
        return np.mean(c).real
    return direct
def check():
    V,u,B=example()
    y=evaluator(V,u,B)
    worst=0
    for _ in range(1500):
        k=int(rng.integers(3))
        tr=[]
        for _ in range(int(rng.integers(1,4))):
            m=list(map(int,rng.integers(0,N,size=int(rng.integers(0,5)))))
            if not tr and k==1:m.append(H)
            tr.append(m)
        for _ in range(2):
            h=tr[int(rng.integers(len(tr)))]
            h.insert(int(rng.integers(len(h)+1)),A[int(rng.integers(N))])
        tr=[tuple(w) for w in tr]
        if rng.random()<.5:
            tr.append((LAMBDA[int(rng.integers(N))],))
        e=tuple(int(x) for x in rng.choice([0,1,1,1,2],size=N))
        g=tuple(h for w in tr for h in cycle(w)[1])
        q=prod(cycle(w)[0] for w in tr)
        val=q*y(k,e,g)
        z=sum(float(c)*y(*a) for a,c in evaluate(k,e,tr).items())
        worst=max(worst,abs(z-val)/(1+abs(val)))
    print("1500 physical contractions",worst)
    assert worst<1.e-9
    for name,q in inequalities(3):
        val=sum(float(c)*y(*a) for a,c in scalar(q,E).items())
        if name[0]=='det':
            _,i,j,l,h=name
            def true(p):
                U=np.linalg.qr(np.column_stack((V[p[h]],np.eye(3))))[0][:,1:]
                c=V[p[h]].conj()@B[p[i]]@V[p[h]]-float(al)*np.trace(B[p[i]]+B[p[j]]+B[p[l]])
                j0=U.conj().T@B[p[j]]@U
                k0=U.conj().T@B[p[l]]@U
                return np.linalg.det((c+np.trace(k0))*np.eye(2)+j0-k0).real
            w=np.mean([true(p) for p in permutations(range(N),3)])
            assert abs(val-w)<1.e-9,(name,val,w)
    print("compression determinants verified")
    print("PASS")
if __name__=="__main__":check()
