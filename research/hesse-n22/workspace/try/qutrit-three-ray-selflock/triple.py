"""Small real conic forms for ternary mixtures with three distinct labels."""
import numpy as np
from scipy import sparse
import clarabel as cl
I=np.eye(3,dtype=complex)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
H=[np.diag([1,-1,0]),np.diag([1,1,-2])]
for i,j in [(0,1),(1,2),(0,2)]:
    A=np.outer(I[i],I[j]);H.extend([A+A.T,1j*(A-A.T)])
def solve(r,anch):
    V=np.linalg.qr(np.concatenate((r[...,None],np.broadcast_to(I,(3,3,3))),axis=2))[0][:,:,1:]
    P=r[:,:,None]*r[:,None,:].conj()
    # Last coefficient is the affine constant; penultimate is tau.
    n=13 if anch else 17
    E=np.zeros((3,n+1,3,3),complex);blocks=[];cones=[]
    def add(a,c): blocks.append(np.asarray(a));cones.append(c)
    if anch:
        mass=np.zeros(n+1);mass[-1]=-1;mass[:12:4]=1
        add([mass],cl.ZeroConeT(1))
        for i in range(3):
            off=4*i;add(np.eye(n+1)[off:off+4],cl.SecondOrderConeT(4))
            E[i,off]=P[i]
            for j,sign in [((i+1)%3,1),((i+2)%3,-1)]:
                E[j,off]=(I-P[i])/2
                E[j,off+1:off+4]=sign*(V[i]@pauli@V[i].conj().T)/2
    else:
        E[:,-1]=I/3
        for i in range(2):
            E[i,i*8:i*8+8]=H;E[2,i*8:i*8+8]=-np.array(H)
        a,b=np.triu_indices(6);idx=np.argsort(b*6+a);a,b=a[idx],b[idx]
        for e in E:
            M=np.concatenate([np.concatenate([e.real,-e.imag],2),np.concatenate([e.imag,e.real],2)],1)
            add((M[:,a,b]*np.where(a==b,1,np.sqrt(2))).T,cl.PSDTriangleConeT(6))
    for j in range(3):
        m=-V[j].conj().T@E[j]@V[j];m[-2]+=np.eye(2)
        add([m.trace(axis1=1,axis2=2).real,2*m[:,0,1].real,2*m[:,0,1].imag,(m[:,0,0]-m[:,1,1]).real],cl.SecondOrderConeT(4))
    A=np.vstack(blocks);c=np.eye(n)[-1];opts=cl.DefaultSettings();opts.verbose=False
    sol=cl.DefaultSolver(sparse.csc_matrix((n,n)),c,sparse.csc_matrix(-A[:,:n]),A[:,n],cones,opts).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):raise ValueError(sol.status)
    return 1-3*sol.obj_val
def rays(a,b,c,phi):
    G=np.array([[1,a,b],[a,1,c*np.exp(1j*phi)],[b,c*np.exp(-1j*phi),1]])
    e,u=np.linalg.eigh(G)
    if min(e)<-1e-10:raise ValueError('invalid Gram')
    return u*np.sqrt(np.maximum(e,0))
if __name__=='__main__':
    from scipy.optimize import brentq
    import json
    rows=[]
    for name,args in [('pair',lambda x:(x,0,0,0)),('positive',lambda x:(x,x,x,0)),('negative',lambda x:(x,x,x,np.pi))]:
        for anch in (True,False):
            f=lambda x:solve(rays(*args(x)),anch)-.75
            x=brentq(f,.001,.49999 if name=='negative' else .99)
            r=rays(*args(x));e=np.linalg.eigvalsh(r@r.conj().T)
            rows.append(dict(family=name,anch=anch,x=x,D=e.prod(),l=e[0],k=e[-1]/e[0]))
    print(json.dumps(rows,indent=2))
