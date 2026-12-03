from search import *
from scipy.optimize import minimize
import cvxpy as cp
def witness(r):
    # Minimize scaled sandwich ratio, then select minimum squared weight norm on the optimum face.
    P=r[:,:,None]*r[:,None,:].conj()
    w=cp.Variable(7,nonneg=True);k=cp.Variable()
    S=sum(w[i]*P[i] for i in range(7))
    opts=dict(solver='CLARABEL',tol_gap_abs=1e-10,tol_feas=1e-10)
    cp.Problem(cp.Minimize(k),[S-I>>0,k*I-S>>0]).solve(**opts)
    x=w.value.copy();bound=float(k.value)
    try:
        cp.Problem(cp.Minimize(cp.sum_squares(w)),[S-I>>0,(bound+1e-8)*I-S>>0]).solve(**opts)
        if w.value is not None:x=w.value
    except cp.SolverError:pass
    x=np.maximum(x,0);x[x<1e-7]=0;return x/x.sum()
def eval_mix(h,tr,x):
    m=tr@x;v=h@x;active=m>1e-13
    return 1-3*np.max((v[:,0]+np.linalg.norm(v[:,1:],axis=1))[active]/m[active])
def rule_ab(h,tr,d,p):
    n=h.shape[-1];base=np.zeros(n);base[:35]=p;z=h@base;m=tr@base
    # Positive eigenlines of Delta; zero traceless matrices use isotropic density.
    e=z[:,1:];direction=e/np.maximum(np.linalg.norm(e,axis=1)[:,None],1e-15)
    target=(h[:,0]+np.einsum('ij,ijn->in',direction,h[:,1:]))
    worst=np.divide(z[:,0]+np.linalg.norm(e,axis=1),m,out=np.zeros(7),where=m>1e-13)
    # Anchor and jointly steer the two nonanchor columns against exposed transverse directions.
    penalty=np.exp(30*(worst-worst.max()))/np.maximum(m,.02)
    b=(penalty@target)[35:].reshape(-1,4)[:,1:];b=-b/np.maximum(np.linalg.norm(b,axis=1)[:,None],1e-15)
    N=len(b);atoms=np.zeros((N,n))
    for j in range(N):atoms[j,35+4*j:39+4*j]=np.r_[1,b[j]]
    am=atoms@tr.T;az=np.einsum('in,kjn->ikj',atoms,h)
    best=eval_mix(h,tr,base)
    for f in (1/32,1/16,1/8,1/4,1/2,3/4,1):
        mass=(1-f)*m+f*am;Z=(1-f)*z+f*az
        loss=Z[:,:,0]+np.linalg.norm(Z[:,:,1:],axis=2)
        best=max(best,float((1-3*np.max(np.divide(loss,mass,out=np.zeros_like(loss),where=mass>1e-13),axis=1)).max()))
    C=h[:,1:,:35].reshape(21,35);J=np.eye(35)-np.ones((35,35))/35
    x=p-J@C.T@np.linalg.solve(C@J@C.T+1e-6*np.eye(21),C@p);x=np.maximum(x,0);x/=x.sum()
    B=eval_mix(h[:,:,:35],tr[:,:35],x)
    for i in np.flatnonzero(d>=121/169):B=max(B,eval_mix(h[:,:,i:i+1],tr[:,i:i+1],np.ones(1)))
    return best,B
def costs(r,h,p,keys,Y):
    s=Y[:,:,0];dirs=Y[:,:,1:];tri=np.array(T)
    st=s[:,tri].sum(2);w=p[None,:]*st;w/=w.sum(1)[:,None]
    H=np.einsum('biz,izn->bn',Y,h)
    g=H[:,35:].reshape(len(Y),-1,4)
    L=g[:,:,0]-np.linalg.norm(g[:,:,1:],axis=2)
    ids=np.array([T.index(tuple(sorted(key))) for key in keys])
    a=w[:,ids]/3;norm=.5*(1+a.sum(1))
    # omit invalid anchors, renormalize; common norm cancels in visibility.
    loss=(w*H[:,:35]).sum(1)+(a*L).sum(1)
    allowance=(w*st).sum(1)+(a*st[:,ids]).sum(1)
    return 1-3*loss/allowance
