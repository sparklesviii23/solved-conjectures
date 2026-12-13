from grad import *
from margin import maximin
def propose(r,c,n=26):
    A,R=find(r[None],c[None])
    Q=build(r[None])[1]
    D=Aplanes(Q)[0]
    score,T,F,G,w,res=descend(A,R,n)
    i,j=pair.T
    g=np.where(i==j,g4,g5)
    L=np.einsum("alij,aji->al",D[i],F[0]).real+np.einsum("alij,aji->al",D[j],G[0]).real
    L-=g[:,None]*(tr(F[0])[:,None]*s[i]+tr(G[0])[:,None]*s[j])
    U=L[:,None,:]+col((w*res)[0]/cap)*s
    a=np.einsum("ijk,k->ij",U,c)
    assert np.max(abs(a.min(axis=1)-score[0]))<1.e-7
    return score[0],U,(T[0],w[0],F[0])
def optimize(row,F,mode=1):
    q=build(row[None])[1][0]
    M,b,C=program(q,0,.79313)
    n=(13,139,len(b))[mode]
    D=M[:n].toarray()
    b=b[:n];C=C[:(4,10,13)[mode]]
    Z=np.block([[D,np.zeros((n,1))],[-np.pad(F,((0,0),(0,10))),np.ones((len(F),1))]])
    b=np.r_[b,np.zeros(len(F))]
    C=C+[cl.NonnegativeConeT(len(F))]
    s0=settings();s0.tol_feas=s0.tol_gap_rel=s0.tol_gap_abs=1.e-10
    W=cl.DefaultSolver(sp.csc_matrix((23,23)),np.r_[np.zeros(22),-1.],sp.csc_matrix(Z),b,C,s0)
    t=W.solve()
    return t.x[-1],t.status,np.array(t.x[:12]),np.array(t.z[13:n]),np.array(t.z[-len(F):])
def runrow(i,r,c,n,m):
    L=[];F=[]
    v=1.
    for j in range(n):
        best,cuts,aux=propose(r,c,30)
        if j>0 and best.min()>-1.e-8 and best.min()>v*.9:break
        for k in range(6):
            if j and best[k]>v+1.e-8:continue
            for b in range(3):
                F.append(cuts[k,b])
                L.append((k,b,aux[0][k],aux[1][k],aux[2][k]))
        v,t,c,z,u=optimize(r,np.array(F),m)
        if v<-2.e-6:break
    print(i,"iters",j+1,"margin",v,"status",t,"cuts",len(F),"active",sum(u>1.e-7),"last min",best.min(),flush=True)
    k,b,T,rho,P=zip(*L)
    np.savez("row%d.npz"%i,row=r,c=c,margin=v,z=z,u=u,k=k,b=b,T=T,rho=rho,P=P,raw=F)
def main():
    d=np.load("../qutrit-adaptive-filter-triples/rows.npz")
    for i in [0,1,2,3,10,13,6,7,9,12,4,5,8,11,14,15]:
        runrow(i,d['rows'][i],d['cost'][i],30,1)
if __name__=="__main__":main()
