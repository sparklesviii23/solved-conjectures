"""Optimize a pool of qutrit projective measurements with a planted contact line."""
from certgen import *
from scipy.optimize import linprog
def run(name):
    f=getframe(name);n,d=f.shape;assert d==3
    E=f[:,:,None]*f[:,None,:].conj();white=E.trace(axis1=1,axis2=2).real[:,None,None]*np.eye(d)/d;Bs=[];piv=[]
    for i,r in enumerate(f):
        a=r/np.linalg.norm(r);_,_,V=np.linalg.svd(a.conj()[None,:],full_matrices=True);C=V[1:].conj().T
        for j,k in itertools.combinations(range(n),2):
            for s in (.5,1,2):
                A=C.conj().T@(E[j]-s*E[k])@C
                _,U=np.linalg.eigh(A);Bs.append(np.column_stack((a,C@U)));piv.append(i)
    B=np.array(Bs);nb=len(B);H=pack(B.transpose(0,2,1)[:,:,:,None]*B.transpose(0,2,1)[:,:,None,:].conj());M=nb*d*n
    ii=np.arange(M).reshape(nb,d,n);rows=[];cols=[];vals=[];rhs=[]
    def add(indices,values,y):
        rows.extend([len(rhs)]*len(indices));cols.extend(indices);vals.extend(values);rhs.append(y)
    for j in range(nb):
        for k in range(d):add([*ii[j,k],M+j],[*np.ones(n),-1],0)
    add(list(range(M,M+nb)),np.ones(nb),1)
    for j in range(n-1):
        for k in range(d*d):add([*ii[:,:,j].ravel(),M+nb],[*H[:,:,k].ravel(),-pack(E-white)[j,k]],pack(white)[j,k])
    A=sparse.coo_matrix((vals,(rows,cols)),shape=(len(rhs),M+nb+1)).tocsr();obj=np.zeros(M+nb+1);obj[-1]=-1
    sol=linprog(obj,A_eq=A,b_eq=rhs,method='highs');assert sol.success
    v=sol.x[-1];results=[]
    for j,weight in enumerate(sol.x[M:M+nb]):
        if weight<1e-10:continue
        R=np.maximum(0,sol.x[ii[j]]);R/=R.sum(1)[:,None];R=np.rint(R*SCALE).astype('int64');R[np.arange(d),R.argmax(1)]+=SCALE-R.sum(1)
        results.append([piv[j],int(weight*SCALE*.999),packc(B[j]),R.tolist()])
    (p/f'block_{name}.gz').write_bytes(gzip.compress(json.dumps(dict(v=int(v*SCALE*.999),bases=results)).encode(),mtime=0));print(name,v*.999,flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:run(name)
