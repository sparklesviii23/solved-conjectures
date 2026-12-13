from minors import *
from itertools import combinations
def environment(row,v,level,Q):
    # tr(T0+T1+T2) = v * sum of three prices
    R=list(blocks(row,v))
    BS=R[:6];T=R[6:];A=list(raw(row))[1:]
    tr=lambda y:np.trace(y,axis1=-1,axis2=-2).real
    def inner(u,w):return np.einsum('iab,jab,ijk->k',u.conj(),w,Q,optimize=True).real
    def prod(x,y):return np.einsum('i,j,ijk->k',x,y,Q,optimize=True)
    lin=[]
    for U in T:
        for W in R+A:
            if U is W:continue
            lin.extend([inner(U,W),prod(tr(U),tr(W))-inner(U,W)])
    lin.append(v*v*prod(traces.sum(axis=0),traces.sum(axis=0))-sum(inner(U,U) for U in T))
    for U in T:
        for h in D[[0,1,2,5,6]]:lin.append(prod(h,tr(U)))
    yield np.stack(lin),cl.NonnegativeConeT(len(lin))
    for U,W in combinations(T,2):
        yield svec(adj(U+W,Q)-adj(U,Q)-adj(W,Q)),cl.PSDTriangleConeT(6)
    if level in [7,8,9]:
        for U in T:
            for W in reduced():
                yield svec(tensor(U,W,Q)),cl.PSDTriangleConeT(12)
                if level==9:yield svec(tensor(U,W.conj(),Q)),cl.PSDTriangleConeT(12)
    if level==8:
        for U in T:
            for W in BS:
                yield svec(adj(U+W,Q)-adj(U,Q)-adj(W,Q)),cl.PSDTriangleConeT(6)
def assemble(row,v=.79313,level=7):
    N=19
    idx=list(combinations_with_replacement(range(N),2))
    K=len(idx);Q=np.zeros((N,N,K))
    for k,(i,j) in enumerate(idx):Q[i,j,k]=Q[j,i,k]=1
    ii,jj=np.tril_indices(N)
    P=traces.sum(axis=0)
    A=[np.einsum('i,j,ijk->k',P,P,Q),Q[ii,jj]*np.where(ii==jj,1,np.sqrt(2))[:,None]]
    C=[cl.ZeroConeT(1),cl.PSDTriangleConeT(N)]
    B=-program(row,v)[0].toarray()
    bcones=program(row,v)[2][1:]
    mult=list(D[[0,1,2,5,6]])
    for i in [1,5]:
        t=D[i]+D[i+1]
        a=(1-v)/3
        mult.extend([(1-row[(i-1)//4])*D[i]-a*t-2*a*D[0],(1-2*a-row[(i-1)//4])*D[0]-a*t])
    for f in mult:
        A.append(B[1:]@np.einsum('t,tij->ij',f,Q))
        C.extend(bcones)
    for i in [1,5]:
        A.append(Q[i,i+1]-Q[i+2,i+2]-Q[i+3,i+3])
        C.append(cl.NonnegativeConeT(1))
    R=list(blocks(row,v))
    for U in R:
        A.append(svec(adj(U,Q)))
        C.append(cl.PSDTriangleConeT(6))
    L,Y=reduced()
    for Z in [Y,Y.conjugate()]:
        A.append(svec(tensor(L,Z,Q)))
        C.append(cl.PSDTriangleConeT(8))
    for W,c in environment(row,v,level,Q):
        A.append(W);C.append(c)
    m=-sp.csc_matrix(np.vstack(A))
    r=np.zeros(m.shape[0]);r[0]=-1
    return Q,m,r,C
class Safe(Order2):
    def __init__(self,row,v=.79313,level=7):
        self.row=row
        self.Q,m,r,C=assemble(row,v,level)
        self.s=cl.DefaultSolver(sp.csc_matrix((m.shape[1],)*2),np.zeros(m.shape[1]),m,r,C,settings())
    def extreme(self,M):
        self.s.update(q=np.einsum('ij,ijt->t',M,self.Q[:9,:9]))
        t=self.s.solve()
        if 'Solved' not in str(t.status) or max(t.r_dual,t.r_prim)>1.e-5:return None
        X=np.einsum('ijt,t->ij',self.Q,t.x)
        p=traces.sum(axis=0)
        if abs(p@X@p-1)>2.e-6 or np.linalg.eigvalsh(X)[0]<-2.e-6:return None
        return X[:9,:9]
def run():
    from cut import cut
    cut.__globals__['Minors']=Safe
    cut(*sys.argv[1:3],*map(int,sys.argv[3:]))
if __name__=="__main__":
    if len(sys.argv)==9:
        test.__globals__['Order2']=Safe
        test(sys.argv[1],*map(int,sys.argv[2:]))
    else:run()
