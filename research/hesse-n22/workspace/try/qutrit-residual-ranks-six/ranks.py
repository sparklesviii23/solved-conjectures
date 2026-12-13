"""Condition on the absolute price ranks of an ordered triple."""
from residual import *
from terms import centered
from itertools import permutations
import residual
rankdata=np.array(list(permutations(range(6),3)))
def expand(J):
    n=len(J)
    r=np.sort(np.where((np.arange(6)[None,:,None]==J[:,None,:]).any(axis=2),6,np.arange(6)[None,:]),axis=1)[:,:3]
    S=np.zeros((n,6,33));u=np.arange(n)
    for i in range(3):S[u,J[:,i],:32]=s[i]
    S[u,r[:,0],31]=1.
    S[u,r[:,2],32]=1.
    S[u,r[:,1],22]=3.
    S[u,r[:,1],31:]=-1.
    return S
keep=np.r_[0:12,22:33]
def prog(a,P,Q,R,Z,v,S):
    N,b,cc=price_program(a,P,Q,R,Z,v)
    alpha=(1-v)/3
    c=1/alpha-2
    U=np.pad(N.toarray(),((0,0),(0,1)))
    # Keep the six residual linear conditions, change the preceding seven.
    U[-61:-54]=-np.vstack([S[0],np.diff(S,axis=0),c*S[0]-S[5]])
    # Last residual PSD upper bound is h_max I-B, h_max in column 32.
    U[-27:-6,31]=0.
    U[-27:-6,32]=-psd(I)
    assert np.max(abs(U[-48:-27,31]-psd(I)))<1.e-10
    return sp.csc_matrix(U),b,cc
class Ranked:
    def __init__(self,a,P,Q,R,Z,v,S):
        M,b,cc=prog(a,P,Q,R,Z,v,S)
        self.s=cl.DefaultSolver(sp.csc_matrix((33,33)),np.eye(33)[0],M,b,cc,settings())
    def extreme(self,y):
        q=np.zeros(33)
        q[keep]=y
        for f in [1.,.1,.01]:
            self.s.update(q=q*f)
            t=self.s.solve()
            if "Infeasible" in str(t.status):return None
            if 'Solved' in str(t.status) and max(t.r_dual,t.r_prim)<=1.e-5:
                return np.array(t.x)[keep]
        return None
def pattern(R,r,fields,gr):
    a=R[:,5:8]
    l=a;m=np.roll(a,1,1);u=np.roll(a,2,1)
    P0,Q0,C=variables(R)
    x=P0[0];y=Q0[0]
    F=centered(P0,Q0,l,m,u,6);G=centered(Q0,P0,l,u,m,6)
    i=(r-2.5)/2.5;j=np.roll(i,1,1);k=np.roll(i,2,1)
    A=[]
    def modes(x,l,m,i,j):
        for v in [np.sign(i-j)] if gr==0 else [i,j]:
            yield v
            yield v*(2*x-1)
            yield v*(2*m-1)
            if gr>=2:
                yield v*(2*l-1)
                yield v*(2*m-1)*(2*x-1)
        if gr>=2:
            yield np.sign(i-j)
            yield np.sign(i-j)*(2*x-1)
    for v,w in zip(modes(x,l,m,i,j),modes(y,l,u,i,k)):
        for f,g in zip(F,G):
            A.append((col(v)*f+col(w)*g)/2)
    # After fixing i,j, any known statistic of k equals its average
    # over the four remaining ranks in conditional expectation.
    base=(np.arange(6)-2.5)/2.5
    def tests(x,P0,i,j,k,l,m):
        _,w,B,_,_=P0
        for z in range(1,3 if gr else 2):
            d=k**z-((base**z).sum()-i**z-j**z)/4
            for v in [1,2*x-1,2*m-1,i,j]:
                yield scalar(v*d);yield 2*col(v*d)*B
    for f,g in zip(tests(x,P0,i,j,k,l,m),tests(y,Q0,i,k,j,l,u)):
        A.append((f+g)/2)
    T=np.array(A)
    G=np.stack([T[...,0,0].real,T[...,1,1].real,2*T[...,0,1].real,2*T[...,0,1].imag],axis=-1)
    Y=G.reshape(len(T),len(R),12).transpose(1,0,2)
    # All global sorted prices are fixed. Condition on the presence
    # of each rank, then on selected rank pair patterns.
    J=(np.arange(6)[None,:,None]==r[:,None,:]).any(axis=2)*1.
    W0=[J[:,:5]-.5]
    if gr>=2:W0.append(np.stack([J[:,p]*J[:,q]-.2 for p in range(5)for q in range(p+1,6)],axis=1))
    w=np.concatenate(W0,axis=1)
    L=np.einsum('ti,tjb->tijb',w,fields).reshape(len(R),-1,23)
    return np.concatenate([L,np.pad(Y,((0,0),(0,0),(0,11)))],axis=1)
def augment(R,args):
    n,wt,hn,order,f,extra,gr=args
    r=R[:,8:11].astype(int)
    S=expand(r)[:,:,keep]
    Y=pattern(R,r,S,gr)
    A,free=features(R,6,n,hn,1,wt)
    c=channels(*geo(R),order,f,extra)
    K=np.pad(c,((0,0),(0,0),(0,1)))
    K[:,:,21]=0.
    K+=c[:,:,21,None]*S[:,0,None,:]
    F=np.pad(A,((0,0),(0,0),(0,11)))
    return np.concatenate([Y,K,F],axis=1),Y.shape[1]+free+c.shape[1]
def rank_old(R,A):
    T=A[:,:12].reshape(-1,3,4)[:,:,:2].sum(axis=2)
    B=np.einsum('ti,ijk->tjk',A[:,12:21],BI)
    E=np.linalg.eigvalsh(B)
    J=np.argsort(np.argsort(np.column_stack([T,E]),axis=1),axis=1)
    return np.column_stack([R[:,:8],J[:,:3]]),np.column_stack([A[:,:21],E[:,0],E[:,2]])
if __name__=="__main__":
    d=np.load("../qutrit-residual-price-six/rich.npz")
    R,A=rank_old(d['rows'],d['cost'])
    print("extreme",augment(R[:2],(3,2,2,2,0,1,1))[0].shape)
    N=0;worst=0.
    R,A=R[:70],A[:70]
    for k,data in enumerate(zip(*geo(R))):
        S=expand(R[k:k+1,8:11].astype(int))[0]
        o=Ranked(*data,.79313,S)
        val=o.extreme(-A[k])
        if val is None:continue
        N+=1;worst=max(worst,A[k]@(A[k]-val))
    print("solves",N,"loss vs initialization",worst)
    assert N>=67 and worst<2.e-5
