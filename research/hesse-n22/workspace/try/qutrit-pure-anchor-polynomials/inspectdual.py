from fast import *
def primal(data,W=250,p=.00015,prt=False):
    f,G,b,C=data
    g=np.zeros((192+len(G),191))
    g[:191,:190]=hm()
    g[191:-1,:190]=G;g[191:-1,-1]=b;g[-1,-1]=1.
    beta=np.r_[-1.,np.zeros(190),p*b,0.]
    s=cl.DefaultSettings();s.verbose=False
    s.max_iter=200;s.max_threads=1
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-8
    sol=cl.DefaultSolver(sp.csc_matrix((191,191)),np.r_[f[:,0],W],sp.csc_matrix(-g),beta,C,s).solve()

    X=matrix(np.array(sol.x)[:190])
    d,U=np.linalg.eigh(X)
    print("loss",sol.obj_val,sol.status,"spectrum",np.round(d[-7:],8))
    print("generator",np.round(U[:,-1]*np.sign(U[0,-1]),5))
    print("norm variance",round(np.linalg.norm(X-np.outer(X[:,0],X[:,0])/X[0,0]),9))
    return X
if __name__=="__main__":
    for x in [(.4453125,.453125,.375,.78125),(.4492,.4492,.375,.78125),(.452,.452,.365,.79),(.446,.446,.379,.78)]:
        print(x)
        primal(inputs(-1,x),500,0)
