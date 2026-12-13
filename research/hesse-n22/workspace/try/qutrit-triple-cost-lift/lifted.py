from train import *
from minors import tensor,adj as ad2,svec
from triples import H,psd,cl,sp,settings,linear_plane,traces
from itertools import combinations,combinations_with_replacement
index=list(combinations_with_replacement(range(22),2))
nt=len(index)
XX=np.zeros((22,22,nt))
for k,(i,j) in enumerate(index):XX[i,j,k]=XX[j,i,k]=1.
def whole(Q,v):
    A=linear_plane(Q)
    C=A-((1-v)/3)*traces[:,:,None,None]*I
    HH=np.zeros_like(A[0])
    HH[12:20]=H
    g=[D[20],D[21],-D[20]-D[21]]
    for i,j in permutations(range(3),2):yield C[i]-C[j]+v*traces[j,:,None,None]*I
    for j in range(3):yield C[j]-HH-g[j][:,None,None]*I
def setup(Q,v=.79313,op="s"):
    R=list(whole(Q,v))
    L=np.zeros((3,22,2,2),complex)
    for k in range(3):L[k,4*k:4*k+4]=P
    ii,jj=np.tril_indices(22)
    s=traces.sum(axis=0)
    A=[np.einsum('i,j,ijk->k',s,s,XX),XX[ii,jj]*np.where(ii==jj,1,np.sqrt(2))[:,None]]
    C=[cl.ZeroConeT(1),cl.PSDTriangleConeT(22)]
    def add(T):
        A.append(svec(T));C.append(cl.PSDTriangleConeT(2*T.shape[-1]))
    def tind(U,X):
        add(tensor(U,X,XX))
        if "P" in op:add(tensor(U,X.conj(),XX))
    def times(U,w):
        add(np.einsum('kij,kt->tij',U,np.einsum('i,ikt->kt',w,XX)))
    for i in [0,4,8]:
        A.append(XX[i,i+1]-XX[i+2,i+2]-XX[i+3,i+3])
        C.append(cl.NonnegativeConeT(1))
    for i,j in combinations(range(3),2):
        add(tensor(L[i],L[j],XX));add(tensor(L[i],L[j].conj(),XX))
    for k,U in enumerate(R):
        add(ad2(U,XX))
        if "F" in op or (k>=6 and 'm' not in op):
            for X in L:tind(U,X)
        else:
            for w in traces:times(U,w)
    if "s" in op:
        for i,j in permutations(range(6,9),2):
            u=np.trace(R[i],axis1=1,axis2=2).real
            times(R[j],u)
    if "h" in op:
        for i,j in combinations(range(6,9),2):
            for V in [R[j],R[j].conj()]:add(np.einsum("iab,jab,ijk->kab",R[i],V,XX))
    if "T" in op:
        for i,j in combinations(range(6,9),2):tind(R[i],R[j])
    return A,C,R
def solve(row,M,options,v=.79313):
    Q=build([row])[1][0]
    A,C,R=setup(Q,v,options)
    m=-sp.csc_matrix(np.vstack(A))
    b=np.zeros(m.shape[0]);b[0]=-1
    s=settings();s.max_iter=150
    S=cl.DefaultSolver(sp.csc_matrix((nt,nt)),np.zeros(nt),m,b,C,s)
    q=np.einsum('ij,ijt->t',M,XX[:12,:12])
    for f in [1.,.1,10.]:
        S.update(q=q*f);t=S.solve()
        if 'Infeasible' in str(t.status):return 'inf',None
        if 'Solved' not in str(t.status)or max(t.r_dual,t.r_prim)>1.e-6:continue
        X=XX@np.array(t.x)
        val=np.sum(M*X[:12,:12])
        if np.linalg.eigvalsh(X).min()<-2.e-6:continue
        return float(val),X
    return 'skip',None
def check(tag,src,op,n):
    t0=time.perf_counter()
    d=np.load(src+'.npz');G=d['args'];v=float(d['v']);z=d['z']
    B=d['rows'][np.argsort(-d['weights'])]
    _,j=np.unique(B,axis=0,return_index=True);R=B[np.sort(j)[:n]]
    print("sample",len(R),"gap",float(d['gap']),"settings",G,flush=True)
    total=0;bad=0;low=1.e6;rec=[]
    for i,r in enumerate(R):
        H0=augment(r[None],G)[0][0]
        M=np.einsum("i,ijk->jk",z,H0)
        l,X=solve(r,M,op,v)
        if X is None:continue
        total+=1
        if l<0:bad+=1
        x=X[:12,:12]@traces[:,:12].sum(axis=0)
        rec.append((r,X,l))
        if l<low or i%10==0:
            low=min(low,l)
            print("i",i,"loss",l,"mean score",x@M@x,"at",r.round(6),"time",time.perf_counter()-t0,flush=True)
    print("done",len(R),total,"bad",bad,"min",low,"time",time.perf_counter()-t0)
    if rec:
        r,x,l=zip(*rec);np.savez(tag+'.npz',rows=r,X=x,vals=l)
if __name__=="__main__":check(*sys.argv[1:4],int(sys.argv[4]))
