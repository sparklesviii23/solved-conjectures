from spin import *
import learn
from scipy.linalg import null_space
import cvxpy as cp
import sys,time

def contract(F):
    # equal-trace costs only see the mean scalar component
    G=F.copy()
    G[:,::4]=F[:,::4].mean(axis=1,keepdims=True)
    return G
def measurement(points,deg,level,n):
    B,l=compute(points,deg,level,n,True)
    P=[]
    for V in points:
        G=V.conj()@V.T;x,y,z=abs(G[[1,2,0],[2,0,1]])**2;D=np.linalg.det(G).real
        P.append([x,y,z,D,0])
    P=np.array(P);x=P[:,:3]
    Q=np.array([np.mean(x*x,axis=1)-1/6,2*((P[:,-2]+x.sum(axis=1)-1)/2)**2-x.prod(axis=1)-1/36,
                x.prod(axis=1)-1/24]).T
    Q[:,1]-=Q[:,0]/3;Q[:,2]-=Q[:,0]/6
    M=np.zeros((len(B),12,3));M[:,::4,:]=Q[:,None,:]
    return np.concatenate([contract(B),M],axis=-1),l+[('extra',-3)]
def tang(deg,level,n):
    rng=np.random.default_rng(9987)
    def rand():return rng.standard_normal((3,3))+1j*rng.standard_normal((3,3))
    h=1e-5;P=[];R=np.linalg.qr(rand())[0]
    for v in anchor:
        V=v@R
        for j in range(10):
            d=rand()
            for sign in [1,-1]:P.append(task(V+sign*h*d)[0])
    B,_=measurement(P,deg,level,n)
    g=(B[::2]-B[1::2])/(2*h)
    rows=[g[10:].reshape(360,-1)]
    val=[np.zeros(360)]
    V,U=task(hesse@R)
    a,s,b=np.linalg.svd(V.T);e=(a@b).T;Q=projector(e)
    t0=vec((1-th)/3*np.eye(2)-compress(U,Q)).ravel()
    rot=[vec(compress(U,1j*(K@Q-Q@K))).ravel() for K in basis(3)]
    H=null_space(contract(np.array([t0]+rot)),rcond=1e-8).T
    for j in range(10):
        def pick(p):return contract(vec((1-th)/3*np.eye(2)-compress(task(p)[1],Q)).reshape(1,-1))[0]
        rows.append(H@g[j]);val.append(H@(pick(P[2*j])-pick(P[2*j+1]))/(2*h))
    B,_=measurement(anchor,deg,level,n)
    rows.append(B.reshape(48,-1));val.append(np.r_[target(),np.zeros(36)])
    A=np.vstack(rows);b=np.hstack(val)
    u,s,v=np.linalg.svd(A,full_matrices=False)
    m=np.sum(s>5.e-6);y=u[:,:m].T@b/s[:m]
    print('tangency',m,s[m-1:m+1],np.linalg.norm(A@v[:m].T@y-b),flush=True)
    return v[:m],y
def fit(deg,level,n,num=50,iters=50,sharp=True):
    start=time.monotonic()
    P=equal(9)+geom(num)
    B,l=measurement(P,deg,level,n)
    print("tensor",B.shape,len(l),flush=True)
    C=[];v=[];pen=[]
    for key,k in l:
        if k==-3:
            e=cp.Variable(3,nonneg=True);v.append(e);pen.append(cp.sum(e))
        elif key is None:
            e=cp.Variable(k);v.append(e);pen.append(cp.norm1(e))
        else:
            G=cp.Variable((k,k),symmetric=True);C.append(G>>0)
            a,b=np.tril_indices(k)
            v.append(cp.multiply(G[a,b],np.where(a==b,1,np.sqrt(2))))
            pen.append(cp.trace(G))
    u=cp.hstack(v)
    if sharp:
        A,b=tang(deg,level,n)
        C+=[cp.abs(A@u-b)<=1.e-6]
    else:
        C+=[cp.abs(u)<=float(os.getenv('CAP',1.e4))]
    ref=0 if sharp else np.tile(vec(np.eye(2)),3)
    rho=cp.Variable(nonneg=True)
    prob=cp.Problem(cp.Minimize(sum(pen)),C)
    opts=dict(verbose=False,tol_gap_abs=1e-8,tol_gap_rel=1.e-8,tol_feas=1.e-8,max_iter=150,max_threads=1)
    prob.solve(solver='CLARABEL',**opts)
    print('starting',prob.status,prob.value,time.monotonic()-start,flush=True)
    if u.value is None:return
    q=[Oracle(V,float(os.getenv("VS",th)),equaltrace=True) for V in P]
    cuts=[];past=[];old=-1
    for j in range(iters):
        Z=B@u.value+ref
        stats=[]
        for i,H in enumerate(q):
            r=H.value(Z[i])
            if r is not None:
                obj,x=r
                stats.append((obj,i,H.residual(x)))
                if H.residual(x)<1.e-6 and obj>(rho.value or 0.)+float(os.getenv('TOL',2.e-6)):cuts.append(x[:12]@B[i]);past.append((i,x[:12]))
        print(j,len(cuts),prob.value,len(stats),max(stats),round(time.monotonic()-start,2),flush=True)
        if len(cuts)==old:break
        old=len(cuts)
        if not cuts:break
        prob=cp.Problem(cp.Minimize(rho+float(os.getenv("PEN",2.e-8))*sum(pen)),C+[np.stack(cuts)@u+(0 if sharp else 1)<=rho])
        prob.solve(solver='CLARABEL',**opts)
        if u.value is None:
            print('end',prob.status,flush=True)
            break
    if prob.value and prob.value>.9 and not sharp:
        weights=np.array(prob.constraints[-1].dual_value)
        keep=np.where(weights>1.e-5)[0]
        for i in sorted(set(past[j][0] for j in keep)):
            A=sum(weights[j]*past[j][1].reshape(3,4) for j in keep if past[j][0]==i)
            G=P[i]@P[i].conj().T
            print(i, "shape",np.round([*abs(G[[1,2,0],[2,0,1]])**2,np.linalg.det(G).real],5),"trace",np.round(np.sqrt(2)*A[:,0],6),flush=True)
if __name__=='__main__':fit(*map(int,sys.argv[1:]))
