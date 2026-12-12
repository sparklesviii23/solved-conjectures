"""SDP cuts for a shared default W, common to every triple."""
import smooth
from shared import *
from cone import psd,H,sigma,adj
from gate import I
def four(r,alpha=1/12,mini=10,full=True):
    # Cost coordinates for 3 contacts, arbitrary PSD default; 4 ternary dual feasible witnesses.
    v=np.linalg.svd(r[:,None,:].conj(),full_matrices=True)[2]
    V=adj(v)[:,:,1:]
    basis=V[:,None]@sigma@adj(V)[:,None]/2
    W=np.array([I/3,*H])
    tri=list(itertools.combinations(range(4),3)) if full else [(0,1,2)]
    n=21+10*len(tri)
    Y=np.zeros((4,n,3,3),complex)
    T=np.eye(n)[0:13:4]
    for i in range(3):Y[i,i*4:i*4+4]=basis[i]
    Y[3,12:21]=W
    mats=[psd(Y[3])]
    for i,j in itertools.permutations(range(4),2):
        mats.append(psd(Y[j]-Y[i]+((1-2*alpha)*T[i]-alpha*T[j])[:,None,None]*I))
    for k,j in enumerate(tri):
        b=21+10*k
        E=Y[list(j)]-alpha*T[list(j),:,None,None]*I
        E[:,b:b+8]+=H
        E[0,b+8]=E[1,b+9]=I;E[2,b+8:b+10]=-I
        mats.extend([psd(f) for f in E])
    rows=np.vstack([T[:3].sum(0),T[:3]-T[3],mini*T[3]-T[:3],np.eye(n)[:12],*mats])
    b=np.zeros(len(rows));b[0]=-1
    cones=[cl.ZeroConeT(1),cl.NonnegativeConeT(6)]+[cl.SecondOrderConeT(4)]*3+[cl.PSDTriangleConeT(6)]*len(mats)
    opt=cl.DefaultSettings();opt.verbose=False;opt.max_threads=1
    opt.chordal_decomposition_enable=False
    sol=cl.DefaultSolver(sparse.csc_matrix((n,n)),np.zeros(n),sparse.csc_matrix(-rows),b,cones,opt)
    return sol,basis,W,n
def common(x,base,terms,d):
    for k in range(d+1):
        for v in terms:yield (2*x-1)**k*v
    for k in range(d+2):
        for v in base:yield (2*x-1)**k*v
def feats(r,W,D=1):
    P=r[:,:,None]*r[:,None,:].conj()
    F=0.
    for i,j,k in itertools.permutations(range(3)):
        X,Y,Z=P[i],P[j],P[k];L=Z-I/3
        x=np.trace(X@Y).real
        a,b,c=[np.trace(z@L).real for z in (X,Y,X@Y)]
        mats=[I,X,X@Y]
        vals=[I*a,I*c,X*a,X*b,X*c,X@Y*a,X@Y*c,L,X@L,X@Y@L]
        F=F+np.einsum('iab,jba->ij',np.stack(list(common(x,mats,vals,D))),W).real
    return F
def amend(p,q,s,t,x,m,U,D=1):
    h,y,z,d,e,c=U
    u=(p+q)/3
    def V(p,q,d,e):
        a,b,w=u-p-q*x,u-p*x-q,-2*u*x
        mats=[f*(1-p-q) for f in (h,d,c)]
        vals=[h*a,h*w,d*a,d*b,d*w,c*a,c*w,u*h-p*d-q*e,(u-p)*d-q*c,(u-q)*c-p*x*d]
        return m*np.stack(list(common(x,mats,vals,D)))
    return V(p,q,d,e)+V(q,p,e,d)
def pool0(alpha,D=2,extra=2,kw=1):
    pool=[];cuts=[]
    for r in grid(np.random.default_rng(42),0):
        so,B,W,n=four(r,alpha,full='LITE' not in os.environ)
        u=so.solve()
        if 'Solved' not in str(u.status):continue
        X=features(r,B,D,extra).sum(0)
        G=feats(r,W,kw)
        F=np.zeros((len(X)+len(G),21))
        F[:len(X),:12]=X;F[len(X):,12:]=G
        pool.append((so,F,n))
        cuts.append(F@u.x[:21])
    return pool,cuts
def run(m,N,nx,loops,kw=1):
    t0=clock()
    g=Pair(N,nx,m,addition=lambda *a:amend(*a,kw),nadd=10*(kw+1)+3*(kw+2))
    pool,cuts=pool0(g.g.al,kw=kw)
    g.trips(cuts,[('init',i) for i in range(len(pool))])
    print('shared m',m,'nodes',g.g.n,g.g.w,'pairs',len(g.layout),'geometries',len(pool),'fields',g.d,'time',clock()-t0,flush=True)
    for it in range(loops):
        Z=g.solve();z=Z[:g.d]
        print(it,'margin %.7g rows %d time %.2f'%(Z[-1],len(g.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,n) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(n-21)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(F@r.x[:21]);tags.append(('trip',i,it))
        g.trips(cuts,tags)
        vv,k=g.sep(Z)
        print('max trip',worst,len(cuts),'pairs',vv,k,flush=True)
        if not cuts and not k:break
    if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:]))
