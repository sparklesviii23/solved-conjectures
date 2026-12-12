from colors import *
import cvxpy as cp
def tangent(deg,level,n):
    rng=np.random.default_rng(9987)
    def rand():return rng.standard_normal((3,3))+1j*rng.standard_normal((3,3))
    h=1e-5;P=[]
    R=np.linalg.qr(rand())[0]
    for v in family.anchor:
        V=v@R
        for j in range(5):
            d=rand()
            for sign in [1,-1]:P.append(task(V+sign*h*d)[0])
    B,_=compute(P,deg,level,n)
    g=(B[::2]-B[1::2])/(2*h)
    rows=[flat(np.outer(x0,x0))@g]
    q=[]
    for p in P[:10]:
        u,H=task(p)
        a,s,b=np.linalg.svd(u.T)
        e=(a@b).T
        q.append(x0@vec((1-th)/3*np.eye(2)-compress(H,projector(e))).ravel()/3)
    val=[np.r_[(np.array(q[::2])-np.array(q[1::2]))/(2*h),np.zeros(5)]]
    B,_=compute(family.anchor,deg,level,n)
    grad=2*(tables@x0).T@B
    rows.append(grad.reshape(24,-1));val.append(np.r_[family.target()/3,np.zeros(12)])
    A=np.vstack(rows);b=np.hstack(val)
    u,s,v=np.linalg.svd(A,full_matrices=False)
    m=sum(s>1.e-6);y=(u[:,:m].T@b)/s[:m]
    print('tangency',m,s[m-1:m+1],np.linalg.norm(A@v[:m].T@y-b),flush=True)
    return v[:m],y
def fit(deg,level,n,num=50,iters=24,sharp=True):
    start=time.monotonic()
    assert not sharp
    from points import testset
    P=testset(num) if os.getenv("EDGE") else family.equal(9)+family.geom(num)
    P=[p for p in P if np.linalg.eigvalsh(p@p.conj().T)[-1]<=2.000000001]
    B,l=compute(P,deg,level,n,sharp)
    print("tensor",B.shape,len(l),flush=True)
    C=[];v=[];pen=[]
    for key,k in l:
        if key is None:
            v0=cp.Variable(k);v.append(v0);pen.append(cp.norm1(v0))
        else:
            G=cp.Variable((k,k),symmetric=True);C.append(G>>0)
            a,b=np.tril_indices(k)
            v.append(cp.multiply(G[a,b],np.where(a==b,1,np.sqrt(2))))
            pen.append(cp.trace(G))
    u=cp.hstack(v)
    if sharp:
        A,b=tangent(deg,level,n)
        C+=[cp.abs(A@u-b)<=1.e-7]
    else:C+=[cp.abs(u)<=float(os.getenv('CAP',1.e4))]
    ref=0 if sharp else normeq
    rho=cp.Variable(nonneg=True)
    prob=cp.Problem(cp.Minimize(sum(pen)),C)
    opts=dict(verbose=False,tol_gap_abs=1e-8,tol_gap_rel=1.e-8,tol_feas=1.e-8,max_iter=150,max_threads=1)
    prob.solve(solver='CLARABEL',**opts)
    print('starting',prob.status,prob.value,time.monotonic()-start,flush=True)
    if u.value is None:return
    q=[Quad(V,float(os.getenv("VS",th)),int(os.getenv("ST",0))) for V in P]
    cuts=[];past=[];old=-1
    for j in range(iters):
        Z=B@u.value+ref
        stats=[]
        for i,H in enumerate(q):
            R=H.value(Z[i])
            if R is None:continue
            obj,x=R
            err=H.residual(x)
            if err>1.e-6:continue
            stats.append((obj,i,err))
            if obj>(rho.value or 0.)+float(os.getenv('TOL',2.e-6)):
                cuts.append(x[:D]@B[i]);past.append((i,x[:D]))
        print(j,len(cuts),prob.value,len(stats),max(stats),round(time.monotonic()-start,2),flush=True)
        if os.getenv("SAVE"):np.savez(os.getenv("SAVE"),X=u.value,B=np.stack(cuts) if cuts else [],I=[i for i,x in past],Y=[x for i,x in past])
        if len(cuts)==old:break
        old=len(cuts)
        if not cuts:break
        prob=cp.Problem(cp.Minimize(rho+float(os.getenv("PEN",1.e-8))*sum(pen)),C+[np.stack(cuts)@u+(0 if sharp else 1)<=rho])
        prob.solve(solver='CLARABEL',**opts)
        if u.value is None:
            print('end',prob.status,flush=True)
            break
        if len(cuts)>600 and os.getenv('PRUNE','1')=='1':
            dual=np.array(prob.constraints[-1].dual_value)
            a=len(cuts)
            keep=[i for i in range(a) if dual[i]>1.e-8 or i>=a-240]
            cuts=[cuts[i] for i in keep];past=[past[i] for i in keep];old=len(cuts)
if __name__=="__main__":fit(*map(int,sys.argv[1:]))
