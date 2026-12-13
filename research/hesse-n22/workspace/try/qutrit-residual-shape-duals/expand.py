from iter import *
def tilts(row):
    V=build(row[None])[0][0]
    A=outer(V,V)
    a=row[5:8]
    for k,(i,j) in enumerate(pair):
        g=g4 if i==j else g5
        t=np.sqrt(g)
        for vec in [np.ones(3),*np.eye(3),*(1.-np.eye(3))]:
            for p in (1.,.5):
                d=(a*vec)[:,None,None]*A
                M=d.sum(axis=0)
                cut=(d4 if i==j else d5)*p
                W=I-M*min(1.,cut/np.linalg.eigvalsh(M)[-1])
                y,U=np.linalg.eigh(W)
                B=(U/np.sqrt(y))@adj(U)
                z=2/(y[-1]**(-.5)+y[0]**(-.5))
                T=z*B
                assert np.linalg.norm(T-I,2)<=t+1.e-10
                yield k,T,1./z**2
                if p==1.:
                    r=np.linalg.eigvalsh(M);h=r[-1]-r[0]
                    if h>1.e-10:
                        for f in [1.,-1.]:
                            yield k,I+t*f*(2*M-I*(r[-1]+r[0]))/h,np.inf
        yield k,I,1.
def init(row):
    ks,T,p=zip(*tilts(row))
    return np.array(ks),np.array(T),np.array(p)
def make0(row,c,pool):
    A,R=data(row,c)
    Q=build(row[None])[1]
    D=Aplanes(Q)[0]
    ks,T,p=pool
    i,j=pair[ks].T
    g=np.where(i==j,g4,g5)
    M=T@R@adj(T)
    lim=1./np.linalg.eigvalsh(M)[:,-1]
    w=np.minimum(p,lim)
    r=(1-g)*tr(M)-abs(trace(T@R))**2/tr(R)
    assert np.max(r)<1.e-8
    C=A[i]-col(tr(A[i])*g)*I
    K=A[j]-col(tr(A[j])*g)*I
    def compute(w):
        S=I-col(w)*M
        l,V=np.linalg.eigh(S)
        W=(V*np.sqrt(l.clip(min=0))[:,None])@adj(V)
        Y,U=np.linalg.eigh(W@(C-K)@W)
        F=W@(U*(Y<0)[:,None])@adj(U)@W
        v=ct(C,F)+ct(K,S-F)+w*r*tr(A).max()/cap
        return v,F,S-F
    val,F,G=compute(w)
    for h in [1.,.999,.99,.96,.9,.8]:
        q,U,V=compute(h*lim);J=q<val
        val[J]=q[J];F[J]=U[J];G[J]=V[J];w[J]=lim[J]*h
    L=np.einsum("alij,aji->al",D[i],F).real+np.einsum("alij,aji->al",D[j],G).real
    L-=g[:,None]*(tr(F)[:,None]*s[i]+tr(G)[:,None]*s[j])
    U=L[:,None,:]+col((w*r)/cap)*s
    a=np.einsum("ijk,k->ij",U,c)
    assert np.max(abs(a.min(axis=1)-val))<1.e-7
    z=[np.argmin(np.where(ks==t,val,np.inf)) for t in range(6)]
    return val[z],U[z],(T[z],w[z],F[z])
def dual(i,r,c,n,m):
    L=[];F=[]
    v=1.
    pool=init(r)
    for j in range(n):
        low=1.
        for best,cuts,aux in (propose(r,c,30),make0(r,c,pool)):
            low=min(low,best.min())
            for k in range(6):
                if j and best[k]>v+1.e-8:continue
                for b in range(3):
                    F.append(cuts[k,b])
                    L.append((k,b,aux[0][k],aux[1][k],aux[2][k]))
        if j>0 and low>-1.e-8 and low>v*.96:break
        v,t,c,z,u=optimize(r,np.array(F),m)
        if v<-2.e-6:break
    print(i,"iters",j+1,"margin",v,"status",t,"cuts",len(u),"active",sum(u>1.e-7),"last min",low,flush=True)
    k,b,T,rho,P=zip(*L[:len(u)])
    np.savez("mix%d.npz"%i,row=r,c=c,margin=v,z=z,u=u,k=k,b=b,T=T,rho=rho,P=P,raw=F[:len(u)])
def main():
    d=np.load("../qutrit-adaptive-filter-triples/rows.npz")
    for i in [0,1,2,3,10,13,6,7,9,12,4,5,8,11,14,15]:
        dual(i,d['rows'][i],d['cost'][i],30,1)
if __name__=="__main__":main()
