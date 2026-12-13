"""Floating coupling tests at the polar basis and its first Newton tilt.
Per-triplet scores use the mean column cost. All determinant expectations in
the fit are divided by E D^2. The mark matrix itself uses raw iid weights.
"""
from oracle import *
import scipy.linalg as la
def tangent():
    for i,j in combinations(range(3),2):
        for a in [1.,1j]:
            t=np.zeros((3,3),complex)
            t[i,j]=a;t[j,i]=-np.conj(a)
            yield t
K=np.stack(list(tangent()))
K2=K[:,None]@K[None]
K2=(K2+K2.swapaxes(0,1))/2
def rayframe(z):
    X,_=isometry(z)
    u=norm(X)**2
    return X/np.sqrt(u[:,None]),u
def get(r,u,power=2,details=False):
    J,D,raw=moments(r,u,power);L=raw.sum();p=raw/L
    V=r[J].swapaxes(1,2)
    U,_,W=np.linalg.svd(V)
    U=U@W
    Y=U.swapaxes(1,2)
    T=pieces(r)[J]
    # One-column cost before tilting, in the basis coordinates
    B=star(U)[:,None,None]@T@U[:,None,None]
    z=np.einsum("tjljj->tjl",B).real
    f=(p@(z[:,:,0].mean(1)-ah))
    a=u/3
    nu=a@(abs(r@star(r))**4)@a-1/6
    if not details:return -f
    # Conditional second moment and traceless compression
    M=np.zeros_like(T[:,0,0])[:len(r)].copy() if len(J)>=len(r) else np.zeros((len(r),3,3),complex)
    np.add.at(M,J.ravel(),(P(Y)*raw[:,None,None,None]).reshape(-1,3,3))
    Q=I-P(r)
    M=(Q@M@Q)/(3*a[:,None,None])
    M-=Q*np.trace(M,axis1=-2,axis2=-1)[:,None,None]/2
    # Derivative and Hessian of sum of one-column costs /3
    grad=(2/3)*np.einsum('akj,tjlkj->tjla',K.conj(),B).real
    H=(2/3)*(np.einsum('akj,tjkl,blj->tab',K.conj(),B[:,:,0],K,optimize=True)
              +np.einsum('abkj,tjkj->tab',K2.conj(),B[:,:,0],optimize=True)).real
    H=(H+H.swapaxes(1,2))/2
    # Lines through Hesse are O(e^4) in raw weight under a generic perturbation.
    ok=(D>.12)&(np.linalg.eigvalsh(H)[:,0]>.005)
    inv=np.zeros_like(H);inv[ok]=np.linalg.inv(H[ok])
    n=len(r)
    E=np.eye(n)[J]
    Z=np.einsum("tjl,tji->til",z/3,E)
    F=np.einsum("tjla,tji->tila",grad,E)
    base=grad[:,:,0].sum(1)
    cost=Z[:,:,1:].reshape(len(J),-1)
    g=F[:,:,1:].reshape(len(J),-1,6)
    C=p@cost
    # Verify the formula for C directly from the raw mark compression.
    cm=(a[:,None]*np.einsum("nlab,nba->nl",pieces(r)[:,1:],M).real/L).ravel()
    assert np.max(abs(cm-C))<5.e-13
    Y0=z[:,:,0].mean(1)
    P0=Z[:,:,0]-(np.mean(Z[:,:,0],axis=1)[:,None])
    N0=Z[:,:,0]-Y0[:,None]*E.sum(1)/3
    E0=Z[:,:,0]-float(p@Y0)*E.sum(1)/3
    G=F[:,:,0].copy()
    D0=E.sum(1)/3
    # For the E objective, the normalization by total expected price is just
    # a global factor. For N the per-triple denominator changes each derivative.
    variants={'B':(C,g)}
    for nm,cost0,GG in [('E',E0,G),('N',N0,G-D0[:,:,None]*base[:,None,:])]:
        FF=GG-GG.mean(1)[:,None,:]
        cc=cost0-cost0.mean(1)[:,None]
        variants[nm]=(np.r_[C,p@cc],np.concatenate([g,FF],1))
    return dict(c=-f,nu=nu,L=L,M=M,Z=Z,U=U,B=B,J=J,D=D,p=p,g0=base,H=H,inv=inv,variants=variants,T=T,ok=ok,cm=cm)
