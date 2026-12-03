"""Numerical contact diagnostic. SDP values here are proposals."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
import itertools,json,sys
from pathlib import Path
import numpy as np
import cvxpy as cp

out=Path(__file__).resolve().parent
def outer(x):return x[..., :, None]*x[...,None,:].conj()
def traces(x):return np.trace(x,axis1=-2,axis2=-1).real
def whiten(M):
    t,U=np.linalg.eigh(sum(M)); live=t>1e-10
    F=(U[:,live]/np.sqrt(t[live]))@U[:,live].conj().T
    X=F@M@F
    # Symmetric completion of the common kernel.
    X+=np.eye(len(t))[None]*0+(U[:,~live]@U[:,~live].conj().T)[None]/len(M)
    return X
def tetra():
    n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    return np.array([[np.sqrt((1+z)/2),(x+1j*y)/np.sqrt(2*(1+z))] for x,y,z in n])
def fixture(d,name,par):
    if name=='double':
        f=np.zeros((8,4),complex);f[:4,:2]=tetra();f[4:,2:]=tetra()
        a=par;b=(1-a)/2
        plane=np.diag([1.,1.,0.,0.]);D=np.array([plane]*4+[np.eye(4)-plane]*4)
        A=a*(D-outer(f))+b*(np.eye(4)-D)
        return f/np.sqrt(2),A
    if name=='flag':
        f=np.zeros((5,3),complex);f[:4,:2]=tetra();f[4,2]=1
        Q=np.diag([1,1,0]);F=np.eye(3)-Q
        w=np.sqrt(2/3);v=(1+w)/(4-2*w);t=(1-v)/3
        a=v;b=t*(2*w-1);z=v*(1-w)+t*(1-2*w)
        A=np.array([a*(Q-P)+b*F for P in outer(f[:4])]+[z*Q])
        f[:4]/=np.sqrt(2)
        return f,A
def sample(d,n,seed,real):
    rng=np.random.default_rng(seed)
    def rand(shape):return rng.normal(size=shape)+(0 if real else 1j*rng.normal(size=shape))
    f=np.linalg.qr(rand((n,d)))[0]
    c=np.sum(abs(f)**2,axis=1);P=outer(f)/c[:,None,None];Q=np.eye(d)-P
    y=np.einsum('nij,nj->ni',Q,rand((n,d)));R=outer(y)/np.sum(abs(y)**2,axis=1)[:,None,None]
    a=rng.uniform(.4,.85,n)
    A=(1-a[:,None,None])*Q/(d-1)+a[:,None,None]*R
    A*=np.exp(rng.uniform(-.32,.32,n))[:,None,None]
    return f,A
def evaluate(f,A,w,dominant=None):
    n,d=f.shape;c=np.sum(abs(f)**2,axis=1);r=f/np.sqrt(c[:,None]);P=outer(r);Q=np.eye(d)-P
    s=traces(A);R=outer(np.linalg.eigh(A)[1][:,:,-1]) if dominant is None else dominant;delta=np.linalg.norm(sum(c[:,None,None]*R)-np.eye(d),2)
    h=w/(d-2);l=(1-w)/(d-1);k=h+l
    Xs=[whiten(c[:,None,None]*A),whiten(c[:,None,None]*R),c[:,None,None]*P]
    B=-10;std=-10
    t=cp.Variable();cons=[]
    for i in range(n):
        U=np.linalg.eigh(Q[i])[1][:,1:]; Bc=U.conj().T@A@U
        b=traces(Bc);I=np.eye(d-1)
        Z=cp.Variable((d-1,d-1),hermitian=True)
        cons+=[cp.real(cp.trace(Z))+t*s[i]<=0]
        cons +=[Z-(t*s[j]-k*b[j])*I-h*Bc[j]>>0 for j in range(n)]
        for X in Xs:
            V=U.conj().T@X@U;m=traces(V);D=s[i]+s@m
            cost=k*(m@b)-h*np.einsum('nij,nji',Bc,V).real
            B=max(B,1-d*cost/D)
        V=U.conj().T@Xs[-1]@U;m=traces(V)
        std=max(std,1-d*(w*np.einsum('nij,nji',Bc,V).real+l*(b@m))/(s[i]+s@m))
    opt=cp.Problem(cp.Maximize(t),cons)
    opt.solve(solver='CLARABEL',max_threads=1)
    anti=1-d*t.value
    pairs=np.array(list(itertools.combinations(range(n),2)));i,j=pairs.T
    pol=[]
    for subset in itertools.combinations(range(n),d):
        ix=list(subset)
        for weight in [np.ones(d),np.sqrt(c[ix]),np.sqrt(s[ix])]:
            U,sv,V=np.linalg.svd(r[ix].T*weight)
            if min(sv)>1e-8:pol.append((U@V).T)
    pol=outer(np.array(pol))
    cost=np.einsum('mdkl,nlk->mdn',pol,A).real
    def passes(v):
        X=(1-v)/d*s[:,None,None]*np.eye(d)-A
        b=traces(X[j])+np.linalg.eigvalsh(X[i]-X[j]).clip(0).sum(axis=1)
        return max(b.max(),((1-v)/d*s-cost).max(axis=2).sum(axis=1).max())>=0
    lo,hi=0.,1.
    for _ in range(42):
        mid=(lo+hi)/2
        if passes(mid):lo=mid
        else:hi=mid
    return dict(A=float(anti),B=float(B),C_lower=float(max(anti,lo,std)),standard=float(std),delta=float(delta),status=opt.status)
def main(d):
    rows=[]
    def add(name,f,A):
        w=np.sqrt(2/3) if d==3 else .67058554076
        row=evaluate(f,A,w);row['name']=name
        rows.append(row)
        (out/f'search{d}.json').write_text(json.dumps(rows,indent=2))
        print(name,row['A'],row['B'],row['C_lower'],flush=True)
    if d==3:add('flag',*fixture(d,'flag',0))
    else:
        for a in [.5,1/(3-4*np.sqrt(2/3)+2*np.sqrt(8/9)),.75]:
            add('double-'+str(a),*fixture(d,'double',a))
    for n in range(d+1,d*d+1):
        for seed in range(2):
            add(f'frame-{n}-{seed}',*sample(d,n,1783+132*n+seed,seed==0))
if __name__=='__main__':main(int(sys.argv[1]))
