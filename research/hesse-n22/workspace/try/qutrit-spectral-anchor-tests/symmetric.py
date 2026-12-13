from family import *
def symmetric(a,u,lo=0,hi=0,cap=None,ex='both',sg=1,guard=.002,al=.0689572):
    r,p=shape(a,u)
    def costsets():
        for j in range(6):
            i=j//2
            e=np.eye(3)[[1,2,2,2,0,0][j]]
            axis=i if i<2 else 3
            f=[]
            for h in range(6):
                if (0 if h==0 else 1 if h<3 else 2)!=i:f.append(np.zeros((3,3)));continue
                g=P(e) if j in [0,1,3,4]else I-P(e)-P(r[h])
                f.append(g-al*I)
            yield np.stack(f)
    C=np.stack(list(costsets()),axis=1)
    J=[(0,1,2),(0,1,3),(0,4,5)]
    dim=37
    E=np.eye(dim)
    m,n,t,w,c,b=E[:6]
    data=[(m+n)[None,:]]
    cones=[cl.ZeroConeT(1)]
    # Positivity of costs and constant assignments
    nn=[z-guard*(m+n) for z in E[:6]]+[(1-3*al)*z-E[-1] for z in (m+n,t+w,c+b)]
    if sg<0:m,n=n,m
    if cap is not None:nn.append(m-n-cap*(m+n))
    for f,g,h in [(u,t,w),(p[3],b,c)]:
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
    for i,j in [(0,1),(0,3),(1,2),(1,3),(4,5)]:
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
if __name__=="__main__":
    for a,u in [(.5,.5),(.51,.507),(.525,.524),(.54,.525),(.545,.501),(.575,.51),(.575,.49),(.613,.4612),(.19,.89),(.22,.88),(.31,.82),(.32,.79)]:
        for mode,cap,hi in [('both',None,1),('trace',None,1),('eig',None,1),('both',.65,0),('both',.8,0)]:
            v,z=max([symmetric(a,u,0,hi,cap,mode,g) for g in [1,-1]],key=lambda t:t[0])
            if v>0:print(a,u,mode,cap,hi,round(v,5),np.round(z,4))
