"""Primal feasibility proposals for normalized frames underlying fresh contact walks."""
from frames import *
from scipy import sparse
import highspy,itertools
def simulate(raw):
    f=np.array(raw['f']);f=(f[:,:,0]+1j*f[:,:,1])/1e15
    n,d=f.shape
    E=f[:,:,None]*f[:,None,:].conj();white=E.trace(axis1=1,axis2=2).real[:,None,None]*np.eye(d)/d
    ids=np.array(list(itertools.combinations(range(n),d)))
    u,s,v=np.linalg.svd(f[ids].transpose(0,2,1))
    ok=s[:,-1]>.000001;U=u[ok]@v[ok];meta=[['v',v.tolist()] for v in ids[ok]]
    for i,x in enumerate(f):
        x=x/np.linalg.norm(x);C=np.linalg.svd(x.conj()[None,:])[2][1:].conj().T
        sel=np.array(list(itertools.combinations([j for j in range(n) if i!=j],d-1)))
        u,s,v=np.linalg.svd(C.conj().T@f[sel].transpose(0,2,1));V=C@u@v
        B=np.concatenate([np.broadcast_to(x[None,:,None],(len(V),d,1)),V],2)
        U=np.concatenate((U,B));meta.extend([['p',i]]*len(B))
    V=U.transpose(0,2,1);G=pack(V[:,:,:,None]*V[:,:,None,:].conj()).reshape(-1,d*d)
    hv=highspy.Highs();hv.setOptionValue('output_flag',False);hv.setOptionValue('threads',1)
    rhs=np.r_[pack(white)[:-1].ravel(),1];m=len(rhs)
    hv.addRows(m,rhs,rhs,0,[],[],[])
    def add(arr,c,ub):
        A=sparse.csc_matrix(arr);hv.addCols(len(c),c,np.zeros(len(c)),ub,A.nnz,A.indptr,A.indices,A.data)
    add(np.r_[-pack(E-white)[:-1].ravel(),0][:,None],[-1],[.794 if d==3 else .784])
    add(np.column_stack([np.eye(m),-np.eye(m)]),[10.]*2*m,[100.]*2*m)
    start=hv.getNumCol();records=[];seen=set();cols=[]
    def insert(M,lab,tag):
        lab=tuple(map(int,lab));P=pack(M.T[:,:,None]*M.T[:,None,:].conj());a=np.zeros((n,d*d));np.add.at(a,list(lab),P)
        vec=np.r_[a[:-1].ravel(),1];key=np.round(vec,9).tobytes()
        if key in seen:return
        seen.add(key);cols.append(vec);records.append((tag,lab,M))
    for j in range(n):insert(U[0],[j]*d,meta[0])
    for it in range(80):
        if cols:add(np.array(cols).T,[0.]*len(cols),[1.]*len(cols));cols.clear()
        hv.run();sol=hv.getSolution();b=np.array(sol.col_value);y=np.array(sol.row_dual)
        if b[0]>(.7932 if d==3 else .7824) and max(b[1:start])<1e-8:
            mix=[]
            for k in np.flatnonzero(b[start:]>1e-14):
                tag,lab,M=records[k];mix.append([tag,lab,np.rint(np.stack([M.real,M.imag])*1e15).astype(np.int64).tolist(),round(b[k+start]*1e15)])
            return dict(v=round(b[0]*1e15),mix=mix)
        weights=np.vstack((y[:-1].reshape(n-1,d*d),np.zeros(d*d)))
        scores=(G@weights.T).reshape(-1,d,n);labs=scores.argmax(2);s=scores.max(2).sum(1)
        for k in np.argsort(s)[-min(192,len(s)):]:
            if s[k]>-y[-1]+1e-9:insert(U[k],labs[k],meta[k])
        W=unpack(weights,d);vals,B=np.linalg.eigh(W[:,None]-W[None,:]);s=np.trace(W,axis1=1,axis2=2).real[None,:]+np.maximum(vals,0).sum(2)
        for j,k in zip(*np.where(s>-y[-1]+1e-9)):insert(B[j,k],np.where(vals[j,k]>0,j,k),['b'])
        if not cols:break
    return None
if __name__=='__main__':
    rows=json.loads(gzip.decompress((p/'fresh.gz').read_bytes()));records=[]
    for ix,row in enumerate(rows):
        rec=simulate(row);records.append(rec)
        print(ix,row['n'],bool(rec),flush=True)
        if (ix+1)%12==0:(p/'fresh_primal.gz').write_bytes(gzip.compress(json.dumps(records,separators=(',',':')).encode(),compresslevel=3,mtime=0))
