"""Batched double-precision directional certificate rows. Vectors are stored as columns in R[..., :, None]."""
import itertools
from functools import lru_cache
import torch as T
from math import comb
T.set_default_dtype(T.float64)
COST=43253/4759518
def trace(A): return A.diagonal(dim1=-2,dim2=-1).sum(-1).real
def dot(x,y): return (x.conj()*y).sum(-1)
def outer(x): return x[...,None]*x[...,None,:].conj()
def root(x): return x.clamp_min(0).sqrt()
def realgram(v): return (v.conj()@v.transpose(-1,-2)).real
def sqrt_rank2(B,Q,det):
    d=root(det)
    return (B+d[...,None,None]*Q)/root(trace(B)+2*d).clamp_min(1e-18)[...,None,None]
@lru_cache(None)
def indices(n,device):
    triples=list(itertools.combinations(range(n),3))
    pos={t:i for i,t in enumerate(triples)}
    rows=[(k,i,j) for k in range(n) for i in range(n) for j in range(n) if i!=k and j!=k]
    keys=sorted(set(tuple(sorted(t)) for t in rows))
    groups={t:i for i,t in enumerate(keys)}
    idx=lambda a:T.tensor(a,dtype=T.long,device=device)
    return (idx(triples),idx(rows),idx([pos.get(tuple(sorted(t)),0) for t in rows]),
            idx([groups[tuple(sorted(t))] for t in rows]),keys)
def properties(c,R,Y):
    P=outer(R)
    H=T.einsum('bn,bnij,bnkl->bikjl',c.to(Y.dtype),P,Y).reshape(-1,9,9)
    E=T.eye(3,device=c.device,dtype=R.dtype)
    B=T.stack([(outer(E[i]) if i==j else (E[i,:,None]*E[j,None,:]+E[j,:,None]*E[i,None,:])/2**.5).flatten()
               for i in range(3) for j in range(i,3)],dim=-1)
    return T.linalg.eigvalsh(B.mH@H@B)[:,0]
def jacobi(l,m,x):
    return sum(comb(l,k)*comb(l+m,l-k)*((x-1)/2)**(l-k)*((x+1)/2)**k for k in range(l+1))
