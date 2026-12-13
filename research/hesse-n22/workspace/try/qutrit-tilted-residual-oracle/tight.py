from resolve import *
from tilted import choose
def onecut(row,c,cache,it):
    A,R=data(row,c)
    D=Aplanes(build(row[None])[1])[0]
    rng=np.random.default_rng(732+it)
    for i,j in pair:
        val,i,j,E,w=choose(A,R,i,j,rng,1)
        if val>-2.e-8:continue
        g=g4 if i==j else g5
        T=I+np.sqrt(g)*E
        U=T@R@adj(T)
        S=I-w*U
        W=sqrtm(S)
        C=A-col(tr(A))*g*I
        t,V=np.linalg.eigh(W@(C[i]-C[j])@W)
        F=W@(V*(t<0))@adj(V)@W
        K=S-F
        r=(1-g)*tr(U)-abs(np.trace(T@R))**2/tr(R)
        L=ct(D[i],F)+ct(D[j],K)-g*(tr(F)*s[i]+tr(K)*s[j])
        cut=L[None,:]+w*r*s/cap
        assert abs(min(cut@c)-val)<1.e-7
        cache.append((i,j,E,w,F))
        return cut,val
    return np.empty((0,12)),np.nan
def fix(row,old,J,v,seed,maxcuts=50,starts=4):
    rng=np.random.default_rng(seed)
    q=build(row[None])[1][0]
    Z=filters(row[None],1)[0]
    cur=old;history=[];cache=[]
    for it in range(maxcuts):
        val=cur@J@cur
        E,bound=addcuts(row,cur,22)
        if not len(E)and val<1.e-7:
            E,bound=onecut(row,cur,cache,it)
        history.append([val,bound,len(Z)])
        if not len(E) or val>1.e-7:
            return val,cur,np.array(history),Z
        Z=np.vstack([Z,E])
        O=Filtered(q,Z,v)
        X=[]
        for d in [J@cur,np.zeros(12),*rng.normal(size=(starts,12))]:
            y=O.extreme(d)
            if y is not None:X.append(y)
        if not X:return np.nan,cur,np.array(history),Z
        best=np.inf
        for y in X:
            x,a=oracle(O,y[None],J,-.1,14)
            if a<best:cur,best=x,a
    return -np.inf,cur,np.array(history),Z
def main(seed,starts,out):
    d=np.load("../qutrit-adaptive-filter-triples/rows.npz")
    z=np.load("../qutrit-adaptive-filter-triples/full.npz")
    idx=np.flatnonzero(d['vals']<-1.e-8)
    R=d['rows'][idx]
    C=d['cost'][idx]
    v=float(z['v'])
    M=np.einsum('tijk,i->tjk',augment(R,z['args'])[0],z['z'])
    vals=[];A=[];H=[];F=[];t0=time.perf_counter()
    for i,(r,c,J) in enumerate(zip(R,C,M)):
        val,cur,h,Z=fix(r,c,J,v,seed+i,35,starts)
        vals.append(val);A.append(cur);H.extend(np.c_[np.full(len(h),i),h])
        F.extend(np.c_[np.full(len(Z),i),Z])
        print(i,round(h[0,0],7),round(h[0,1],7),len(h),val,h[-1,1],"time",round(time.perf_counter()-t0,2),flush=True)
    np.savez(out+'.npz',vals=vals,rows=R,cost=A,history=H,filters=F)
    print("positive",sum(a>1.e-7 for a in vals),"negative",sum(np.isfinite(a)and a<0 for a in vals),"skipped",sum(not np.isfinite(a)for a in vals))
if __name__=="__main__":main(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
