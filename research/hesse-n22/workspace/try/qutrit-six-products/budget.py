import spin
from family import *
from points import group,testset
from scipy.linalg import null_space
import cvxpy as cp
import sys,time

def tangent(deg,level,n):
    rng=np.random.default_rng(9987)
    def rand():return rng.standard_normal((3,3))+1j*rng.standard_normal((3,3))
    h=1e-5;P=[]
    # perturb in fixed, generic coordinates
    R=np.linalg.qr(rand())[0]
    for v in anchor:
        V=v@R
        for j in range(10):
            d=rand()
            for sign in [1,-1]:P.append(task(V+sign*h*d)[0])
    B,_=compute(P,deg,level,n)
    g=(B[::2]-B[1::2])/(2*h)
    rows=[g[10:].reshape(120,-1)]
    val=[np.zeros(120)]
    V,U=task(hesse@R)
    a,s,b=np.linalg.svd(V.T);e=(a@b).T;Q=projector(e)
    t0=vec((1-th)/3*np.eye(2)-compress(U,Q)).ravel()
    rot=[vec(compress(U,1j*(K@Q-Q@K))).ravel() for K in basis(3)]
    H=null_space(np.array([t0]+rot),rcond=1e-8).T
    for j in range(10):
        def pick(p):return vec((1-th)/3*np.eye(2)-compress(task(p)[1],Q)).ravel()
        rows.append(H@g[j]);val.append(H@(pick(P[2*j])-pick(P[2*j+1]))/(2*h))
    B,_=compute(anchor,deg,level,n)
    rows.append(B.reshape(24,-1));val.append(np.r_[target(),np.zeros(12)])
    A=np.vstack(rows);b=np.hstack(val)
    u,s,v=np.linalg.svd(A,full_matrices=False)
    m=np.sum(s>5.e-6);y=u[:,:m].T@b/s[:m]
    print('tangency',m,s[m-1:m+1],np.linalg.norm(A@v[:m].T@y-b),flush=True)
    return v[:m],y

def fit(deg,level,n,num=50,iters=50,sharp=True):
    start=time.monotonic()
    assert not sharp
    P=testset(num) if os.getenv("EDGE") else group(num)
    B,l=compute(P,deg,level,n,sharp)
    print("tensor",B.shape,len(l),flush=True)
    C=[];v=[];pen=[]
    for key,k in l:
        if key is None:
            e=cp.Variable(k);v.append(e);pen.append(cp.norm1(e))
        else:
            G=cp.Variable((k,k),symmetric=True);C.append(G>>0)
            a,b=np.tril_indices(k)
            v.append(cp.multiply(G[a,b],np.where(a==b,1,np.sqrt(2))))
            pen.append(cp.trace(G))
    u=cp.hstack(v)
    if sharp:
        A,b=tangent(deg,level,n)
        C+=[cp.abs(A@u-b)<=1.e-6]
    else:
        C+=[cp.abs(u)<=float(os.getenv('CAP',1.e4))]
    ref=0 if sharp else np.tile(vec(np.eye(2)),3)
    rho=cp.Variable()
    C.append(sum(pen)<=float(os.getenv("BUDGET",10.)))
    prob=cp.Problem(cp.Minimize(sum(pen)),C)
    opts=dict(verbose=False,tol_gap_abs=1e-8,tol_gap_rel=1.e-8,tol_feas=1.e-8,max_iter=150,max_threads=1)
    prob.solve(solver='CLARABEL',**opts)
    print('starting',prob.status,prob.value,time.monotonic()-start,flush=True)
    if u.value is None:return
    q=[Oracle(V,float(os.getenv("VS",th))) for V in P]
    ref=0.
    cuts=[];past=[];old=-1
    for j in range(iters):
        Z=B@u.value+ref
        stats=[]
        for i,H in enumerate(q):
            r=H.value(50*Z[i])
            if r is not None:
                obj,x=r;obj/=50
                stats.append((obj,i,H.residual(x)))
                if H.residual(x)<1.e-6 and (j==0 or obj>rho.value+float(os.getenv('TOL',2.e-6))):cuts.append(x[:12]@B[i]);past.append((i,x[:12]))
        print(j,len(cuts),prob.value,len(stats),max(stats),round(time.monotonic()-start,2),flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),c=u.value)
        if len(cuts)==old:break
        old=len(cuts)
        if not cuts:break
        prob=cp.Problem(cp.Minimize(100*rho),C+[np.stack(cuts)@u<=rho])
        prob.solve(solver='CLARABEL',**opts)
        if len(cuts)>800:
            dual=np.array(prob.constraints[-1].dual_value)
            a=len(cuts)
            keep=[i for i in range(a) if dual[i]>1.e-8 or i>=a-240]
            cuts=[cuts[i] for i in keep];past=[past[i] for i in keep];old=len(cuts)
        if u.value is None:
            print('end',prob.status,flush=True)
            break
    if False:
        weights=np.array(prob.constraints[-1].dual_value)
        keep=np.where(weights>1.e-5)[0]
        for i in sorted(set(past[j][0] for j in keep)):
            A=sum(weights[j]*past[j][1].reshape(3,4) for j in keep if past[j][0]==i)
            G=P[i]@P[i].conj().T
            print(i, "shape",np.round([*abs(G[[1,2,0],[2,0,1]])**2,np.linalg.det(G).real],5),"trace",np.round(np.sqrt(2)*A[:,0],6),flush=True)
if __name__=='__main__':fit(*map(int,sys.argv[1:]))
