"""Assemble the linear equalities for rational reconstruction on a face."""
from faces import *
from math import gcd,lcm
def rounded(tag,j):
    # Reuse the better resolved basis for common faces.
    filename=('p' if j<=4 else 'f')+str(j)+'-faces.json'
    names=info(tag,j)['names']
    rows={}
    for i,k,N in json.load(open(filename)):
        if i>=len(names):continue
        if names[i]!=k:continue
        out=[]
        for z in np.array(N):
            for m in [1,2,3,4,6,9,12,24,36,72]:
                if abs(m*z-np.rint(m*z)).max()<.054:break
            else:raise ValueError((i,k,z))
            out.append(np.rint(m*z).astype(np.int64))
        rows[i]=np.array(out)
    return rows
def ker(n,R):
    p,q=np.tril_indices(n)
    ix=np.zeros((n,n),int)
    ix[p,q]=ix[q,p]=np.arange(len(p))
    j,k=np.nonzero(R)
    i=np.arange(n)
    r=(j[:,None]*n+i).ravel()
    c=ix[k].ravel()
    return sparse.csr_matrix((R[j,k].repeat(n),(r,c)),shape=(len(R)*n,len(p)))
def check(tag):
    y=weights(tag)
    C=sparse.load_npz(tag+'c.npz')
    den=json.load(open(tag+'c.json'))
    data=[C];b=np.zeros(C.shape[0],np.int64);b[-1]=den[-1]
    for j,D,S in sections(tag):
        T=matrix(tag,j)
        N=rounded(tag,j)
        print("layer",j,"kernels",len(N),flush=True)
        a=0
        M=[];checks=[]
        for i,n in enumerate(D['sizes']):
            g=a+n*(n+1)//2
            if i in N:
                X=ker(n,N[i])@T[a:g]
                X.eliminate_zeros()
                if X.nnz:
                    M.append(X)
                    r=np.abs(X@y[S]).max()/D['scales'][i]
                    checks.append((r,i))
            a=g
        L=sparse.vstack(M)
        L=L[L.indptr[1:]!=L.indptr[:-1]]
        print("raw",L.shape,L.nnz,"largest",sorted(checks,reverse=True)[:5],flush=True)
        L=L.tocoo()
        data.append(sparse.csr_matrix((L.data,(L.row,L.col+S.start)),shape=(L.shape[0],C.shape[1])))
    H=sparse.vstack(data);b=np.pad(b,(0,H.shape[0]-len(b)))
    G=sparse.hstack([H,sparse.csr_matrix(b[:,None])]).tocsr()
    G.sort_indices()
    h={}
    for i,(l,r) in enumerate(zip(G.indptr,G.indptr[1:])):
        if l==r:continue
        v=G.data[l:r]
        v//=int(np.sign(v[0]))*int(np.gcd.reduce(v))
        h[G.indices[l:r].tobytes()+v.tobytes()]=i
    G=G[sorted(h.values())]
    print("full",H.shape,H.nnz,"distinct",G.shape,G.nnz,"variables",len(set(G.indices)),flush=True)
    sparse.save_npz(tag+'eq.npz',G)
if __name__=="__main__":check(sys.argv[1])
