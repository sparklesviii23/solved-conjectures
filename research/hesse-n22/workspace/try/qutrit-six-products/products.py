"""Elimination of the second and third columns of a labelled qutrit basis."""
import qsol
from qsol import *
def polar(V):
    a,d,b=np.linalg.svd(V.T,full_matrices=False)
    return (a@b).T
def anchored(V,i):
    a=[h for h in range(3) if h!=i]
    F=np.array(V)
    U=ortho(F[i])
    F[a]=polar(F[a]@U.conj())@U.T
    return F
def pivots(V):
    return [polar(V)]+[anchored(V,i) for i in range(3)]
def loss(H,W):
    return sum(np.einsum('dab,ba->d',H.B[:12,i],projector(W[i])).real for i in range(3))
def detform(X):
    def tr(a):return a.trace(axis1=-2,axis2=-1).real
    return flat(symm((tr(X)[:,None]*tr(X)[None,:]-tr(X[:,None]@X[None,:]))/2))
def pairprod(H,i,j,k,v):
    # tr (C_i vv*) + tr (C_k Q) with Q=I-vv*.
    U=ortho(v)
    B=H.B[:12]
    c=np.einsum('dab,ba->d',B[:,i],projector(v)).real
    J=compress(U,B[:,j]);K=compress(U,B[:,k])
    t=c+np.trace(K,axis1=-2,axis2=-1).real
    return detform(t[:,None,None]*np.eye(2)+J-K)
def constraints(H,mode):
    V=H.V;R=pivots(V)
    F=[loss(H,W) for W in R]
    for i,j in permutations(range(3),2):
        F.append(np.einsum('dab,ba->d',H.B[:12,i]-H.B[:12,j],projector(V[i])).real+H.v*svec[j])
    out=[]
    if mode&1:
        out.extend(sym(x,y) for x,y in combinations(F,2))
    if mode&2:
        for i in range(3):
            j,k=[h for h in range(3) if h!=i]
            out.extend(pairprod(H,i,j,k,W[i]) for W in R)
        for i,j in permutations(range(3),2):
            out.append(pairprod(H,i,i,j,V[i]))
    if mode&4:
        for i,j in permutations(range(3),2):
            for v in [V[i],V[j]]:
                out.append(pairprod(H,i,i,j,v))
            k=3-i-j
            for v in [V[j],R[0][j]]:
                out.append(pairprod(H,i,j,k,v))
    return np.array(out).reshape(-1,D),F
def build():
    # Keep solver, Gram features and zero-sum terms identical to the comparison run.
    import inspect
    source=inspect.getsource(qsol.Quad)
    source=source.replace('        n=self.n=',"""        self.tests,F=constraints(H,int(os.getenv("TERMS","3")))
        if os.getenv("EXTRA")=="1": parts.extend(F[:4])
        n=self.n=""")
    source=source.replace('        L=mobasis()','        L=np.vstack((mobasis(),self.tests))')
    source=source.replace('        return max(loss)','        if len(self.tests):loss.append(-(self.tests@x[:D]).min())\n        return max(loss)')
    env=globals().copy()
    exec(source,env)
    return env['Quad']
Quad=build()
def verify():
    rng=np.random.default_rng(1284)
    err=0;count=0
    def rand():return rng.standard_normal((3,3))+1j*rng.standard_normal((3,3))
    for _ in range(20):
        V=task(rand())[0]
        H=Oracle(V);C=rng.standard_normal(12)
        L=np.tensordot(C,H.B[:12],axes=1)
        R=pivots(V)
        tests,F=constraints(H,7)
        for W,t in zip(R,F):
            assert norm(W@adj(W)-np.eye(3))<1.e-12
            assert abs(sum(np.vdot(x,m@x).real for x,m in zip(W,L))-t@C)<1.e-12
        for i,j,k in product(range(3),repeat=3):
            v=task(rand())[0][0];U=ortho(v)
            a=compress(U,L[j]);b=compress(U,L[k])
            t=np.vdot(v,L[i]@v)+np.trace(b)
            f=np.linalg.eigvalsh(a-b)+t
            p=pairprod(H,i,j,k,v)@sym(C,C)
            err=max(err,abs(p-f[0]*f[1]))
            count+=1
    assert err<1.e-11
    print("extreme loss products",count,"max error",err)
    print("Hesse")
    A=Oracle(hesse)
    tests,F=constraints(A,7)
    print("four losses",np.array(F[:4])@x0,"min product",min(tests@sym(x0,x0)))
    assert min(tests@sym(x0,x0))>-1.e-10
    print('PASS')
if __name__=="__main__":
    if len(sys.argv)==1:verify()
    else:
        import seek
        seek.Quad=Quad
        seek.fit(*map(int,sys.argv[1:]))
