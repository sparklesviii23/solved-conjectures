"""SDP for all bases on triples selected from the contact labels, plus binary bases."""
from anchors import *
from weighted import testsets
import scipy.sparse as sp,sys
def traceless():
    for i in [0,1]:
        yield I[i,:,None]*I[i,None,:]-I[2,:,None]*I[2,None,:]
    for i,j in combinations(range(3),2):
        A=I[i,:,None]*I[j,None,:]
        yield A+A.T
        yield 1j*(A-A.T)
H=np.stack(list(traceless()))
idx=np.tril_indices(6)
scale=np.where(idx[0]==idx[1],1,np.sqrt(2))
def psd(A):
    B=np.concatenate((np.concatenate((A.real,-A.imag),axis=-1),np.concatenate((A.imag,A.real),axis=-1)),axis=-2)
    return B[...,idx[0],idx[1]]*scale
def game(r,K,delta,al=20687/300000,extra=True,show=False,grad=False):
    n=len(r)
    allowed=[t for t in triples(n) if any(i in t for i in K)]
    dim=4*n+10*len(allowed)+1
    # row vectors are slacks. Cost scale sum s_i = n.
    cones=[cl.ZeroConeT(1)]
    data=[np.zeros((1,dim))]
    data[0][0,:4*n:4]=1
    cones.append(cl.NonnegativeConeT(n))
    out=np.zeros((n,dim));out[np.arange(n),np.arange(n)*4]=1-3*al;out[:,-1]=-1
    data.append(out)
    cones.extend([cl.SecondOrderConeT(4)]*n)
    data.append(np.eye(4*n,dim))
    C=pieces(r)
    C[:,1:]*=1-2*delta
    assert np.linalg.norm(r[0]-I[2])<1.e-9
    C[0]=0
    C[0,0]=(1-delta)*P(I[0])+delta*P(I[1])
    basis=C.copy()
    C[:,0]-=I*al
    eye=psd(I)
    B=psd(C)
    def block():
        cones.append(cl.PSDTriangleConeT(6))
        data.append(np.zeros((21,dim)))
        return data[-1].T
    for i in range(n):
        for j in range(n):
            if i==j or not (extra or i in K or j in K):continue
            R=block()
            R[4*i:4*i+4]=B[i]
            R[4*j:4*j+4]=-B[j]
            R[4*j]+=(1-3*al)*eye
            R[-1]=-eye
    for t,J in enumerate(allowed):
        z=4*n+10*t
        for k,i in enumerate(J):
            R=block()
            R[4*i:4*i+4]=B[i]
            R[z:z+8]=-psd(H)
            if k<2:R[z+8+k]=-eye
            else:
                R[z+8:z+10]=eye
                R[-1]=-eye
    A=-sp.csc_matrix(np.vstack(data));b=np.zeros(A.shape[0]);b[0]=-n
    q=np.zeros(dim);q[-1]=-1
    set0=cl.DefaultSettings();set0.verbose=show
    set0.tol_gap_abs=set0.tol_gap_rel=set0.tol_feas=2.e-9
    set0.max_iter=200;set0.max_threads=1
    t=cl.DefaultSolver(sp.csc_matrix((dim,dim)),q,A,b,cones,set0).solve()
    if 'Solved' not in str(t.status) and max(t.r_dual,t.r_prim)>1.e-6:raise ArithmeticError(t.status)
    if grad:
        A=np.einsum("nd,ndij->nij",np.reshape(t.x[:4*n],(n,4)),basis)
        Y=np.zeros_like(A)
        Z=np.asarray(t.z)[1+5*n:].reshape(-1,21)
        W=np.zeros((len(Z),6,6))
        W[:,idx[0],idx[1]]=Z/scale
        W[:,idx[1],idx[0]]=Z/scale
        W=(W[:,:3,:3]+W[:,3:,3:])+1j*(W[:,3:,:3]-W[:,:3,3:])
        h=0
        for i in range(n):
            for j in range(n):
                if i==j or not (extra or i in K or j in K):continue
                Y[i]+=W[h]
                Y[j]+=np.trace(W[h])*I-W[h]
                h+=1
        for J in allowed:
            for i in J:
                Y[i]+=W[h]
                h+=1
        assert h==len(W)
        g=-2*np.einsum("ijk,ikl,il->ij",A,Y,r)
        return t.x[-1],g,A,Y
    return np.array(t.x),np.array(allowed),t.r_prim,t.r_dual
