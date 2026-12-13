"""Oracle for costs with no winning basis on two rays and a pure label."""
from itertools import product,permutations
import os,sys,time,numpy as np,clarabel as cl
import scipy.sparse as sp
from scipy.special import eval_jacobi
from game import psd,H
I=np.eye(3)
D=np.eye(19)
traces=np.stack([D[0],D[1]+D[2],D[5]+D[6]])
def frame(x,y,d,b):
    # d+ib is the complex product of the horizontal directions
    z=d+1j*b
    t=np.sqrt(max(0.,1.-abs(z)**2))
    w=np.array([[0,1,0],[0,z,t]],complex)
    e=np.array([[0,0,1],[0,-t,z.conjugate()]],complex)
    h=np.array([x,y])[:,None]
    return np.sqrt(h)*I[0]+np.sqrt(1-h)*w,np.sqrt(1-h)*I[0]-np.sqrt(h)*w,e,w
def raw(row):
    q,h,e,w=frame(*row)
    A=np.zeros((3,19,3,3),complex)
    A[0,0,0,0]=1
    for i,(v,t) in enumerate(zip(h,e)):
        a=np.outer(v,v.conj());c=np.outer(t,t.conj());b=np.outer(v,t.conj())
        A[i+1,1+4*i:5+4*i]=[a,c,b+b.conj().T,1j*(b-b.conj().T)]
    return A
def program(row,v=.79313):
    A=raw(row)
    C=A-((1-v)/3)*traces[:,:,None,None]*I
    E=psd(I)
    B=psd(C)
    cones=[cl.ZeroConeT(1),cl.NonnegativeConeT(1),cl.SecondOrderConeT(4),cl.SecondOrderConeT(4)]
    blocks=[traces.sum(axis=0)[None,:],D[:1]]
    for i in (1,5):
        blocks.append(np.stack([D[i]+D[i+1],D[i]-D[i+1],2*D[i+2],2*D[i+3]]))
    for i,j in permutations(range(3),2):
        cones.append(cl.PSDTriangleConeT(6))
        blocks.append((B[i]-B[j]+v*traces[j,:,None]*E).T)
    HH=np.zeros_like(B[0])
    HH[9:17]=psd(H)
    g=[D[17],D[18],-D[17]-D[18]]
    for j in range(3):
        cones.append(cl.PSDTriangleConeT(6))
        blocks.append((B[j]-HH-g[j][:,None]*E).T)
    M=-sp.csc_matrix(np.vstack(blocks))
    b=np.zeros(M.shape[0]);b[0]=-1
    return M,b,cones
def settings():
    s=cl.DefaultSettings();s.verbose=False;s.chordal_decomposition_enable=False;s.presolve_enable=False
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-8
    s.max_iter=100;s.max_threads=1
    return s
class Oracle:
    def __init__(self,row,v=.79313):
        M,b,cones=program(row,v)
        self.s=cl.DefaultSolver(sp.csc_matrix((19,19)),D[0],M,b,cones,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y,np.zeros(10)])
        t=self.s.solve()
        if 'Solved' not in str(t.status):
            if 'Infeasible' in str(t.status):return None
            if max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x[:9])
def geometry(N,seed=13):
    from scipy.stats import qmc
    x,y,a,f=qmc.Sobol(4,seed=seed).random_base2(N).T
    return np.column_stack([x*.637415,y*.637415,np.sqrt(a)*np.cos(f*np.pi),np.sqrt(a)*np.sin(f*np.pi)])
def lattice(n=5,m=4):
    for x in np.linspace(0,.63,n):
        for y in np.linspace(0,.63,n):
            if x+1.e-10<y:continue
            for z in np.linspace(-1,1,m+1):
                for b in (np.linspace(0,1,m//2+1) if abs(z)<1 else [0.]):yield x,y,z,b*np.sqrt(1-z*z)
def basis(x,n=4):
    return np.polynomial.chebyshev.chebvander(2*x/.637415-1,n-1)[0]
def feats(row,n=4):
    _,_,e,w=frame(*row)
    out=[]
    for i in range(2):
        j=1-i
        x,y=row[i],row[j]
        r=np.vdot(w[i],w[j]); f=np.vdot(e[i],w[j])
        p=1+4*i
        c=D[p+2]+1j*D[p+3]
        a=np.sqrt(y*(1-y))
        f0=np.array([y-1/3,a*r.real,(1-y)*(abs(r)**2-.5)])
        T=(np.array([D[0],D[p],D[p+1]])[:,None]*f0[:,None]).reshape(-1,19)
        T=np.vstack([T,a*(c*f).real,(1-y)*(c*f*r.conjugate()).real])
        out.append(np.einsum('a,bj->abj',basis(x,n),T).reshape(-1,19)[:,:9])
    return sum(out)
def poly(d,i,j):
    # complex harmonics on S3, degree (i,j) with i>=j.
    return (d**(i-j)).real*eval_jacobi(j,0,i-j,2*abs(d)**2-1)
def harmonics(row,N=5,depth=2):
    x,y,r,b=row
    f=basis(x,depth);g=basis(y,depth)
    profiles=list(zip(f,g))+[(a+c*h,d+c*t) for i,(a,d) in enumerate(zip(f,g)) for h,t in zip(f[:i],g[:i]) for c in (-1,1)]
    H=[poly(r+1j*b,l-j,j) for l in range(1,N+1) for j in range(1+l//2)]
    return -np.kron(H,[a*c for a,c in profiles])
if __name__=="__main__":
    start=time.perf_counter()
    for j,p in enumerate(geometry(6)):
        x=Oracle(p).extreme(D[0,:9])
        if j<3:print('stance',p,x)
    print('time',time.perf_counter()-start)
    print('feature sizes',feats(p).shape,harmonics(p).shape)
