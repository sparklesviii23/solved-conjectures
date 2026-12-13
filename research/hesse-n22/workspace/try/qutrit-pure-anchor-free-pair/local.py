from formula import *
from scipy.optimize import minimize
from functools import lru_cache
phase_step=2.e-6
DD=np.vstack([np.zeros((1,13)),phase_step*np.eye(13),-phase_step*np.eye(13)])
basis=np.eye(23)
dtr=np.pad(traces,((0,0),(4,0)))
st=dtr.sum(axis=0)
unit=basis[4]
def costs(R):
    a,b,u,p=R[:,:4].T
    r=np.cos(u)*np.exp(1j*p);v=np.sin(u)
    W=np.zeros((len(R),2,3),complex)
    T=W.copy()
    W[:,0,1]=1.;W[:,1,1]=r;W[:,1,2]=v
    T[:,0,2]=1.;T[:,1,1]=-v;T[:,1,2]=r.conj()
    h=np.cos(R[:,:2,None])*I[0]-np.sin(R[:,:2,None])*W
    C=h[:,:,:,None]*T[:,:,None,:].conj()
    D=np.stack([h[:,:,:,None]*h[:,:,None,:].conj(),T[:,:,:,None]*T[:,:,None,:].conj(),C+C.swapaxes(2,3).conj(),1j*(C-C.swapaxes(2,3).conj())],axis=2)
    A=np.zeros((len(R),3,9,3,3),complex)
    A[:,0,0,0,0]=1.
    A[:,1,1:5]=D[:,0];A[:,2,5:9]=D[:,1]
    return A
dual=-np.einsum("tip,tk->kip",H,basis[13:21])
g0=np.stack([basis[21],basis[22],-basis[21]-basis[22]])
idx=np.array(list(permutations(range(3),2)))
def vals(A,X):
    M=np.einsum('nkij,k->nij',A,X)
    val,W=np.linalg.eigh(M)
    grad=np.einsum('nip,nkij,njp->npk',W.conj(),A,W).real
    return val.ravel(),grad.reshape(-1,23)
Q2=np.array([[[1,0],[0,0]],[[0,0],[0,1]],[[0,1],[1,0]],[[0,1j],[-1j,0]]])
W2=np.zeros((2,23,2,2),complex)
W2[0,5:9]=W2[1,9:13]=Q2
def constraints(X,v=.79313):
    # The first four derivatives are angular. Insert them after evaluating
    # the affine matrix and diagonalizing its value.
    alpha=(1-v)/3
    Z=costs(X[None,:4]+np.vstack([np.zeros(4),phase_step*np.eye(4),-phase_step*np.eye(4)]))
    A=np.zeros((3,23,3,3),complex)
    A[:,4:13]=Z[0]
    A-=alpha*dtr[:,:,None,None]*I
    i,j=idx.T
    B=np.concatenate([A[i]-A[j]+v*dtr[j,:,None,None]*I,A+dual[None]-g0[:,:,None,None]*I])
    M=np.einsum('nkij,k->nij',B,X)
    val,W=np.linalg.eigh(M)
    D0=np.einsum('tnkij,k->ntij',(Z[1:5]-Z[5:])/(2*phase_step),X[4:13])
    B[:,:4]=np.concatenate([D0[i]-D0[j],D0])
    grad=np.einsum("nip,nkij,njp->npk",W.conj(),B,W).real
    F,J=vals(W2,X)
    return np.r_[X[4],F,val.ravel()],np.vstack([unit,J,grad.reshape(-1,23)])
def obj(X,data):
    r=terms(X[:13]+DD,data)
    return 100*r[0],np.r_[50*(r[1:14]-r[14:])/phase_step,np.zeros(10)]
limits=[(0,upper)]*2+[(0,np.pi/2),(0,np.pi)]+[(0.,1.)]+([(0.,1.)]*2+[(-.5,.5)]*2)*2+[(-2.,2.)]*10
def optimize(b,data=resources,v=.79313,cap=180):
    @lru_cache(maxsize=3)
    def calc(r):return constraints(np.array(r),v)
    def c(x):return calc(tuple(x))
    return minimize(obj,b,args=(data,),jac=True,bounds=limits,method='SLSQP',
                 constraints=[dict(type='eq',fun=lambda x:st@x-1,jac=lambda x:st),
                              dict(type='ineq',fun=lambda x:c(x)[0],jac=lambda x:c(x)[1])],
                 options=dict(ftol=5.e-11,maxiter=cap))
def init(row,y,v=.79313):
    o=Oracle(row,v)
    x=o.extreme(y)
    if x is None:return
    q=np.r_[angles(row),o.s.get_solution().x]
    return q
def test():
    R=geometry(5,311)
    Z=costs(np.array([angles(r)for r in R]))
    r=np.max(abs(Z-np.stack([raw(t)[:,:9]for t in R])))
    print("planes",r);assert r<1.e-10
    q=np.random.default_rng(515).normal(size=23)
    v,g=constraints(q)
    h=np.array([(constraints(q+1.e-6*t)[0]-constraints(q-1.e-6*t)[0])/2.e-6 for t in basis]).T
    print("gradient",abs(g-h).max());assert abs(g-h).max()<2.e-6
    val=[]
    for r in R:
        b=init(r,np.zeros(9))
        if b is not None:val.append(min(constraints(b)[0]))
    print("local solves",len(val),"worst",min(val))
    assert min(val)>-1.e-5
if __name__=="__main__":test()
