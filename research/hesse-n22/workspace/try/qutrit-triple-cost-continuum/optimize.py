from fast import *
from scipy.optimize import minimize
from functools import lru_cache
from triples import H,linear_plane,traces
step=1.e-6
DD=np.vstack([np.zeros((1,19)),step*np.eye(19),-step*np.eye(19)])
basis=np.eye(29)
dtr=np.pad(traces,((0,0),(7,0)))
st=dtr.sum(axis=0)
dual=-np.einsum("tip,tk->kip",H,basis[19:27])
g0=np.stack([basis[27],basis[28],-basis[27]-basis[28]])
idx=np.array(list(permutations(range(3),2)))
def vals(A,X):
    M=np.einsum('nkij,k->nij',A,X)
    val,W=np.linalg.eigh(M)
    grad=np.einsum('nip,nkij,njp->npk',W.conj(),A,W).real
    return val.ravel(),grad.reshape(-1,29)
W2=np.zeros((3,29,2,2),complex)
for k in range(3):W2[k,7+k*4:11+k*4]=P
def constraints(X,v=.79313):
    alpha=(1-v)/3
    V,Q=forms(X[None,:7]+np.vstack([np.zeros(7),step*np.eye(7),-step*np.eye(7)]))
    Z=Aplanes(Q[:9])
    A=np.zeros((3,29,3,3),complex)
    A[:,7:19]=Z[0]
    A-=alpha*col(dtr)*I
    i,j=idx.T
    B=np.concatenate([A[i]-A[j]+v*col(dtr[j])*I,A+dual[None]-col(g0)*I])
    M=np.einsum('nkij,k->nij',B,X)
    val,W=np.linalg.eigh(M)
    # The first four positive and the first four negative perturbations give the angular derivatives.
    D0=np.einsum('tnkij,k->ntij',(Aplanes(Q[1:5])-Aplanes(Q[8:12]))/(2*step),X[7:19])
    B[:,:4]=np.concatenate([D0[i]-D0[j],D0])
    grad=np.einsum("nip,nkij,njp->npk",W.conj(),B,W).real
    F,J=vals(W2,X)
    a=X[None,4:7]+np.vstack([np.zeros(3),step*basis[:7,4:7],-step*basis[:7,4:7]])
    P0=outer(V,V)
    R=I-(col(a)*P0).sum(axis=1)
    # The complement consists of three remaining effects with total weight >=3*.38715/2.
    C=np.linalg.eigvalsh(R)
    w=np.roll(a,1,1)
    x=ct(P0,np.roll(P0,1,1))
    xs=a+w
    m=(xs+np.sqrt(np.maximum((a-w)**2+4*a*w*x,0)))/2
    g=np.column_stack([C,xs-.38715,m-.3868,3.-a.sum(axis=1)-3*.38715/2])
    E=np.pad((g[1:8]-g[8:]).T/(2*step),((0,0),(0,22)))
    return np.r_[F,val.ravel(),g[0]],np.vstack([J,grad.reshape(-1,29),E])
def obj(X,F):
    r=score(X[:19]+DD,F)
    return 40*r[0],np.r_[20*(r[1:20]-r[20:])/step,np.zeros(10)]
limits=[(0,np.pi/2)]*3+[(0,np.pi)]+[(.13174,.995181054)]*3+([(0.,1.)]*2+[(-.5,.5)]*2)*3+[(-2.,2.)]*10
def optimize(b,F,v=.79313,cap=120):
    @lru_cache(maxsize=3)
    def calc(r):return constraints(np.array(r),v)
    def c(x):return calc(tuple(x))
    return minimize(obj,b,args=(F,),jac=True,bounds=limits,method='SLSQP',
                 constraints=[dict(type='eq',fun=lambda x:st@x-1,jac=lambda x:st),
                              dict(type='ineq',fun=lambda x:c(x)[0],jac=lambda x:c(x)[1])],
                 options=dict(ftol=5.e-10,maxiter=cap))
def init(row,y,v=.79313):
    Q=build([row])[1][0]
    o=Oracle(Q,0,v)
    x=o.extreme(y)
    if x is None:return
    q=np.r_[angles(row),o.s.get_solution().x]
    return q
def test():
    R=dataset(5,311,3,'physical')
    q=np.random.default_rng(515).normal(size=29);q[:7]=angles(R[0])
    v,g=constraints(q)
    h=np.array([(constraints(q+1.e-6*t)[0]-constraints(q-1.e-6*t)[0])/2.e-6 for t in basis]).T
    print("gradient",abs(g-h).max());assert abs(g-h).max()<2.e-6
    val=[]
    for r in R:
        b=init(r,np.zeros(12))
        if b is not None:val.append(min(constraints(b)[0][:33]))
    print("local solves",len(val),"worst",min(val))
    assert min(val)>-1.e-5
if __name__=="__main__":test()
