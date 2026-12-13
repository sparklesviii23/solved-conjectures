"""Two ordinary draws and the complete mixed anchor. The representative on each
ordinary plane is (1-2d)T+d*tr(T)I. All computations are exploratory doubles."""
from features import *
from scipy.stats import qmc
from scipy.linalg import qr
from contextlib import redirect_stdout
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
V=.79313
def floor(d):
    W=np.eye(19)
    for i in [1,5]:
        W[i:i+4,i:i+4]*=1-2*d
        W[i:i+2,i:i+2]+=d
    return W
def eta(row):
    x,y,a,b,h,t=row
    return np.array([0,np.sqrt(h),np.sqrt(1-h)*np.exp(2j*np.pi*t)])
def P(v):return v[:,None]*v[None].conj()
def matrices(row,d):
    A=raw(row[:4])
    A[0,0]=(1-d)*P(I[0])+d*P(eta(row))
    A=np.einsum("tijk,il->tljk",A,floor(d))
    C=A-((1-V)/3)*traces[:,:,None,None]*I
    return C
class Mixed:
    def __init__(self,row,d):
        C=matrices(row,d)
        B=psd(C);E=psd(I)
        cones=[cl.ZeroConeT(1),cl.NonnegativeConeT(1),cl.SecondOrderConeT(4),cl.SecondOrderConeT(4)]
        blocks=[traces.sum(axis=0)[None,:],D[:1]]
        for i in (1,5):
            blocks.append(np.stack([D[i]+D[i+1],D[i]-D[i+1],2*D[i+2],2*D[i+3]]))
        for i,j in permutations(range(3),2):
            cones.append(cl.PSDTriangleConeT(6))
            blocks.append((B[i]-B[j]+V*traces[j,:,None]*E).T)
        HH=np.zeros_like(B[0]);HH[9:17]=psd(H)
        g=[D[17],D[18],-D[17]-D[18]]
        for j in range(3):
            cones.append(cl.PSDTriangleConeT(6))
            blocks.append((B[j]-HH-g[j][:,None]*E).T)
        M=-sp.csc_matrix(np.vstack(blocks))
        b=np.zeros(M.shape[0]);b[0]=-1
        self.s=cl.DefaultSolver(sp.csc_matrix((19,19)),D[0],M,b,cones,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y,np.zeros(10)])
        t=self.s.solve()
        if 'Solved' not in str(t.status)or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x[:9])
def feature(row,d,n=3,hn=4,degree=1,extra=1):
    q,v,e,w=frame(*row[:4])
    U=eta(row);Z=P(U)
    def side(i):
        j=1-i
        t,a,b,c,g=D9[[0,1+4*i,2+4*i,3+4*i,4+4*i]]
        f=c+1j*g
        S=P(q[j])-I/3;R=P(w[i])
        x=row[i]
        h=np.vdot(U,w[i])
        K=np.stack([bil(t,t),bil(t,a),bil(t,b),bil(a,a),bil(a,b),bil(b,b),bil(f,f.conj())])
        out=[]
        for y in [np.vdot(U,S@U).real,np.trace(Z@R@S).real,abs(h)**2*S[0,0].real]:
            for l in basis(x,2):out.extend(K*y*l)
        if extra>1:
            for y in [np.vdot(e[i],Z@w[i])*S[0,0],np.vdot(e[i],S@U)*h]:
                for z in [a,t,b]:out.append(bil(f*y,z))
        return np.array(out)
    F=intra(row[:4],n)
    if extra:F=np.concatenate([F,side(0)+side(1)])
    G=kernels(row[:4],hn,degree)
    W=floor(d)[:9,:9]
    Z=np.concatenate([F,G])
    return W.T@Z@W,len(F)
def shapes(level,seed):
    for i,(x,y,a,t,h,l)in enumerate(qmc.Sobol(6,seed=seed).random_base2(level)):
        if i%7==0:a=1.
        if i%7==1:h=0.
        if i%7==2:h=1.
        if i%7==3:y=x
        if i%7==4:t=1.
        if i%7==5:x,y=.46+.2*x,.46+.2*y
        yield [x,y,np.sqrt(a)*np.cos(np.pi*t),np.sqrt(a)*np.sin(np.pi*t),h,l]
    for x in np.linspace(.01,.7,13):
        for a,b in [(1.,0.),(-1.,0.),(-.2,.78),(-.21,.977),(.0,0.)]:
            for h in [0.,1.]:yield [x,x,a,b,h,0.]
def local(d,n,hn,degree,extra,level,seed):
    rng=np.random.default_rng(seed)
    for r in shapes(level,seed):
        S=Mixed(r,d);x=S.extreme(np.zeros(9))
        if x is None:continue
        X=[x];M,free=feature(r,d,n,hn,degree,extra)
        y=S.extreme(rng.normal(size=9))
        if y is not None:X.append(y)
        yield r,S,X,M,free
