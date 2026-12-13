from blocks import *
from formula import angles,rays
def mat(z,n):
    i,j=np.tril_indices(n)
    a=np.zeros((n,n))
    a[i,j]=a[j,i]=z*np.where(i==j,1,np.sqrt(.5))
    return a
def herm(z,n):
    a=mat(z,2*n)
    return a[:n,:n]+a[n:,n:]+1j*(a[n:,:n]-a[:n,n:])
def svec0(A):
    i,j=np.tril_indices(len(A))
    return A[i,j]*np.where(i==j,1,np.sqrt(2))
def svect(A):
    n=len(A)
    return svec0(np.block([[A.real,-A.imag],[A.imag,A.real]])*.5)
def split(z,cones):
    n=0
    for i,c in enumerate(cones):
        dim=c.dim
        h=dim*(dim+1)//2 if isinstance(c,cl.PSDTriangleConeT) else dim
        p=z[n:n+h];n+=h
        if i==0:yield p[0]
        elif i==1:yield mat(p,dim)
        elif h==1:yield p[0]
        else:yield herm(p,dim//2)
    assert n==len(z)
def pack(arr):
    return np.concatenate([np.atleast_1d(svect(q)if isinstance(q,np.ndarray)else q)for q in arr])
def simplify(M,eps=1.e-10):
    if not isinstance(M,np.ndarray):return max(M,0.)
    v,u=np.linalg.eigh(M)
    return (u*np.where(v>eps,v,0))@u.conj().T
def objective(row,Q):
    M=np.einsum("i,ijk->jk",coeffs,profile(row,5,6,2,1))
    return np.einsum('ij,ijt->t',M,Q[:9,:9])
def unpack(t,N=19):
    i,j=np.triu_indices(N)
    m=np.zeros((N,N))
    m[i,j]=m[j,i]=t*np.where(i==j,1,.5)
    return m
def residual(q,G,X):
    return unpack(q-pack(X)@G)
def point(row,options='sc',weight=1.,tol=1.e-7,verbose=False,penalty=0.):
    Q,A,C,R=setupSOC(row,options)
    K=Q.shape[-1]
    trace=np.trace(Q,axis1=0,axis2=1)
    A[0]=trace
    g=np.vstack(A)
    m=-sp.csc_matrix(g)
    b=np.zeros(m.shape[0]);b[0]=-1
    if penalty:
        sco=[]
        for c in C[2:]:
            if isinstance(c,cl.PSDTriangleConeT):sco.extend(svec0(np.eye(c.dim)))
            else:sco.append(1.)
        b[1+K:]=penalty*np.array(sco)
    s=settings();s.max_iter=200
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=tol
    q=objective(row,Q)
    S=cl.DefaultSolver(sp.csc_matrix((K,K)),weight*q,m,b,C,s)
    t=S.solve()
    z=np.array(t.z)/weight
    a,B,*Y=split(z,C)
    U=[simplify(x)for x in Y]
    G=np.vstack(A[2:])
    M=residual(q,G,U);d=np.linalg.eigvalsh(M)
    ell=np.sum([np.trace(x).real if isinstance(x,np.ndarray)else x for x in U])
    if verbose:
        print("solver",str(t.status),t.iterations,round(t.obj_val/weight,6),round(a,6),"min",round(d[0],6),"trace",round(ell,3),"pieces",len(U))
    return d[0],U,(M,q,G,t)
def run():
    data=np.load('../qutrit-pure-anchor-free-pair/strong.npz')
    r=list(data['rows'][np.argsort(data['vals'])[:4]])
    start=time.perf_counter()
    for P0 in r+list(geometry(4,5044)):
        v,X,t=point(P0,verbose=True)
    print("seconds",time.perf_counter()-start)
if __name__=="__main__":run()
