from lift import *
def svec(C):
    n=C.shape[-1]
    R=np.concatenate([np.concatenate([C.real,-C.imag],axis=-1),np.concatenate([C.imag,C.real],axis=-1)],axis=-2)
    a,b=np.tril_indices(2*n)
    return (R[:,a,b]*np.where(a==b,1.,np.sqrt(2))).T
def adj(C,Q):
    # Exterior power on rows (1,2), (2,0), (0,1).
    idx=np.array([1,2,0]); jdx=np.array([2,0,1])
    A=C[:,idx][:,:,idx];B=C[:,jdx][:,:,jdx];D=C[:,idx][:,:,jdx];E=C[:,jdx][:,:,idx]
    return np.einsum('tij,uij,tuk->kij',A,B,Q,optimize=True)-np.einsum('tij,uij,tuk->kij',D,E,Q,optimize=True)
def tensor(C,E,Q):
    m=C.shape[1]*E.shape[1]
    return np.einsum('tij,ukl,tus->sikjl',C,E,Q,optimize=True).reshape(Q.shape[-1],m,m)
def blocks(row,v=.79313):
    A=raw(row)
    C=A-((1-v)/3)*traces[:,:,None,None]*I
    E=H
    HH=np.zeros_like(A[0])
    HH[9:17]=H
    g=[D[17],D[18],-D[17]-D[18]]
    for i,j in permutations(range(3),2):
        yield C[i]-C[j]+v*traces[j,:,None,None]*I
    for j in range(3):yield C[j]-HH-g[j][:,None,None]*I
def reduced():
    for i in [1,5]:
        yield np.stack([np.stack([D[i],D[i+2]+1j*D[i+3]],axis=1),np.stack([D[i+2]-1j*D[i+3],D[i+1]],axis=1)],axis=1)
def setup(row,v=.79313,level=3):
    M,_,cones=program(row,v)
    B=-M.toarray()
    big=level>=4;N=19 if big else 9
    idx=list(combinations_with_replacement(range(N),2))
    if not big:idx.extend(product([0,1,2,5,6],range(9,19)))
    K=len(idx);Q=np.zeros((19,19,K))
    for k,(i,j) in enumerate(idx):Q[i,j,k]=Q[j,i,k]=1
    ii,jj=np.tril_indices(N)
    P=traces.sum(axis=0)
    A=[np.einsum('i,j,ijk->k',P,P,Q),Q[ii,jj]*np.where(ii==jj,1,np.sqrt(2))[:,None]]
    C=[cl.ZeroConeT(1),cl.PSDTriangleConeT(N)]
    mult=list(D[[0,1,2,5,6]])
    if level>=5:
        for i in [1,5]:
            t=D[i]+D[i+1]
            mult.extend([D[i]-.06895*t-.1379*D[0],.8621*D[0]-.06895*t])
    for f in mult:
        A.append(B[1:]@np.einsum('t,tij->ij',f,Q))
        C.extend(cones[1:])
    for i in [1,5]:
        A.append(Q[i,i+1]-Q[i+2,i+2]-Q[i+3,i+3])
        C.append(cl.NonnegativeConeT(1))
    R=list(blocks(row,v))
    for U in R if big else R[:6]:
        A.append(svec(adj(U,Q)))
        C.append(cl.PSDTriangleConeT(6))
    L,Y=reduced()
    for Z in [Y,Y.conjugate()]:
        A.append(svec(tensor(L,Z,Q)))
        C.append(cl.PSDTriangleConeT(8))
    if level>=6:
        for U in R[6:]:
            for X in [L,Y]:
                A.append(svec(tensor(U,X,Q)))
                C.append(cl.PSDTriangleConeT(12))
    m=-sp.csc_matrix(np.vstack(A))
    r=np.zeros(m.shape[0]);r[0]=-1
    s=settings()
    return Q,cl.DefaultSolver(sp.csc_matrix((K,K)),np.zeros(K),m,r,C,s)
class Minors(Order2):
    def __init__(self,row,v=.79313,level=3):
        self.row=row
        self.Q,self.s=setup(row,v,level)
def audit():
    for row in geometry(4):
        M,_,cones=program(row)
        R=list(blocks(row))
        np.testing.assert_allclose(np.vstack([svec(B) for B in R]),-M.toarray()[10:])
        rng=np.random.default_rng(16)
        x=rng.normal(size=19)
        joint=np.outer(x,x)[:,:,None]
        for B in R:
            C=np.einsum('i,ijk->jk',x,B)
            np.testing.assert_allclose(adj(B,joint)[0],(np.linalg.inv(C)*np.linalg.det(C)).T,atol=1.e-12)
        L,Y=reduced()
        np.testing.assert_allclose(tensor(L,Y,joint)[0],np.kron(np.einsum('i,ijk->jk',x,L),np.einsum('i,ijk->jk',x,Y)))
    print('tested',len(geometry(4)),'geometries, 9 blocks each')
if __name__=="__main__":
    if len(sys.argv)==1:audit()
    else:
        test.__globals__['Order2']=Minors
        test(sys.argv[1],*map(int,sys.argv[2:]))
