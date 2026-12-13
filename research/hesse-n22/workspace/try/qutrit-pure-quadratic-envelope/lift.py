"""Quadratic local relaxation. Keeps mixed moments with the ternary witness."""
from features import *
from itertools import combinations_with_replacement
class Order2:
    def __init__(self,row,v=.79313,level=0):
        self.row=row
        M,_,cones=program(row,v)
        B=-M.toarray()
        l=[0,1,2,5,6]
        inner=list(combinations_with_replacement(range(9),2))
        if level>=2:l=list(range(9))
        N=len(inner)+10*len(l)
        Q=self.Q=np.zeros((19,19,N))
        for t,(i,j) in enumerate(inner+list(product(l,range(9,19)))):
            Q[i,j,t]=Q[j,i,t]=1
        self.n=N
        ii,jj=np.tril_indices(9)
        svec=Q[ii,jj]*np.where(ii==jj,1,np.sqrt(2))[:,None]
        # Trace weights sum to one on the unlifted normalized slice.
        P=traces.sum(axis=0)
        A=[(P@(Q.reshape(19,-1))).reshape(19,-1).T@P,svec]
        C=[cl.ZeroConeT(1),cl.PSDTriangleConeT(9)]
        mult=list(D[[0,1,2,5,6]])
        if level>=1:
            for i in [1,5]:
                t=D[i]+D[i+1]
                mult.extend([D[i]-.06895*t-.1379*D[0],.8621*D[0]-.06895*t])
        if level>=2:
            for i in [1,5]:
                for j in [2,3]:
                    mult.extend([D[i]+D[i+1]+p*2*D[i+j] for p in [-1,1]])
        for f in mult:
            A.append(B[1:]@np.einsum('t,tij->ij',f,Q))
            C.extend(cones[1:])
        if level>=1:
            for i in [1,5]:
                A.append(Q[i,i+1]-Q[i+2,i+2]-Q[i+3,i+3])
                C.append(cl.NonnegativeConeT(1))
        m=-sp.csc_matrix(np.vstack(A))
        r=np.zeros(m.shape[0]);r[0]=-1
        s=settings()
        self.s=cl.DefaultSolver(sp.csc_matrix((N,N)),np.zeros(N),m,r,C,s)
    def extreme(self,M):
        q=np.einsum('ij,ijt->t',M,self.Q[:9,:9])
        self.s.update(q=q)
        t=self.s.solve()
        if 'Solved' not in str(t.status):
            if 'Infeasible' in str(t.status):return None
            if max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.einsum('ijt,t->ij',self.Q[:9,:9],t.x)
def test(src,N,level,seed,n,hn,degree,mixed):
    t=time.perf_counter()
    d=np.load(src+'.npz')
    z=d['z']
    if N>0:rows=geometry(N,seed)
    else:
        ii=np.unique(d['idx'][d['weights']>1.e-8])
        rows=d['rows'][ii]
    mins=[];js=[];atlas=[]
    for j,row in enumerate(rows):
        O=Order2(row,level=level)
        G=profile(row,n,hn,degree,mixed)
        M=np.einsum('t,tij->ij',z,G)
        X=O.extreme(M)
        if X is None:continue
        b=np.sum(M*X)
        js.append(j);mins.append(b);atlas.append(X)
        if len(mins)%50==0:print(len(mins),'min',min(mins),'miss',sum(w<=0 for w in mins),'time',time.perf_counter()-t,flush=True)
    print(len(mins),'of',len(rows),'min',min(mins),'miss',sum(w<=0 for w in mins),'time',time.perf_counter()-t)
    for k in np.argsort(mins)[:3]:
        print(mins[k],rows[js[k]],'eigs',np.round(np.linalg.eigvalsh(atlas[k]),6))
    np.savez(src+'-L'+str(level)+'.npz',rows=rows,idx=js,X=atlas,mins=mins)
if __name__=="__main__":test(sys.argv[1],*map(int,sys.argv[2:]))
