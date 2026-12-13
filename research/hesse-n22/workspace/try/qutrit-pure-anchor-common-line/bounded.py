from point import *
def capsolve(row,budget=24.,penalty=.00015,verbose=False):
    Q,A,C,R=setupSOC(row,'sc')
    K=Q.shape[-1]
    trace=np.trace(Q,axis1=0,axis2=1)
    A[0]=trace
    v=np.concatenate([svec0(np.eye(c.dim)) if isinstance(c,cl.PSDTriangleConeT) else np.ones(1)for c in C[2:]])
    slack=np.r_[np.zeros(K+1),v]
    g=np.column_stack([np.vstack(A),slack])
    g=np.vstack([g,np.r_[np.zeros(K),1.]])
    m=-sp.csc_matrix(g)
    b=np.r_[slack*penalty,0.];b[0]=-1.
    s=settings();s.max_iter=200
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-7
    q=objective(row,Q)
    S=cl.DefaultSolver(sp.csc_matrix((K+1,K+1)),np.r_[q,budget],m,b,C+[cl.NonnegativeConeT(1)],s)
    t=S.solve()
    z=np.array(t.z[:-1])
    a,B,*Y=split(z,C)
    U=[simplify(x)for x in Y]
    G=np.vstack(A[2:])
    M=residual(q,G,U);d=np.linalg.eigvalsh(M)
    ell=np.sum([np.trace(x).real if isinstance(x,np.ndarray)else x for x in U])
    if verbose:
        print("solver",str(t.status),t.iterations,round(t.obj_val,6),round(a,6),"min",round(d[0],6),"trace",round(ell,3),"pieces",len(U))
    return d[0],U,(M,q,G,t)
def run():
    from probe import case
    for x,y in [(.15,.35),(.25,.25),(.28,.28),(.354,.436),(.125,.375),(.36,.5),(.05,.498)]:
        row=case((x,y,0.,0.,-1 if x!=.05 else 1))
        print(x,y)
        for W in [10.,30.,100.,300.]:capsolve(row,W,verbose=True)
if __name__=="__main__":run()
