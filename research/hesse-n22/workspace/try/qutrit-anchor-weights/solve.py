from weighted import *
from schur import Solver
def build(problem,cap=100):
    shapes=[];Cs=[];Bs=[];sc=[];tr=[]
    for C,B,s,keys,scale,trace,ix in problem:
        shapes.extend(s);Cs.append(C[ix]);Bs.append(B[ix]);sc.append(scale);tr.append(trace)
    C=np.vstack(Cs);t=len(C);d=C.shape[1];b=np.zeros(t+1);b[-1]=cap
    C=np.vstack([C,np.zeros(d)])
    tr=np.concatenate(tr)
    A=sparse.bmat([[sparse.block_diag(Bs),sparse.csr_matrix((t,1))],[sparse.csr_matrix(tr[None]),sparse.csr_matrix([[1.]])]],format='csr')
    g=np.zeros(d);g[-1]=-1
    norm=1/np.maximum(np.sqrt((C*C).sum(1)+np.asarray(A.multiply(A).sum(1))[:,0]),1e-14)
    C=norm[:,None]*C;A=sparse.diags(norm)@A;b=b*norm
    U,s,Vt=la.svd(C,full_matrices=True)
    rank=sum(s>1.e-10)
    Z=U[:,rank:]
    inv=Vt[:rank].T@(U[:,:rank].T/s[:rank,None])
    y0=inv.T@g
    print('free rank',rank,'err',np.linalg.norm(g-C.T@y0),flush=True)
    assert np.linalg.norm(g-C.T@y0)<1.e-7
    H=Z.T@((A@A.T)@Z);rhs=Z.T@b
    _,R,p=la.qr(H,pivoting=True)
    ix=p[:sum(abs(R.diagonal())>1e-11)]
    print('eq rank',len(ix),'of',len(Z.T),'columns',A.shape[1],flush=True)
    Z=Z[:,ix]
    solver=Solver(Z.T@A,rhs[ix],-A.T@y0,shapes+[1])
    return solver,lambda x:inv@(b-A@x),np.concatenate(sc)
def result(P,z,X):
    errs=[];k=0
    for C,B,s,keys,scale,trace,ix in P:
        x=X[k:k+len(scale)]
        err=np.abs(C@z+B@x)
        errs.append([max(err),np.linalg.norm(err,1),x@trace]);k+=len(scale)
    return np.array(errs)
def run(a,M,od,b,s,t,k=0,D=2,H=2,v=.75):
    t0=clock()
    params=(a,M,D,H,(1-v)/3,od,b,s,t,k)
    P=setup(*params)
    solver,free,sc=build(P)
    print('built',clock()-t0,flush=True)
    X,y,S,f,g,err,it=solver.solve(verbose=True,itmax=56,tol=2.e-8)
    z=free(X)
    errors=result(P,z,X)
    print('est',z[-1],'residuals',errors,'time',clock()-t0,flush=True)
    if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),z=z,x=X[:-1]*sc,errors=errors,params=params)
if __name__=='__main__':run(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:10]),*map(float,sys.argv[10:]))
