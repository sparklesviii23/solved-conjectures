from fresh import *
from terms import centered,variables,signed,col,E
from triples import program,traces,settings
from scipy import sparse
import itertools
perms=np.array(list(itertools.permutations(range(3))))
class Prices:
    def __init__(self,Q,ranks,v):
        M,b,cs=program(Q,0,v)
        i,j,k=np.argsort(ranks)
        M=sparse.vstack([M,traces[[i,j]]-traces[[j,k]]],format='csc')
        b=np.r_[b,0,0]
        cs.append(cl.NonnegativeConeT(2))
        self.s=cl.DefaultSolver(sp.csc_matrix((22,22)),D[0],M,b,cs,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y,np.zeros(10)])
        t=self.s.solve()
        if 'Solved' not in str(t.status) or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x[:12])
def appendRank(X,C):
    s=C.reshape(-1,3,4)[:,:,:2].sum(axis=2)
    return np.column_stack([X[:,:8],np.argsort(np.argsort(s,axis=1),axis=1)])
def augment(R,args,inputs=None):
    if inputs is None:P0,Q0,C=variables(R)
    else:P0,Q0,C=inputs
    N,n,hn,lev,wt=args
    l=R[:,5:8];m=np.roll(l,1,1);u=np.roll(l,2,1)
    r=R[:,8:11]
    o=np.sign(r-np.roll(r,1,1));p=np.sign(r-np.roll(r,2,1))
    x=P0[0];y=Q0[0]
    F=centered(P0,Q0,l,m,u,N);G=centered(Q0,P0,l,u,m,N)
    def factors(r,a,b,h):
        for j in range(n):
            t=np.polynomial.chebyshev.chebval(2*r-1,[0]*j+[1])
            for s in [1,h]:
                if wt==0:yield s*t
                elif wt==1:
                    for m in [b,a*b]:yield s*t*m
                elif wt==2:
                    for m in [1,b,a,a*b]:yield s*t*m
                elif wt>=3:
                    for k in range(3 if wt>=4 or type(s)==int else 2):
                        for z in range(3 if wt>=4 or type(s)==int else 2):yield s*t*(2*a-1)**k*(2*b-1)**z
    U=[]
    for a,b in zip(factors(x,l,m,o),factors(y,l,u,p)):
        for f,g in zip(F[:10 if wt else 8],G):
            U.append((col(a)*f+col(b)*g)/2)
    Y=list(signed(P0,Q0,m,u,N,hn,lev,wt)) if hn>=0 else []
    H=np.array(U+Y)
    L=np.stack([H[...,0,0].real,H[...,1,1].real,2*H[...,0,1].real,2*H[...,0,1].imag],axis=-1)
    return L.reshape((len(L),len(R),12)).transpose(1,0,2).copy(),len(U)
def check():
    for h in range(5):
        q,p=frame(5+h)
        basis=np.array([np.linalg.svd(a.conj()[None,:])[2].conj().T[:,1:] for a in q])
        T=np.array(list(permutations(range(6),3)))
        C=np.zeros_like(T,dtype=float)
        fake=np.column_stack([np.zeros((len(T),5)),p[T]*3,T])
        F,free=augment(fake,(6,3,2,1,3),inputs(q[T],basis[T],T,C))
        G=F.reshape(len(T),-1,3,4)
        A=np.zeros((len(q),G.shape[1],4))
        for t,g in zip(T,G):
            for j,u in enumerate(t):A[u]+=g[:,j]/120
        x=np.max(abs(A[:,:free]))
        L,R,U,V=np.moveaxis(A[:,free:],2,0)
        e=.5*(L+R+np.sqrt((L-R)**2+U*U+V*V))
        print(h,x,e.max())
        assert x<1.e-7 and e.max()<1.e-7
if __name__=="__main__":check()
