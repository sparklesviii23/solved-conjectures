"""Numerical pilot. Joint LP with triple variables depending on the types at a pair."""
import numpy as np
from gate import I, make, adj
from grid import grid
from itertools import permutations
import os,sys,time
def features(R,basis,D=2,extra=2):
    # F per orientation in pairs. Ordered i,j; index e=2*i+(j-i-1)%3.
    P=R[:,:,None]*R[:,None,:].conj()
    out=[]
    for i in range(3):
        for j,k in [((i+1)%3,(i+2)%3),((i+2)%3,(i+1)%3)]:
            X,Y,Z=P[i],P[j],P[k];L=Z-I/3
            x=np.trace(X@Y).real;r=2*x-1
            h=np.array([np.trace(W@L).real for W in (X,Y,X@Y)])
            M=[O*f for O in (I,Y) for f in h]+[L,Y@L,Y@X@L]
            def coord(m):return np.einsum('dab,fba->fd',basis[i],m).real
            f=coord(M);g=coord([I,Y]);m=9*(D+1)+2*(D+2)
            v=np.zeros((m+extra,3,4))
            v[:m,i]=np.vstack([f*r**l for l in range(D+1)]+[g*r**l for l in range(D+2)])
            v[m:,k,0]=r**np.arange(2,2+extra)
            out.append(v.reshape(m+extra,12))
    return np.stack(out)
def charge(p,q,s,t,x,y,D=2,extra=2):
    # broadcast, each oriented edge gets 1 half of the margin.
    m=(p+q)/3;r=2*x-1;w=1-p-q
    h=[m-p-q*x,m-p*x-q,-2*m*x]
    a=h+[y*f for f in h]+[m-q*y,(m-q)*y,-q*x*y]
    return np.stack([s*b*r**l for l in range(D+1) for b in a]+[s*w*b*r**l for l in range(D+2) for b in (1,y)]+[(1-p*s-q*t)*r**l for l in range(2,2+extra)],axis=-1)
class Grid:
    def __init__(self,nx,pp,ss,lo=0.4,hi=None,v=.75,tag=None):
        self.v=v;self.al=al=(1-v)/3
        if hi is None:hi=lo
        self.lo=lo;self.hi=hi
        self.P=np.array(pp);self.S=np.array(ss)
        p,s=np.meshgrid(pp,ss,indexing='ij')
        keep=(s<=(1+2*v)/(1-v+3*v*p)+1e-10)&(s*(v*(2-3*p))>=1-v-1e-10)&(s<=hi*(1/al-2)+1e-10)&(p*(s-lo)<=1-lo+1e-10)
        self.p=p=p[keep];self.s=s=s[keep];self.n=len(p)
        self.colors=np.zeros(self.n,int) if tag is None else tag(p,s)
        i,j=np.triu_indices(len(p))
        ok=(p[i]*(s[i]-lo)+p[j]*(s[j]-lo)<=1-lo+1e-10)&(np.maximum(s[i],s[j])<=np.minimum(s[i],s[j])*(1/al-2)+1e-10)
        self.i=i=i[ok];self.j=j=j[ok];p,q,s,t=p[i],p[j],s[i],s[j]
        self.w=len(i)
        xmax=np.minimum(1,np.maximum(0,(1-3*p)*(1-3*q))/(9*p*q))
        x=np.linspace(0,1,nx)[None,:]*xmax[:,None]
        self.x=x
        p,q,s,t=[r[:,None] for r in (p,q,s,t)]
        K=(1-2*al)*s-al*t;J=(1-2*al)*t-al*s
        # exact plane eigenvalue conditions via 2 by 2 secular inequalities.
        u=1-x
        ya=np.minimum(u,(u*(K-J)+np.sqrt(u*u*(K-J)**2+4*u*K*J))/(2*s))
        za=np.minimum(u,(u*(J-K)+np.sqrt(u*u*(K-J)**2+4*u*K*J))/(2*t))
        # linear outer vertices for directed costs, and optimal plane Q
        y=np.stack([x*0,ya,x*0,ya,np.minimum(ya,((s+t)*v*np.sqrt(u)-za*t)/s)])
        z=np.stack([x*0,x*0,za,np.minimum(za,((s+t)*v*np.sqrt(u)-ya*s)/t),za])
        # Include the normal-direction constraints: s y - t z in ((s-t-K)u,(s-t+J)u).
        low=u*(s-t-K);high=u*(s-t+J);tot=(s+t)*v*np.sqrt(u)
        ya0=np.minimum(ya,high/s);za0=np.minimum(za,-low/t)
        Y=np.stack([x*0,ya0,x*0,ya,ya, (za*t+high)/s, (za*t+low)/s,(tot+high)/(2*s),(tot+low)/(2*s),ya,(tot-za*t)/s])
        Z=np.stack([x*0,x*0,za0,(ya*s-high)/t,(ya*s-low)/t,za,za,(tot-high)/(2*t),(tot-low)/(2*t),(tot-ya*s)/t,za])
        valid=(Y>=-1e-9)&(Z>=-1e-9)&(Y<=ya+1e-9)&(Z<=za+1e-9)&(Y*s+Z*t<=tot+1e-9)&(Y*s-Z*t>=low-1e-9)&(Y*s-Z*t<=high+1e-9)
        self.y=Y=np.where(valid,Y,0);self.z=Z=np.where(valid,Z,0)
        # use symmetric polar plane and accurate easy affine tilt
        k=(s-t)/(s+t);d=1-np.sqrt(1-k*k)
        self.Q=(1-np.sqrt(u))*.5*(s*Y+t*Z)-x*.5*(k*(s*Y-t*Z)-d*np.sqrt(u)*(s*Y+t*Z))
def collect(nr,alpha,D,extra,seed):
    pool=[];rng=np.random.default_rng(seed)
    for r in grid(rng,nr):
        so,b=make(r,alpha=alpha)
        a=so.solve()
        if 'Solved' not in str(a.status):continue
        f=features(r,b,D,extra)
        pool.append((r,so,f,np.array(a.x[:12])))
    return pool
def check_moment():
    rng=np.random.default_rng(42);n=9
    q=np.linalg.qr(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))[0]
    p=(abs(q)**2).sum(1)/3
    r=q/np.sqrt(3*p[:,None])
    v=adj(np.linalg.svd(r[:,None,:].conj(),full_matrices=True)[2])[:,:,1:]
    from gate import sigma
    basis=v[:,None]@sigma@adj(v)[:,None]/2
    P=r[:,:,None]*r[:,None,:].conj()
    Y=rng.normal(size=(n,4))
    Y[:,0]=np.exp(Y[:,0]);Y/=p@Y[:,0]
    A=np.einsum('id,idjk->ijk',Y,basis)
    err=0
    for i,j in permutations(range(n),2):
        x=np.trace(P[i]@P[j]).real;y=np.trace(A[i]@P[j]).real/Y[i,0]
        u=charge(p[i],p[j],Y[i,0],Y[j,0],x,y)
        v=sum(p[k]*features(r[[i,j,k]],basis[[i,j,k]])[0]@Y[[i,j,k]].ravel() for k in range(n) if k not in (i,j))
        err=max(err,max(abs(u-v)))
    print('moment error',err)
    assert err<1e-10
if __name__=='__main__':check_moment()