def rows(c,R,Y,flag=None):
    batch,n=c.shape
    triples,ordered,pos,groups,keys=indices(n,c.device)
    k,i,j=ordered.T
    ident=T.eye(3,device=c.device,dtype=R.dtype)
    P=outer(R); Q=ident-P
    A=R.conj()@R.transpose(1,2)
    height=A.abs()
    x=height.square().clamp(0,1)
    gauge=T.where(height>1e-14,A.conj()/height.clamp_min(1e-20),T.ones_like(A))
    phi=R[:,None]*gauge[...,None]-height[...,None]*R[:,:,None]
    t=phi.abs().square().sum(-1)
    s=trace(Y)
    d=((s.square()-trace(Y@Y))/2).clamp_min(0)
    # a[b,i,j] = <ray j | Y_i | ray j>
    a=T.einsum('bjp,bipq,bjq->bij',R.conj(),Y,R).real.clamp_min(0)
    q=a.transpose(1,2); p=(s[:,None,:]-q).clamp_min(0)
    B=Q[:,:,None]@Y[:,None]@Q[:,:,None]
    C=sqrt_rank2(B,Q[:,:,None],x*d[:,None,:])
    U=sqrt_rank2(Y,Q,d)
    vec=(C@phi[...,None]).squeeze(-1)
    normB=B/root(p).clamp_min(1e-15)[...,None,None]
    H=realgram(U.flatten(-2))
    # Polar and three plane-optimized branches for each distinct triple.
    X=R[:,triples].transpose(-1,-2)
    u,sv,vh=T.linalg.svd(X,full_matrices=False)
    W=u@vh
    Z=W.mH[:,:,None]@Y[:,triples]@W[:,:,None]
    polar=sum(Z[:,:,h,h,h].real for h in range(3))
    giv=[]; anchor=[]
    for h in range(3):
        v,w=(h+1)%3,(h+2)%3
        M=Z[:,:,v]-Z[:,:,w]
        gap=root((M[:,:,v,v].real-M[:,:,w,w].real).square()+4*M[:,:,v,w].abs().square())
        giv.append(Z[:,:,h,h,h].real+(Z[:,:,v,v,v].real+Z[:,:,v,w,w].real+Z[:,:,w,v,v].real+Z[:,:,w,w,w].real-gap)/2)
        A1=B[:,triples[:,h],triples[:,v]]
        A2=B[:,triples[:,h],triples[:,w]]
        D=A1-A2
        anchor.append((trace(A1)+trace(A2)-root(2*trace(D@D)-trace(D).square()))/2)
    core=T.stack([polar,*anchor]).amin(0)
    g1=T.stack(giv).amin(0)
    vol=sv.prod(-1).square()[:,pos]*(i!=j)
    m=3-c[:,k]
    ck=c[:,k]
    avg=lambda h:(h[:,k,i]+h[:,k,j])/2
    si,sj,sk=s[:,i],s[:,j],s[:,k]
    avs=(si+sj)/2
    cond=m*avs+ck*sk
    incl=m.square()/2*vol*(si+sj+sk)
    free={'pivot trace':3*sk-cond,'inclusion':incl-cond,
          'line total':3*m*avg(q)-cond,
          'row Parseval':m*m*(a[:,i,j]+a[:,j,i])/2 +m*ck*avg(q)-m*avs}
    # For fixed i, sum_{j != k} c_j a_ij = s_i-c_k a_ik.
    ip=dot(phi[:,k,i],phi[:,k,j])
    tt=t[:,k,i]*t[:,k,j]
    z=ip/root(tt).clamp_min(1e-15)
    low=height[:,k,i]*height[:,k,j]*ip.real
    for name,f in [('p',p),('q',q),('a_ki',a),('sqrt det',root(d)[:,None].expand_as(p))]:
        fi,fj=f[:,k,i],f[:,k,j]
        free['radial '+name]=(fi*(t[:,k,j]-2/m)+fj*(t[:,k,i]-2/m))/2
        free['vector '+name]=ip.real*(fi*height[:,k,j]+fj*height[:,k,i])/2
    # Compress before indexing triples, keeping every cost block attached to its own i.
    Dphi=outer(phi)
    pmat=p[...,None,None]
    B2=(B@B)/T.where(pmat>0,pmat,1)
    root_block=root(pmat)*C
    operators={
        'B':B,'B2/p':B2,'sqrt(p) sqrt(B)':root_block,
        't B':t[...,None,None]*B,'(1-t) B':(1-t)[...,None,None]*B,
        'p D':pmat*Dphi,'q D':q[...,None,None]*Dphi,
        'Jordan B D':(B@Dphi+Dphi@B)/2,'sqrt(B) D sqrt(B)':outer(vec),
        'p Yk':pmat*Y[:,:,None],'q Yk':q[...,None,None]*Y[:,:,None],
        't Yk':t[...,None,None]*Y[:,:,None]}
    # S=1 throughout, so the two quadratic-in-cost columns have a fixed scale.
    phi_i,phi_j=phi[:,k,i],phi[:,k,j]
    for name,block in operators.items():
        Hi,Hj=block[:,k,i],block[:,k,j]
        apply=lambda op,v:(op@v[...,None]).squeeze(-1)
        quad=(dot(phi_j,apply(Hi,phi_j))+dot(phi_i,apply(Hj,phi_i))).real/2
        free['plane '+name]=m*quad-avg(trace(block))
        if name in ('B','B2/p','sqrt(p) sqrt(B)'):
            cross_i=dot(phi_j,apply(Hi,phi_i))*height[:,k,j]
            cross_j=dot(phi_i,apply(Hj,phi_j))*height[:,k,i]
            free['offdiag '+name]=(cross_i+cross_j).real/2
    def overlap(F):
        return dot(F[:,k,i].flatten(-2),F[:,k,j].flatten(-2)).real
    def restore(pair,ki,kj,kk):
        return m*m*pair+m*ck*(ki+kj)+ck.square()*kk
    # Contact acts on the LEFT in sqrt(Y_i) Q_k.
    V=U[:,None]@Q[:,:,None]
    Fk=V[:,k,k]
    proj=restore(overlap(V),dot(Fk.flatten(-2),V[:,k,i].flatten(-2)).real,
                 dot(Fk.flatten(-2),V[:,k,j].flatten(-2)).real,trace(Fk.mH@Fk))
    g=root(p[:,k,i]*p[:,k,j])
    posf={'global Bessel':2*cond-restore(H[:,i,j],H[:,k,i],H[:,k,j],sk),
          'projected Bessel':2*(m*avg(p)+ck*sk)-proj,
          'centered first mode':(avg(p)-g)/m-low*g,
          'centered Bloch mode':2*(avg(p)-g)/m-tt*(2*z.abs().square()-1)*g}
    factors={'p':g,'q':root(q[:,k,i]*q[:,k,j]),'a_ki':root(a[:,k,i]*a[:,k,j]),
             'B root':overlap(C),'B normalized':overlap(normB),'B root phi':dot(vec[:,k,i],vec[:,k,j]).real,
             'global HS':H[:,i,j],'trace':root(si*sj)}
    for degree,order in ((0,1),(1,0),(0,2),(1,1),(2,0),(2,2),(3,0)):
        K=(z**order).real*jacobi(degree,order,2*z.abs().square()-1)
        for power in (1,2):
            for name,val in factors.items():
                posf[f'K {degree} {order} {power} {name}']=tt**power*K*val
    lc=m*m/2*vol*core[:,pos]
    lg=m*m/2*vol*g1[:,pos]
    # Theorem 1 is an explicit optional branch on a supplied exact flag decomposition.
    fs=T.zeros_like(lc)
    if flag is not None:
        f=flag
        assert T.all((height[:,f]*(T.arange(n,device=c.device)!=f)).abs()<1e-9) and T.all((c[:,f]-1).abs()<1e-9)
        others=triples!=f
        mask=(~others).any(-1)
        ab=triples[mask][others[mask]].reshape(-1,2)
        v,w=ab.T
        # y_f,a = tr Y_f (I-P_f-P_a) on the flag plane.
        lin=q[:,f,v]+q[:,f,w]+2*s[:,f,None]-a[:,f,v]-a[:,f,w]
        upper=5/6*root(p[:,f,v]*p[:,f,w])*(1-root(1-x[:,v,w]))+lin/12
        h=T.zeros_like(core); h[:,mask]=upper
        fs=cond/12-m*m/2*vol*h[:,pos]
    posf['flag theorem']=fs
    jc=m*(x[:,k,i]*q[:,k,i]+x[:,k,j]*q[:,k,j])/2-COST*cond
    names=['tau',*free,*posf,'cost cut']
    mat=T.stack([-cond,*[-v for v in free.values()],*posf.values(),jc,lc,lg],-1)
    # range of i,j excludes k and allows i=j; case/cost-specific S normalization.
    prob=ck*c[:,i]*c[:,j]/(3*m*m)
    summed=T.zeros((batch,len(keys),mat.shape[-1]),device=c.device,dtype=c.dtype)
    summed.index_add_(1,groups,mat*prob[...,None])
    mass=T.zeros_like(summed[:,:,0]); mass.index_add_(1,groups,prob)
    return mat,summed/mass[...,None],prob,names,len(free)
