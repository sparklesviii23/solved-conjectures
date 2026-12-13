"""Oracles minimizing a linear form over three complementary costs and the exact local hull."""
import numpy as np
import clarabel as cl
import scipy.sparse as sp
from game import psd,H
from pair import settings
from itertools import permutations,product
import time,sys
D=np.eye(22);I=np.eye(3)
traces=np.stack([D[i]+D[i+1]for i in [0,4,8]])
P=np.array([[[1,0],[0,0]],[[0,0],[0,1]],[[0,1],[1,0]],[[0,1j],[-1j,0]]],complex)
def build(R):
    """rows (x,y,real,imag,equality). 0 none, 1 means rays 1,2 equal, 2 all equal."""
    x,y,a,b,r=np.array(R)[:,:5].T
    t=np.zeros((len(x),3,3),complex)
    t[:,0,0]=1.
    t[:,1,0]=np.sqrt(x);t[:,1,1]=np.sqrt(1-x)
    t[:,2,0]=np.sqrt(y);t[:,2,1]=np.sqrt(1-y)*(a+1j*b)
    t[:,2,2]=np.sqrt((1-y)*np.maximum(1-a*a-b*b,0.))
    Q=np.broadcast_to(I[:,1:],t.shape+(2,)).copy().astype(complex)
    Q[...,0,:]=-t[...,1:].conj()
    Q[...,1:,:]-=t[...,1:,None]*t[...,None,1:].conj()/(1+t[...,0,None,None])
    assert np.max(abs(np.einsum('...ik,...il->...kl',Q.conj(),Q)-np.eye(2)))<1.e-7
    assert np.max(abs(np.einsum('...ik,...i->...k',Q.conj(),t)))<1.e-7
    return t,Q
def gram(row):
    t,_=build([row]);g=t[0].conj()@t[0].T
    return [*abs(g[np.triu_indices(3,1)])**2,np.linalg.det(g).real]
def linear_plane(Q):
    A=np.zeros((3,22,3,3),complex)
    for i in range(3):A[i,4*i:4*i+4]=Q[i]@P@Q[i].conj().T
    return A
def program(Q,eq,v):
    A=linear_plane(Q)
    C=A-((1-v)/3)*traces[:,:,None,None]*I
    E=psd(I)
    B=psd(C)
    Z=[traces.sum(axis=0)]
    if eq>0:Z.extend(D[4:8]-D[8:12])
    if eq>1:Z.extend(D[:4]-D[4:8])
    cones=[cl.ZeroConeT(len(Z))]
    blocks=[np.array(Z)]
    for i in (0,4,8):
        blocks.append(np.stack([D[i]+D[i+1],D[i]-D[i+1],2*D[i+2],2*D[i+3]]))
        cones.append(cl.SecondOrderConeT(4))
    for i,j in permutations(range(3),2):
        cones.append(cl.PSDTriangleConeT(6))
        blocks.append((B[i]-B[j]+v*traces[j,:,None]*E).T)
    HH=np.zeros_like(B[0])
    HH[12:20]=psd(H)
    g=[D[20],D[21],-D[20]-D[21]]
    for j in range(3):
        cones.append(cl.PSDTriangleConeT(6))
        blocks.append((B[j]-HH-g[j][:,None]*E).T)
    M=-sp.csc_matrix(np.vstack(blocks))
    b=np.zeros(M.shape[0]);b[0]=-1
    return M,b,cones
class Oracle:
    def __init__(self,Q,eq,v=.79313):
        M,b,cones=program(Q,eq,v)
        self.s=cl.DefaultSolver(sp.csc_matrix((22,22)),D[0],M,b,cones,settings())
    def extreme(self,y):
        self.s.update(q=np.r_[y,np.zeros(10)])
        t=self.s.solve()
        if 'Solved' not in str(t.status) or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x[:12])
def special(n=33):
    for x in np.linspace(0,1,n):
        yield (x,x,1.,0.,1.)
        yield (x,x,-1.,0.,0.)
        yield (x,x,1.,0.,0.)
        yield (x,0.,0.,0.,0.)
    yield (1.,1.,1.,0.,2.)
    for x in [0.,1/9,1/6,1/4,1/3,1/2,2/3]:
        for y in [0.,1/9,1/6,1/4,1/3,1/2,2/3]:
            for a,b in [(0,0),(1,0),(-1,0),(-.5,0),(.5,0),(.25,.75),(0,1)]:yield (x,y,a,b,0.)
    for cos3 in [1,.5,-.5,-1]:
        a=(.5*cos3-.25)/.75
        b=.5*np.sqrt(1-cos3**2)/.75
        yield (.25,.25,a,b,0.)
def generate(n=7,seed=12):
    from scipy.stats import qmc
    x,y,u,f=qmc.Sobol(4,seed=seed).random_base2(n).T
    a=np.sqrt(u)*np.cos(f*np.pi);b=np.sqrt(u)*np.sin(f*np.pi)
    for i in range(len(x)):
        s=x[i];h=y[i];p=a[i];q=b[i]
        j=i%12
        if j==0:s*=.6;h*=.6
        if j==1:h=s
        if j==2:h=0.
        if j==3:q=0.
        if j==4:p,q=np.cos(f[i]*np.pi),np.sin(f[i]*np.pi)
        if j==5:s*=.4;h*=.4;p=-u[i]
        if j==6:s*=.5;h*=.5
        if j==7:s*=.55;h*=.55;p=-u[i]**.5;q=0.
        if j==8:s=.25+.2*(s-.5);h=.25+.2*(h-.5)
        if j==9:s*=.5;h*=.5;p=0.;q=0.
        if j==10:s*=.4;h*=.4;p=.2+(p-.2)*.5
        if p*p+q*q>1+1.e-9:continue
        yield (s,h,p,q,0.)
if __name__=="__main__":
    t=time.perf_counter()
    for v in [.75,.79313]:
        R=list(special(9));_,Q=build(R)
        O=[Oracle(q,r[-1],v)for q,r in zip(Q,R)]
        W=[o.extreme(np.zeros(12)) for o in O]
        print(v,len(R),sum(x is not None for x in W),'time',time.perf_counter()-t)
        for j in range(len(R)-4,len(R)):
            print(gram(R[j]),None if W[j] is None else W[j].round(5))
