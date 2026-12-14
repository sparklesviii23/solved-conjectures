"""Numerical tests for a global polar gradient certificate."""
import sys
sys.path.insert(0,'../qutrit-fourier-width')
from scan import *
from scipy.optimize import minimize
a=(1-VH)/3
def quad(U,p,k=2):
    n=len(p);j=np.asarray(list(combinations(range(n),3)))
    w=abs(np.linalg.det(U[j]))**(2*k)*np.prod(p[j],axis=1)
    j=j[w>1.e-19];w=w[w>1.e-19];w/=w.sum()
    # costs are (s Q + Pauli @ bias)/2
    P=U[:,:,None]*U[:,None,:].conj()
    r=np.linalg.eigh(I-P)[1][:,:,1:]
    Pauli=np.array([[[1,0],[0,1]],[[1,0],[0,-1]],[[0,1],[1,0]],[[0,-1j],[1j,0]]])
    A=(r[:,None]@Pauli@star(r[:,None]))/2
    U0=unitary(U[j].swapaxes(-1,-2))[0]
    E=U0.swapaxes(-1,-2)
    R=E[:,:,:,None]*E[:,:,None,:].conj()
    J=A[j]@R[:,:,None]
    loss=np.trace(J,axis1=-2,axis2=-1).real;loss[:,:,0]-=a
    G=J-star(J);L=len(w)
    Af=np.zeros((L,4*n));Bf=np.zeros((L,4*n));Gf=np.zeros((L,4*n,3,3),complex)
    loc=(np.arange(L)[:,None,None],4*j[:,:,None]+np.arange(4)[None,None,:])
    Af[loc]=loss;Bf[loc]=np.array([1.,0,0,0]);Gf[loc]=G
    Gf=Gf.reshape(L,4*n,9)
    C=Gf.transpose(1,0,2).reshape(4*n,-1)*np.repeat(w**.5,9)
    den=(C@C.conj().T).real
    def sym(B):
        M=(B.T*w)@Af;return (M+M.T)/2
    return sym(Bf),sym(np.ones_like(Bf)*np.repeat(p,4)[None,:]*np.tile([3.,0,0,0],n)),den,Af,Bf,Gf,A,w
def poly(U,p,A,k=2):
    H,H0,B,X,Y,G,Z,w=quad(U,p,k)
    b=(Z.conj()*A[:,None]).sum((-2,-1)).real.ravel()*2
    s=Y@b;f=X@b;g=np.sum(abs(np.einsum('tij,i->tj',G,b))**2,1)
    score=np.array([w@f/(w@s), w@(f-.5*g/s)/(w@s), w@(s*f-.5*g)/(w@(s*s)),w@((f-.5*g/s)/s), ((f-.5*g/s)/s).min()])
    ev=np.array([np.linalg.eigvalsh(A)[-1] for A in [H,H-.5*B,H-1.5*B,H0-.5*B,H0-1.5*B]])
    return np.r_[score,ev]
def table():
    data=list(trials());name=[z[0] for z in data]
    D=np.vstack([poly(*d[1:]) for d in data])
    print('total',len(D))
    for j in range(D.shape[1]):
        i=D[:,j].argmax()
        print('column',j,name[i],'worst',D[i,j],'shortfalls',sum(D[:,j]>1.e-8))
    return D
if __name__=='__main__':table()
