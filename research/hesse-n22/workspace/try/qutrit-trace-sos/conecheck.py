from bench import *
import clarabel as cl
import os
def data(c,D,limits,pdeg=2,extra=2,alpha=1/12):
    M,t,s,keys,r=basis(c,D,limits,pdeg,extra,alpha)
    m=M.shape[1];nf=len(t)
    sc=np.ones(m-nf);tr=0*sc
    k=0
    for b in s:
        for j in range(b):
            sc[k:k+j]=2**(-.5)
            tr[k+j]=1
            k+=j+1
    d=9*(pdeg+1)+2*(pdeg+2)+extra
    ind=np.array([d*(a*len(limits)+b)+j for a,b,j in t])
    return M,t,s,keys,r,sc,tr,ind
def cones(s):
    return [cl.PSDTriangleConeT(k) if k>1 else cl.NonnegativeConeT(1) for k in s]
def options():
    opt=cl.DefaultSettings();opt.verbose=bool(os.getenv('VERB'));opt.max_iter=200;opt.max_threads=4
    opt.chordal_decomposition_enable=False
    return opt
def check(c,D,limits,Z):
    M,t,s,keys,r,sc,tr,ind=data(c,D,limits)
    t0=now()
    T=M[:,:len(t)]
    m=len(sc)+1
    V=T@Z[ind];u=T@np.array([.5*(j==27) for a,b,j in t])
    C=sparse.hstack([sparse.csr_matrix(u[:,None]),M[:,len(t):]@sparse.diags(sc)]).tocsr()
    A=sparse.vstack([C[r],np.r_[0,tr][None],sparse.hstack([sparse.csr_matrix((m-1,1)),-sparse.eye(m-1)])]).tocsc()
    obj=np.zeros(m);obj[0]=-1
    b=np.r_[-V[r],10000.,np.zeros(m-1)]
    K=[cl.ZeroConeT(len(r)),cl.NonnegativeConeT(1)]+cones(s)
    opt=options()
    so=cl.DefaultSolver(sparse.csc_matrix((m,m)),obj,A,b,K,opt)
    print('init time',now()-t0,flush=True)
    res=so.solve()
    x=np.array(res.x)
    print(c,res.status,'margin',x[0],'error',max(abs(C@x+V)),'trace',tr@x[1:],'time',round(now()-t0,2),'iter',res.iterations,flush=True)
if __name__=='__main__':
    Z=np.load('../qutrit-cost-colors/smooth.npz')['Z'][:148]
    for c in [(0,0,0),(0,0,1),(0,1,1),(1,1,1)]:
        check(c,int(sys.argv[1]),[(.4,.85),(.85,4)],Z)