def energy(d,mode):
    C,G=d['variants'][mode];p=d['p']
    T=np.concatenate([d['g0'][:,None,:],G],1)
    a=np.einsum('tja,tab,tkb,t->jk',T,d['inv'],T,p,optimize=True)*.5
    return C,a[0,0],a[0,1:],a[1:,1:]
def ratio(c,C,A):
    if c<1.e-14:return np.nan,None
    b=np.linalg.pinv(A,rcond=1.e-9)@C
    h=b@A@b
    return np.sqrt(max(0,h/(4*c))),b*np.sqrt(c/max(h,1.e-28))
def direct(d,b):
    # Evaluate an actual unitary, choosing the better of step sizes 0,1/2,1 for each triple.
    if b is None:return np.nan,np.nan,np.nan
    mag=norm(b.reshape(-1,3)).max()
    if mag>1:b=b/mag
    B=d['B']
    b1=b.reshape(-1,3)[d['J']]
    q=B[:,:,0]+np.einsum('tjl,tjlmn->tjmn',b1,B[:,:,1:])
    g=d['g0']+np.einsum('tja,j->ta',d['variants']['B'][1],b)
    step=-np.einsum('tab,tb->ta',d['inv'],g)
    w,U=np.linalg.eigh(1j*np.einsum('ta,ajk->tjk',step,K))
    vals=[]
    for a in [0.,.5,1.]:
        E=(U*np.exp(-1j*a*w)[:,None,:])@star(U)
        vals.append(np.einsum('tkj,tjkl,tlj->t',E.conj(),q,E).real/3-ah)
    cross=d['cm']@b
    tilt=d['p']@(vals[0]-np.min(vals,axis=0))
    return mag,cross/(d['c']+tilt),d['p']@np.min(vals,axis=0)
def report(label,r,u):
    d=get(r,u,details=True)
    s=[label,d['nu'],d['c'],np.linalg.norm(d['M']),np.linalg.norm(d['cm']),float(d['p'][~d['ok']].sum())]
    for mode in ['B','N','E']:
        C,g0,x,A=energy(d,mode)
        s.append(ratio(d['c'],C,A)[0])
        s.append(ratio(d['c']+g0,C-2*x,A)[0])
        if mode=='B':s.extend(direct(d,ratio(d['c'],C,A)[1]))
    return s
if __name__=="__main__":
    rng=np.random.default_rng(744571)
    u=np.ones(9)/3
    labels='seed nu polar_gap mark_F cross_norm skipped_mass B_raw B_adjusted beta_max finite_ratio finite_value N_raw N_adjusted E_raw E_adjusted'.split()
    with open('coupled.csv','w')as fp:
        fp.write(','.join(labels)+'\n')
        def keep(x):
            fp.write(','.join(map(str,x))+'\n')
        for t in (0.,.0001,.001,.005,.01,.03,.075,.15,.25,np.pi/9):
            v=report('phase%.6g'%t,phase(t),u)
            keep(v)
            print(v[0],np.round(v[1:],10),flush=True)
        for t in (0.,.02,.16,np.pi/9):
            center=pack(phase(t)/np.sqrt(3))
            dirs=normalize(rng.normal(size=(64,len(center))))
            for h in (.0001,.001,.01,.05,.15):
                out=[]
                for i,x in enumerate(dirs):
                    v=report('p%.6f_h%.6f_%02d'%(t,h,i),*rayframe(center+h*x))
                    keep(v);out.append(v[1:])
                Y=np.stack(out)
                print('p',t,'h',h,'median nu mark',np.median(Y,0)[[0,2]],'max B direct N E ratios and finite score',np.round(np.max(Y,axis=0)[[5,6,8,10,11,12,13,9]],9),flush=True)
