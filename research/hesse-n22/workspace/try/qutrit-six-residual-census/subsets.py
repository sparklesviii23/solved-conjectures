from local import *
from triples import linear_plane
def planes(V):
    A=[]
    for q in V:
        _,_,h=np.linalg.svd(q.conj()[None,:],full_matrices=True)
        Q=h[1:].conj().T
        assert np.linalg.norm(q.conj()@Q)<1.e-7
        A.append(Q)
    return np.array(A)
def many(V,groups=None,v=.79313,verbose=False):
    k=len(V)
    if groups is None:groups=list(combinations(range(k),3))
    n=4*k+10*len(groups)+1
    e=np.eye(n);Y=planes(V)
    alpha=(1-v)/3
    T=np.zeros((k,n,3,3),complex)
    L=np.stack([e[4*i]+e[4*i+1]for i in range(k)])
    for i,Q in enumerate(Y):
        T[i,4*i:4*i+4]=Q@P@adj(Q)
    C=T-col(alpha*L)*I
    blocks=[np.array([L.sum(axis=0)])]
    cones=[cl.ZeroConeT(1)]
    for i in range(0,4*k,4):
        blocks.append(np.stack([e[i]+e[i+1],e[i]-e[i+1],2*e[i+2],2*e[i+3]]))
        cones.append(cl.SecondOrderConeT(4))
    for i,j in permutations(range(k),2):
        blocks.append(psd(C[i]-C[j]+col(v*L[j]-e[-1])*I).T)
        cones.append(cl.PSDTriangleConeT(6))
    for h,g in enumerate(groups):
        p=4*k+10*h
        HH=np.zeros_like(T[0]);HH[p:p+8]=H
        for i,beta in zip(g,[e[p+8],e[p+9],-e[p+8]-e[p+9]]):
            blocks.append(psd(C[i]-HH-col(beta+e[-1]/3)*I).T)
            cones.append(cl.PSDTriangleConeT(6))
    M=-sp.csc_matrix(np.vstack(blocks));b=np.zeros(M.shape[0]);b[0]=-1
    st=settings()
    st.max_iter=200;st.tol_gap_abs=st.tol_gap_rel=st.tol_feas=1.e-8
    sol=cl.DefaultSolver(sp.csc_matrix((n,n)),-e[-1],M,b,cones,st)
    t=sol.solve()
    if verbose:print(k,len(groups),t.x[-1],t.status,t.r_prim,t.r_dual)
    return t.x[-1],str(t.status),np.array(t.x[:-1]),np.array(t.z),max(t.r_prim,t.r_dual)
def special():
    h=(1+np.sqrt(5))/2
    V=np.array([np.roll([0.,1.,s*h],i)for i in range(3)for s in (1.,-1.)])
    yield "icosahedral",V/np.sqrt(1+h*h)
    z=np.exp(2j*np.pi/3)
    W=np.array([[1.,0.,0.],[1.,0.,0.],[0.,1.,0.]]+[[0.,1./np.sqrt(3),np.sqrt(2./3)*z**i]for i in range(3)])
    yield "split_flag",W
    V=np.array([[1,np.sqrt(2)*z**i,0]for i in range(3)]+[[1,0,np.sqrt(2)*z**i]for i in range(3)])
    yield "two_trine",V/np.sqrt(3)
    W=np.array([np.roll([0.,1.,-z**i],j) for i in range(3)for j in range(3)])/np.sqrt(2)
    yield "Hesse",W
def test():
    for name,V in special():
        print(name)
        for k in (3,4):
            t0=time.perf_counter()
            L=np.array([many(V[list(g)])[0]for g in combinations(range(len(V)),k)])
            print(k,L.min(),L.max(),time.perf_counter()-t0,flush=True)
        if len(V)>6:break
        W=V[:4]
        L=[many(V[list(g)],[(0,1,2),(0,1,3)])[0]for g in permutations(range(6),4)if g[0]<g[1]and g[2]<g[3]]
        print("pairs",min(L),max(L),flush=True)
if __name__=="__main__":test()
