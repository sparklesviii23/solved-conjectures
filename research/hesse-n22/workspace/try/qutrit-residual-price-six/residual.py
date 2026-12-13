"""Six labels. A unitary basis completes every residual of a measured triple."""
from fresh import *
import triples
from triples import H,psd,cl,sp,settings,program,linear_plane,traces
BI=np.concatenate([np.eye(3)[None],H],axis=0)
BAS=np.zeros((32,3,3),complex)
BAS[22:31]=BI
W=np.eye(32)
s=np.pad(traces,((0,0),(0,10)))
m=W[31]
t=3*W[22]
taken=np.r_[0:12,22:32]
def tr(A):return np.trace(A,axis1=-2,axis2=-1).real
def pairtr(A,B):return np.einsum('...ij,...ji->...',A,B).real
def roots(X):
    w,U=np.linalg.eigh(X)
    assert w.min()>-2.e-7,w.min()
    return (U*np.sqrt(np.maximum(w[...,None,:],0.)))@adj(U)
def geo(rows):
    a=rows[:,5:8]
    V,Q=build(rows)
    P=outer(V,V)
    R=I-(col(a)*P).sum(axis=1)
    return a,P,Q,R,roots(R)
def price_program(a,P,Q,R,Z,v=.79313):
    N,b,cc=program(Q,0,v)
    alpha=(1-v)/3
    c=1/alpha-2
    b=b.copy()
    # Normalize total local plus complementary trace to two.
    N=sp.hstack((N,sp.csc_matrix((N.shape[0],10)))).toarray()
    N[0]-=t;b[0]=-2.
    r=pairtr(R,BAS)
    k=a@s+r
    S=s.sum(axis=0)+t
    L=.55*k-a**2@s
    u=tr(R)
    g=pairtr(Z,BAS)
    H0=tr(linear_plane(Q)@R)
    h=np.pad(H0,((0,0),(0,10)))
    linear=np.vstack([m,s-m,c*m-s,r-.1295*t,t-r,.55*S-k,(v+alpha)*u*s-h-alpha*r])
    blocks=[linear]
    cc.append(cl.NonnegativeConeT(len(linear)))
    for A in [BAS-col(m)*I,c*col(m)*I-BAS]:
        blocks.append(psd(A).T);cc.append(cl.PSDTriangleConeT(6))
    for D0 in [[L+t,L-t,2*r],[(1-alpha)*t+r,(1-alpha)*t-r,2*g]]:
        blocks.append(np.stack(D0));cc.append(cl.SecondOrderConeT(3))
    D0=np.vstack(blocks)
    M=sp.csc_matrix(np.vstack([N,-D0]))
    b=np.r_[b,np.zeros(len(D0))]
    return M,b,cc
class Costs:
    def __init__(self,a,P,Q,R,Z,v):
        M,b,cc=price_program(a,P,Q,R,Z,v)
        self.s=cl.DefaultSolver(sp.csc_matrix((32,32)),W[0],M,b,cc,settings())
    def extreme(self,y):
        q=np.zeros(32)
        q[taken]=y
        self.s.update(q=q)
        t=self.s.solve()
        if 'Solved' not in str(t.status) or max(t.r_dual,t.r_prim)>1.e-5:return None
        return np.array(t.x)[taken]

# Four groups of global statistics. The minimum s can be any common lower
# bound satisfying s_i <= c m. Compute free channels over unordered pairs.
def channels(a,P,Q,R,Z,order=2,wt=1,extra=1):
    N=len(a)
    F=[]
    G=col(a)*P
    K=np.zeros((N,22,3,3),complex)
    K[:,:12]=np.einsum('taij,ab->tbij',G,s[:,:12])
    K[:,12:21]=Z[:,None]@BI@Z[:,None]
    S=(s.sum(axis=0)+t)[taken]
    M=m[taken]
    J=tr(K)
    for k in range(3):
        i,j=(k+1)%3,(k+2)%3
        X,Y=P[:,i],P[:,j]
        x=pairtr(X,Y)
        delta=a[:,i]-a[:,j]
        q=a[:,i]+a[:,j]-1.
        C=G[:,k]-(I-G[:,i]-G[:,j])*.25
        E=col(s[k,taken])*G[:,k,None]-(K-col(s[i,taken])*G[:,i,None]-col(s[j,taken])*G[:,j,None])*.25
        d=s[k,taken]-(S-s[i,taken]-s[j,taken])*.25
        # The last term treats residual scalar prices with no weight.
        h=[np.broadcast_to(I,(N,3,3)),X+Y,sym(X@Y),X-Y]
        D0,D1,D2,D3=[pairtr(u,C)for u in h]
        el=[pairtr(u[:,None],E)for u in h]
        f0=[*el[:3],np.broadcast_to(d,(N,len(d)))]
        f1=[el[3]]
        if extra:
            for r in [S/6,J/3,M]:
                f0.extend(a0[:,None]*r for a0 in (D0,D1,D2))
                f1.append(D3[:,None]*r)
            f0.extend(pairtr(u[:,None],K)for u in (C,sym((X+Y)@C),sym((X@Y+Y@X)@C),sym(X@C@Y)))
            f1.extend(pairtr(u[:,None],K)for u in (sym((X-Y)@C),sym((X@Y-Y@X)@C)))
            A,B,T=[pairtr(u[:,None],K)for u in [X+Y,X-Y,sym(X@Y)]]
            for r in [A,T]:
                f0.extend(a0[:,None]*r for a0 in (D0,D1,D2))
                f1.append(D3[:,None]*r)
            f0.append(D3[:,None]*B)
            f1.extend(a0[:,None]*B for a0 in (D0,D1,D2))
        U=[np.ones(N)]
        if wt:U.append(q)
        if wt>1:U.extend([q*q,delta*delta])
        L=[]
        for n in range(order):
            h=np.polynomial.chebyshev.chebval(2*x-1,[0]*n+[1])
            for w in U:
                L.extend((h*w)[:,None]*l for l in f0)
                L.extend((h*w*delta)[:,None]*l for l in f1)
        F.append(np.stack(L,axis=1))
    return np.mean(F,axis=0)
def augment(rows,args):
    n,wt,hn,order,f,extra=args
    A,free=features(rows,6,n,hn,1,wt)
    c=channels(*geo(rows),order,f,extra)
    F=np.pad(A,((0,0),(0,0),(0,10)))
    return np.concatenate([c,F],axis=1),free+c.shape[1]
if __name__=="__main__":
    r=dataset(9,331,3,"physical")
    v=.79313;t0=time.perf_counter()
    A=augment(r[:100],(3,2,2,2,1,1))[0];print(A.shape,np.max(abs(A)))
    out=[]
    for a,P,Q,R,Z in zip(*geo(r)):
        o=Costs(a,P,Q,R,Z,v)
        y=o.extreme(np.zeros(22))
        if y is None:continue
        out.append(y)
    print("ok",len(out),len(r),time.perf_counter()-t0)
    print("normalization",abs(np.array(out)@(s.sum(axis=0)+t)[taken]-2).max())
