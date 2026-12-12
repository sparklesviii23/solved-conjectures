"""Numerical outer relaxation of second moments of three losing costs."""
from oracle import *
import os,time,sys
lo,hi=np.tril_indices(12)
D=len(lo)
weights=np.where(lo==hi,1,np.sqrt(2))
svec=np.eye(12)[::4]*np.sqrt(2)
e=svec.sum(axis=0)
x0=e/6
def embed(a):
    w=np.zeros((*a.shape[:-1],12,12))
    w[...,lo,hi]=w[...,hi,lo]=a/weights
    return w
def flat(a):return a[...,lo,hi]*weights
def sym(a,b):
    v=a[...,None]*b[...,None,:]
    return flat((v+v.swapaxes(-1,-2))*.5)
tables=embed(np.eye(D))
normeq=sym(e,e)
def symm(X):return (X+X.swapaxes(-2,-1))*.5
def base(g):
    V,U=task(g)
    A=np.stack([u@basis(2)@adj(u) for u in U])
    return np.einsum("ij,idab->ijdab",np.eye(3),A).reshape(3,12,3,3)
def split(V,i,j):
    L=base(V)
    return np.einsum("dij,ji->d",L[i],projector(V[j])).real
def mobasis():
    out=[]
    for i in range(3):
        q=4*i
        out.append(tables[:,q,q]-tables[:,q+1,q+1]-tables[:,q+2,q+2]-tables[:,q+3,q+3])
    return np.stack(out)
class Quad:
    def __init__(self,V,v=th,strength=0):
        self.ora=H=Oracle(V,v)
        self.strength=strength
        self.V,self.U=H.V,H.U
        self.eq=normeq
    def make(self):
        V,H=self.V,self.ora
        parts=[svec[i] for i in range(3)]
        if self.strength>=2:
            for i,j in permutations(range(3),2):
                vec0=split(V,i,j);t=1-abs(V[i].conj()@V[j])**2
                if t>1.e-7:
                    parts.append(vec0/t)
                    if self.strength>=3:parts.append(svec[i]-vec0/t)
        n=self.n=D+10*len(parts)
        rows=[];cones=[];checks=[]
        def expanded(mat):
            v=np.zeros((len(mat),n));v[:,:D]=mat
            return v
        rows.append(expanded(self.eq[None,:]));cones.append(cl.ZeroConeT(1))
        rows.append(expanded(np.eye(D)));cones.append(cl.PSDTriangleConeT(12))
        L=mobasis()
        rows.append(expanded(L));cones.append(cl.NonnegativeConeT(len(L)))
        if self.strength:
            for i,j in combinations(range(3),2):
                M=tables[:,4*i:4*i+4,4*j:4*j+4]
                ops=np.einsum('pij,iab,jcd->pacbd',M,basis(2),basis(2)).reshape((-1,4,4))
                for S in [ops,ops.reshape(-1,2,2,2,2).transpose(0,1,4,3,2).reshape(-1,4,4)]:
                    rows.append(expanded(pack(S).T))
                    cones.append(cl.PSDTriangleConeT(8))
                    checks.append(S)
        for t,f in enumerate(parts):
            Z=np.zeros((n,22))
            Z[:D,:12]=tables@f
            Z[D+10*t:D+10*t+10,12:]=np.eye(10)
            rows.append(Z[:,:12].T)
            cones.extend([cl.SecondOrderConeT(4)]*3)
            for A in [H.T,H.bin]:
                Y=(pack(A).reshape(22,-1)).T@Z.T
                rows.append(Y)
                cones.extend([cl.PSDTriangleConeT(6)]*A.shape[1])
        C=np.vstack(rows)
        b=np.zeros(len(C));b[0]=-1
        self.parts=np.stack(parts)
        self.checks=np.array(checks)
        opts=solver_params()
        opts.tol_gap_abs=1.e-8;opts.tol_gap_rel=1.e-8;opts.tol_feas=1.e-8
        self.solver=cl.DefaultSolver(csc_matrix((n,n)),np.zeros(n),-csc_matrix(C),b,cones,opts)
        return self
    def residual(self,x):
        M=embed(x[:D]);H=self.ora
        B=np.column_stack([self.parts@M,x[D:].reshape(-1,10)])
        loss=[abs(self.eq@x[:D]-1),-np.linalg.eigvalsh(M).min(),-(mobasis()@x[:D]).min()]
        for A in [H.A,H.T,H.bin]:
            loss.append(-np.linalg.eigvalsh(np.tensordot(B,A,axes=1)).min())
        if self.strength:loss.append(-np.linalg.eigvalsh(np.tensordot(x[:D],self.checks,axes=(0,1))).min())
        return max(loss)
    def value(self,Z):
        if not hasattr(self,'solver'):self.make()
        scale=max(1.,np.max(abs(Z)))
        q=np.zeros(self.n);q[:D]=-Z/scale
        self.solver.update(q=q);r=self.solver.solve()
        if 'Infeasible' in str(r.status):return None
        x=np.array(r.x)
        if str(r.status) not in ('Solved','AlmostSolved'):
            if self.residual(x)>2.e-6:return None
        if abs(self.eq@x[:D]-1)>1.e-4:return None
        return -q@x*scale,x
if __name__=="__main__":
    rng=np.random.default_rng(42)
    a0=Oracle(hesse)
    a,X=a0.value(e)
    print("linear",a,a0.residual(X))
    for k in (0,1,2):
        t=time.monotonic()
        q=Quad(hesse,strength=k)
        for j in range(5):
            H=rng.standard_normal(12)
            v,x=q.value(sym(H,e))
            assert abs(a0.value(H)[0]-v)<1.e-4
        print("strength",k,"time",time.monotonic()-t,"res",q.residual(x),"n",q.n)
