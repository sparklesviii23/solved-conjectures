from zones import *
def evaluation(P,d,n,lmax,mi=0,ma=1/6):
    B,_=basis(P[:,:3],P[:,3],P[:,4],mi,ma,d,1)
    return np.column_stack([B]+[x.reshape(len(P),-1) for k,x in harmonic(P,n,lmax)])
def calc(P,Z):
    return evaluation(P,*[Z[z].item() for z in ('d','n','lmax','mine','maxe')])@Z['x']
def testset(n,seed=192,N=66):
    rng=np.random.default_rng(seed)
    P=[]
    for a in [.2,1,7,40]:
        h=rng.dirichlet([a]*3,n)
        h=h[np.max(h,axis=1)<1-1.e-10];l=len(h)
        m=rng.uniform(-1,1,l)
        Q=polar(h,m)
        P.append(Q)
        u=1-Q[:,:3].sum(axis=1)-2*np.sqrt(Q[:,:3].prod(axis=1))
        lo=np.maximum(0,u);Q=Q.copy();Q[:,3]=rng.uniform(0,1,l)*(Q[:,3]-lo)+lo;P.append(Q)
    for i in range(4):
        X=np.sort(rng.random((n,3))*(1 if i==0 else .6),axis=1)
        if i==2:X[:,2]=cut;X.sort(axis=1)
        if i==3:X[:,0]=0
        lo=np.maximum(0,1-X.sum(axis=1)-2*np.sqrt(X.prod(axis=1)))
        hi=1-X.sum(axis=1)+2*np.sqrt(X.prod(axis=1))
        M=grid(N,q);M=M[:,M[1]<-1e-8]
        hi0=np.column_stack((np.ones(n),X))@(M[[0,2,3,4]]/(-M[1]))
        D=np.maximum(0,hi0.max(axis=1))**2
        upper=np.where(X[:,2]>=cut,hi,np.minimum(D,hi))
        k=upper>=lo
        for d in [upper,lo,lo+(upper-lo)*rng.random(n)]:
            P.append(np.column_stack((X[k],d[k],np.zeros(k.sum()))))
    return np.vstack(P)
def suite(keys,n=2000):
    Z={k:dict(np.load(k+'.npz')) for k in keys}
    P=testset(n)
    for k in Z:
        r=calc(P,Z[k])
        print(k,np.sum(r>1.e-8),r.max(),np.round(P[r.argmax()],6),flush=True)
if __name__=='__main__':
    import sys
    suite(sys.argv[1:])
