"""Numerical second moments of the trace scales on each triple."""
from master import *
import clarabel as cl
import master
from cone import psd,H,sigma,adj
from gate import I
import itertools
def losing(r,alpha=1/12):
    v=np.linalg.svd(r[:,None,:].conj(),full_matrices=True)[2]
    V=adj(v)[:,:,1:]
    basis=V[:,None]@sigma@adj(V)[:,None]/2
    Y=np.zeros((3,22,3,3),complex)
    T=np.eye(22)[:12:4]
    for i in range(3):Y[i,i*4:i*4+4]=basis[i]
    E=Y-alpha*T[:,:,None,None]*I
    E[:,12:20]+=H
    E[0,20]=E[1,21]=I
    E[2,20:]=-I
    mats=[psd(e) for e in E]
    for i,j in itertools.permutations(range(3),2):
        mats.append(psd(Y[j]-Y[i]+((1-2*alpha)*T[i]-alpha*T[j])[:,None,None]*I))
    return np.vstack([np.eye(22)[:12],*mats]),basis
def tri4(m):
    a,b=np.tril_indices(4)
    return (m[:,:, :][:,a,b]*np.where(a==b,1,np.sqrt(2))).T
def build(r,m,alpha=1/12,style='full'):
    M,B=losing(r,alpha)
    h=m*(1/alpha-2)
    s=cv=np.eye(4)
    # variables 0..47 for A_i, s_j A_i; 48 = scalar moment, rest witness coordinates
    ls=[s[0]] if style=='lite' else []
    ls.extend([v-m*s[0] for v in s[1:]])
    if style=='full':ls.extend([h*s[0]-v for v in s[1:]])
    n=49+10*len(ls)
    T=np.eye(n)
    H=np.zeros((n,4,4))
    H[:,0,0]=T[48]
    for i in range(3):
        H[:,0,i+1]=H[:,i+1,0]=T[i*4]
        for j in range(3):H[:,j+1,i+1]=T[12+12*j+4*i]
    eq=[H[:,0,1:].sum(1)]
    for i,j in itertools.combinations(range(1,4),2):
        eq.append(H[:,i,j]-H[:,j,i])
    bound=[v-m*s[0] for v in s[1:]]+[h*s[0]-v for v in s[1:]]
    lin=[a@H@b for a,b in itertools.combinations_with_replacement(bound,2)]
    rows=[np.stack(eq),np.stack(lin),tri4(H)]
    cones=[cl.ZeroConeT(len(eq)),cl.NonnegativeConeT(len(lin)),cl.PSDTriangleConeT(4)]
    for l,a in enumerate(ls):
        F=np.zeros((22,n))
        F[:12,:48]=np.kron(a,np.eye(12))
        F[12:,49+10*l:49+10*(l+1)]=np.eye(10)
        rows.append(M@F)
        cones.extend([cl.SecondOrderConeT(4)]*3+[cl.PSDTriangleConeT(6)]*9)
    if style=='lite':
        for i in range(1,4):
            rows.append(np.column_stack([np.kron(h*s[0]-s[i],np.eye(12)),np.zeros((12,n-48))]))
            cones.extend([cl.SecondOrderConeT(4)]*3)
    rows=np.vstack(rows)
    b=np.zeros(len(rows));b[0]=-1
    opt=cl.DefaultSettings();opt.verbose=False;opt.max_threads=1
    opt.tol_feas=2e-8;opt.tol_gap_abs=1e-8;opt.tol_gap_rel=1e-8
    opt.chordal_decomposition_enable=False
    sol=cl.DefaultSolver(sparse.csc_matrix((n,n)),np.zeros(n),-sparse.csc_matrix(rows),b,cones,opt)
    return sol,B,n
def form(r,B,D=2,extra=2):
    # Separate terms with no third projector multiplying the third trace.
    base=features(r,B,D,extra)
    P=r[:,:,None]*r[:,None,:].conj()
    d=base.shape[1];b=d-extra;k=2*(D+2)
    size=3*b+extra+k+(D+1)*2+D+2
    F=np.zeros((size,49))
    for i in range(3):
        for j in [(i+1)%3,(i+2)%3]:
            h=3-i-j
            A=base[2*i+(j-i-1)%3]
            F[:d,:12]+=A
            for z,c in enumerate((i,j)):
                F[d+b*z:d+(z+1)*b,12+12*c:24+12*c]+=A[:b]
            F[d+2*b:d+2*b+k,12+12*h:24+12*h]+=A[b-k:b]
            X,Y,Z=P[i],P[j],P[h];L=Z-I/3
            x=np.trace(X@Y).real;u=2*x-1;v=np.trace(X@L).real;w=np.trace(X@Y@L).real
            F[d+2*b+k:,48]+=np.r_[[val*u**l for l in range(D+1) for val in (v,w)],u**np.arange(D+2)]
    return F
def amend(p,q,s,t,x,y,D,_):
    extra=2
    base=charge(p,q,s,t,x,y,D,extra)
    u=2*x-1;m=(p+q)/3
    T=np.stack([s*(1-p*s-q*t)*v*u**j for j in range(D+2) for v in (1,y)],axis=-1)
    f=np.stack([e*u**j for j in range(D+1) for e in (m-p-q*x,-2*m*x)]+[(1-p-q)*u**j for j in range(D+2)],axis=-1)
    return np.concatenate([base,s[...,None]*base[...,:-extra],t[...,None]*base[...,:-extra],T,f],axis=-1)
def run(m,N,GG,loops,D=2,extra=2):
    t0=clock()
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[m*np.geomspace(1,10,N+1),1]),lo=m)
    master.charge=amend
    pool=[];cuts=[]
    initial=collect(0,g.al,D,extra,42)
    sel=np.sort(np.random.default_rng(42).choice(len(initial),GG,replace=False))
    for i in sel:
        r=initial[i][0]
        so,B,n=build(r,m,g.al,os.getenv('STYLE','full'))
        u=so.solve()
        if 'Solved' not in str(u.status):continue
        F=form(r,B,D,extra)
        pool.append((so,F,n))
        cuts.append(F@u.x[:49])
    a=Program(g,1,D,len(F)-9*(D+1)-2*(D+2),count='NO' not in os.environ)
    a.addtrips(cuts,[('init',i) for i in range(len(pool))])
    print('lift',m,N,len(pool),g.n,g.w,a.d,clock()-t0,flush=True)
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,n) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(n-49)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-6:
                cuts.append(F@r.x[:49]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
    if os.getenv('SAVE'):
        np.savez(os.getenv('SAVE'),Z=Z)
        for tag,w in a.support()[:12]:
            if tag[0]=='pair':
                _,h,b,k=tag;i,j=g.i[b],g.j[b]
                print('e',round(float(w),6), np.round([g.p[i],g.p[j],g.s[i],g.s[j],g.x[b,k],g.y[h,b,k],g.z[h,b,k]],5))
            elif tag[0]=='node':
                i=tag[1];print('node',round(float(w),6),g.p[i],g.s[i])
            else:print(tag,round(float(w),6))
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:]))
