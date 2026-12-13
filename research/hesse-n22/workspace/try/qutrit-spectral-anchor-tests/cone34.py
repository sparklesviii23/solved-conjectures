from family import *
def shape(a,u,k=4):
    v=(3-a-3*u)/k
    x=1-1/(3*u)
    y=1-1/(k*v)
    w=np.exp(2j*np.pi/k)
    assert 0<y<1 and 0<x<1
    r=np.array([[1,0,0]]+[[x**.5,np.exp(2j*np.pi*j/3)*(1-x)**.5,0]for j in range(3)]+
        [[y**.5,0,w**j*(1-y)**.5] for j in range(k)])
    q=np.array([a,u,u,u]+[v]*k)
    assert np.linalg.norm(np.einsum("i,ijk->jk",q,P(r))-I)<1.e-12
    return r,q
def symmetric(a,u,lo=0,hi=0,cap=None,ex='both',sg=1,guard=.002,al=.0689572):
    r,p=shape(a,u)
    def costsets():
        for j in range(6):
            i=j//2
            e=np.eye(3)[[1,2,2,2,1,1][j]]
            axis=i if i<2 else 3
            f=[]
            for h in range(len(r)):
                if (0 if h==0 else 1 if h<4 else 2)!=i:f.append(np.zeros((3,3)));continue
                g=P(e) if j in [0,1,3,4]else I-P(e)-P(r[h])
                f.append(g-al*I)
            yield np.stack(f)
    C=np.stack(list(costsets()),axis=1)
    J=[(0,1,2),(0,1,4),(0,4,5),(0,4,6)]
    dim=47
    E=np.eye(dim)
    m,n,t,w,c,b=E[:6]
    data=[(m+n)[None,:]]
    cones=[cl.ZeroConeT(1)]
    # Positivity of costs and constant assignments
    nn=[z-guard*(m+n) for z in E[:6]]+[(1-3*al)*z-E[-1] for z in (m+n,t+w,c+b)]
    if sg<0:m,n=n,m
    if cap is not None:nn.append(m-n-cap*(m+n))
    for f,g,h in [(u,t,w),(p[4],b,c)]:
        if ex=="pareto":nn.extend([n-(1+guard)*(g if (f==u)else h),m-(1+guard)*(h if (f==u)else g)])
        for B in set((lo,hi)):
            k=(f/a)**B*(1+guard)
            if ex in ['both','trace']:nn.append(m+n-k*(g+h))
            if ex in ['both','eig']:nn.extend([m-k*g,m-k*h])
        if cap is not None:nn.extend([cap*(g+h)*(1-guard)+z*(g-h)for z in [1,-1]])
    cones.append(cl.NonnegativeConeT(len(nn)))
    data.append(np.stack(nn))
    def block():
        cones.append(cl.PSDTriangleConeT(6))
        data.append(np.zeros((21,dim)))
        return data[-1].T
    Eye=psd(I)
    B=psd(C)
    for i,j in [(0,1),(0,4),(1,2),(1,4),(4,5),(4,6)]:
        for k,l in [(i,j),(j,i)]:
            R=block()
            R[:6]=B[k]-B[l]+C[l].trace(axis1=1,axis2=2).real[:,None]*Eye
            R[-1]=-Eye
    for z,lab in enumerate(J):
        base=6+10*z
        for d,k in enumerate(lab):
            R=block()
            R[:6]=B[k]
            R[base:base+8]=-psd(H)
            if d<2:R[base+8+d]=-Eye
            else:
                R[base+8:base+10]=Eye
                R[-1]=-Eye
    o=cl.DefaultSettings()
    o.verbose=False;o.tol_gap_abs=o.tol_gap_rel=o.tol_feas=3.e-9
    M=np.vstack(data)
    sol=cl.DefaultSolver(sp.csc_matrix((dim,dim)),-E[-1],sp.csc_matrix(-M),np.r_[-1.,np.zeros(len(M)-1)],cones,o).solve()
    return sol.x[-1],np.array(sol.x[:6])