def lp(G,r):
    n=G.shape[1];m=len(G)
    A=sp.vstack([sp.csc_matrix(np.c_[-G,np.ones(m)]),sp.eye(n+1,format='csc')[:-1],-sp.eye(n+1,format='csc')[:-1]],format='csc')
    b=np.r_[np.zeros(m),np.ones(n),np.ones(r),np.zeros(n-r)]
    cfg=settings()
    sol=cl.DefaultSolver(sp.csc_matrix((n+1,n+1)),np.r_[np.zeros(r),np.full(n-r,1.e-7),-1.],A,b,[cl.NonnegativeConeT(len(b))],cfg).solve()
    if 'Solved' not in str(sol.status)and sol.r_prim>1.e-6:raise ArithmeticError(str(sol.status))
    x=np.array(sol.x)
    return x[:-1],x[-1],np.array(sol.z[:m])
def train(d,tag,iters=24,level=8,order=3):
    start=time.perf_counter();seed=1887
    opt=(d,order,5,1,1)
    rows=list(local(*opt,level,seed))
    J=[];X=[];T=[];R=[]
    for i,(r,S,L,M,free)in enumerate(rows):
        R.append(r);J.extend([i]*len(L));X.extend(L);T.append(M)
    X=np.stack(X);J=np.array(J);T=np.stack(T)
    G=np.einsum('tjab,ta,tb->tj',T[J],X,X)
    _,U,C=qr(T[:,:free].transpose(0,2,3,1).reshape(-1,free),pivoting=True,mode='economic')
    rank=(abs(U.diagonal())>1.e-8).sum()
    cols=np.r_[C[:rank],np.arange(free,G.shape[1])]
    print('ready',d,len(rows),G.shape,'rank',rank,flush=True)
    for k in range(iters):
        z,gap,mu=lp(G[:,cols],rank)
        w=np.zeros(G.shape[1]);w[cols]=z
        P0=np.einsum('j,tjab->tab',w,T)
        np.savez_compressed(tag+'.npz',R=R,X=X,J=J,w=w,gap=gap,mu=mu,opt=opt)
        if gap<2.e-7:
            print(k,'gap',gap,'collapsed',flush=True)
            break
        new=[]
        for i,(r,S,L,M,_)in enumerate(rows):
            x,h=oracle(S,np.array(L),P0[i],-gap,6)
            if h<.97*gap:
                new.append((h,i,x));L.append(x)
        print(k,'gap',gap,'below',len(new),'worst',min([h for h,i,x in new]+[gap]),'seconds',time.perf_counter()-start,flush=True)
        if not new:break
        j=np.array([i for h,i,x in new]);Y=np.stack([x for h,i,x in new])
        keep=np.unique(np.r_[np.where(mu>1.e-8)[0],np.arange(max(0,len(G)-300),len(G))])
        G=np.vstack([G[keep],np.einsum('tjab,ta,tb->tj',T[j],Y,Y)])
        J=np.r_[J[keep],j];X=np.vstack([X[keep],Y])
    return gap
def test(d,tag,level=9):
    a=np.load(tag+'.npz');w=a['w'];opt=tuple([d]+list(map(int,a['opt'][1:])))
    rng=np.random.default_rng(9456)
    out=[];trained=set(map(tuple,a['R']))
    for r,S,L,M,free in local(*opt,level,9456):
        if tuple(r)in trained:continue
        z=S.extreme(rng.normal(size=9))
        if z is not None:L.append(z)
        x,h=oracle(S,np.array(L),np.einsum('i,iab->ab',w,M),-1e4,12)
        out.append((h,r,x))
    out.sort(key=lambda t:t[0])
    Y=np.stack([x for h,r,x in out])
    Z=Y@floor(d)[:9,:9].T
    eta0=[]
    for i in [1,5]:
        t=Z[:,i]+Z[:,i+1];v=Z[:,i]-Z[:,i+1]
        eta0.append(.5-.5*np.sqrt(v*v+4*(Z[:,i+2]**2+Z[:,i+3]**2))/t)
    assert np.min(eta0)>d-1.e-4
    np.savez_compressed(tag+'-fresh.npz',rows=[r for h,r,x in out],latent=Y,price=Z,loss=[h for h,r,x in out])
    print("fresh",len(out),sum(h< -1.e-7 for h,r,x in out),'min',out[0],"min share",np.min(eta0),flush=True)
    return len(out),sum(h< -1.e-7 for h,r,x in out),float(out[0][0])
def job(d):
    tag='fit%02d'%int(round(100*d))
    with open(tag+'.log','w',buffering=1)as fp,redirect_stdout(fp):
        gap=train(d,tag)
        return d,gap,test(d,tag)
if __name__=="__main__":
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for x in ex.map(job,[.05,.10,.15,.20,.25,.30,.35]):print(*x,flush=True)
