"""Conditional test, all numerical. Plane projections and coherent tilt."""
from library import *
from types import SimpleNamespace
import gzip,json,time,os
from pathlib import Path
with gzip.open(Path(__file__).with_name('six.json.gz'),'rt') as infile:
    records=json.load(infile)
def weighted_six():
    for name,x,y,w in records:
        r=np.array(x)+1j*np.array(y)
        a=np.array(w)
        assert np.linalg.norm(np.einsum("i,ijk->jk",a,P(r))-I)<2e-6
        yield name,r,a
n=SimpleNamespace(F=list(weighted_six())[2][1][:5].T)
def hesse():
    xi=np.exp(2j*np.pi/3)
    r=np.array([np.roll(np.array([0,1,-xi**i])/np.sqrt(2),k) for k in range(3) for i in range(3)])
    return r,np.full(9,1/3)
def law():
    # instantiate one Hesse independent triple and read off c by projection
    r,a=hesse()
    i,j,k=0,1,3
    x=r[[i,j,k]].T
    u,s,w=np.linalg.svd(x)
    y=(u@w)[:,0]
    t=normalize(np.cross(r[i],r[k]).conj())
    return abs(np.vdot(t,y))**2-alpha
D=law()
def tiltcoef(r,a,k):
    x=abs(r@r[k].conj())**2
    t=np.einsum('ndij,ji->nd',pieces(r),P(r[k])).real
    s=np.zeros_like(t);s[:,0]=1
    return (D*a[:,None]*((1-x)[:,None]*s-2*t)).reshape(-1)
def dual(r,A):
    return np.einsum('ndij,nd->nij',pieces(r),A.reshape((-1,4)))
def shift(prob,B):
    for mat in prob.rows:mat-=B
    for mat in prob.socs:mat[:,0]-=B
def fix(prob,ids,U,B):
    prob.add(ids,projectors(U))
    prob.rows[-1]-=B
def jacobi(C,t,U,steps=9):
    for _ in range(steps):
        for i,j in [(0,1),(1,2),(0,2)]:
            W=U[:,:,[i,j]]
            M=C[t[:,i]]-C[t[:,j]]
            A=star(W)@M@W
            V=np.linalg.eigh(A)[1]
            U[:,:,[i,j]]=W@V
    cost=np.einsum('mkij,mik,mjk->m',C[t],U.conj(),U,optimize=True).real
    return U,cost
def chase(r,a,k,all_labels=False,sweeps=20,tol=1.e-6,quiet=True,tracebox=None,penalty=None):
    n=len(r)
    allowed=triples(n)
    if not all_labels:allowed=allowed[np.any(allowed==k,axis=1)]
    prob=Problem(r)
    t=pairs(n)
    if not all_labels:t=t[np.any(t==k,axis=1)]
    prob.complete(r[t[:,2]],t[:,[2,0,1]])
    edge=r[t]
    ok=abs(np.sum(edge[:,0].conj()*edge[:,1],axis=1))<1-1.e-10
    axes=pairsplit(edge[ok])
    prob.phase(t[ok],*tilted(axes,flag))
    x=r[allowed].transpose((0,2,1))
    u,s,w=np.linalg.svd(x)
    U=u@w
    prob.add(allowed,projectors(U))
    b=np.array([(i,j) for i in range(n) for j in range(n) if i!=j and (all_labels or k==i or k==j)],int)
    H=P(r[b[:,0]])
    prob.add(b,np.stack([H,I-H],axis=1))
    B=tiltcoef(r,a,k) if penalty is None else penalty
    shift(prob,B)
    old=1.e10
    least=0
    Y=U.copy()
    for it in range(sweeps):
        sol=prob.solve(tol=tol/100)
        C=np.einsum('ndij,nd->nij',prob.C,sol[:-1].reshape(n,4))
        bb=sol[:-1]@B
        if not quiet:print('step',it,sol[-1],bb,least,flush=True)
        if sol[-1]<-tol:break
        i,j=b.T
        W=C[i]-C[j];val,V=np.linalg.eigh(W)
        loss=val[:,0]+np.trace(C[j],axis1=1,axis2=2).real-bb
        ok=loss<sol[-1]-tol
        if np.any(ok):
            R=P(V[ok,:,0])
            prob.add(b[ok],np.stack([R,I-R],axis=1))
            prob.rows[-1]-=B
        t=np.tile(allowed,(2,1))
        Y2,ff=jacobi(C,t,np.vstack([U,Y]).copy())
        Y=Y2[len(U):]
        tt=ff-bb
        least=min(tt.min(),loss.min())
        if least>=sol[-1]-tol:break
        ok2=tt<sol[-1]-tol
        if ok2.any():fix(prob,t[ok2],Y2[ok2],B)
    return sol,C,least,bb,it
if __name__=='__main__':
    print("D",D)
    for name,r,a in weighted_six():
        Z=[]
        for i in range(len(r)):
            s,C,least,bb,it=chase(r,a,i)
            Z.append((s[-1],i,least,bb,it))
        print(name,max(Z),flush=True)