def matrices(Y,V):
    # coordinates y describe trace and a 3-vector of length <= trace
    a,b,c,d=np.moveaxis(Y,-1,0);loc=np.empty((*a.shape,2,2),complex)
    loc[...,0,0]=(a+d)/2;loc[...,1,1]=(a-d)/2;loc[...,0,1]=(b+1j*c)/2;loc[...,1,0]=loc[...,0,1].conj()
    return V@loc@V.conj().swapaxes(-1,-2)
pairs=np.array([(i,j) for i in range(7) for j in range(7) if i!=j])
def residual(Y,V):
    M=matrices(Y,V);i,j=pairs.T;s=Y[:,:,0]
    return np.max((s[:,j]-10*s[:,i])/12+np.linalg.eigvalsh(M[:,i]-M[:,j])[...,-1],axis=1)
def feasible(Y,V):
    R=residual(Y,V);a=np.maximum(R+2e-7,0);a/=a+1/28-2e-7
    Y=Y*(1-a[:,None,None]);Y[:,:,0]+=a[:,None]/7
    return Y
def rule_c(r,h,p,keys,V,seed=1749):
    rng=np.random.default_rng(seed);best=3;witness_y=None
    for step in (1.,.6,.3,.15,.07,.03,.01):
        count=64
        s=np.exp(rng.normal(size=(count,7))*.55);s[:count//3]=1;s/=s.sum(1)[:,None]
        u=rng.normal(size=(count,7,3));u/=np.linalg.norm(u,axis=2)[:,:,None]
        y=np.concatenate((s[:,:,None],u*s[:,:,None]),axis=2)
        if witness_y is not None:y=(1-step)*witness_y+step*y
        else:y[0,:,0]=1/7;y[0,:,1:]=0
        y=feasible(y,V);vs=costs(r,h,p,keys,y);idx=np.argmin(vs)
        if vs[idx]<best:best=float(vs[idx]);witness_y=y[idx]
    assert residual(witness_y[None],V)[0]<0
    return best,witness_y
def boundary(j):
    # Rational phases on each coordinate circle. One antipodal pair, one triangle.
    from fractions import Fraction as F
    points=[(1,0,1),(-1,0,1),(1,0,1),(-3,4,5),(-3,-4,5),(1,0,1),(1,0,1)]
    variants=[(-5,12,13),(-7,24,25),(-15,8,17),(-21,20,29),(-9,40,41)]
    points[3]=variants[j%5];points[4]=(*variants[(j//5)%5][:1],-variants[(j//5)%5][1],variants[(j//5)%5][2])
    r=np.zeros((7,3),complex)
    for i,(a,b,c) in enumerate(points):r[i,0]=1;r[i,1 if i<2 or i==5 else 2]=complex(a,b)/c*(.5 if i>=5 else 1)
    phase=r[2:5,2];v=np.linalg.solve(np.array([np.ones(3),phase.real,phase.imag]),[.5,0,0])
    return unit(r),np.r_[.25,.25,v,0,0],points
def test(args):
    k,r,w=args;r=unit(r)
    if w is None:w=witness(r)
    h,tr,keys,_,d,V=build(r,True);p=w[np.array(T)].prod(1)*d;p/=p.sum()
    A,B=rule_ab(h,tr,d,p);C,y=rule_c(r,h,p,keys,V)
    return dict(name=k,A=A,B=B,C=C,R=float(residual(y[None],V)[0]),y=y.tolist(),w=w.tolist())
if __name__=='__main__':
    data=[(n,c['r'],None) for n,c in saved().items()]
    adv=list(map(json.loads,open('adversaries.jsonl')))
    data+= [('attack-'+c['name'],np.array(c['r'][0])+1j*np.array(c['r'][1]),None) for c in adv]
    data+=[(f'boundary-{j}',*boundary(j)[:2]) for j in range(25)]
    with ProcessPoolExecutor(5) as pool,open('rules.jsonl','w') as f:
        for x in pool.map(test,data):print(json.dumps(x),file=f,flush=True)
