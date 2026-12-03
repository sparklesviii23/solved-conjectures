"""Column generation over labeled bases. Floating-point output only proposes certificates."""
import os,sys
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['VECLIB_MAXIMUM_THREADS']='1'
sys.dont_write_bytecode=True
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'polar-repair'))
from certgen import getframe,packc,frame,SCALE,pack,np,itertools,json,gzip
from scipy import sparse
import highspy
def readframe(key):
    if key=='hesse':return frame('hesse',3,0,0)
    if key.startswith('walk'):return np.load(root/(key+'.npy'))
    return getframe(key)
def unpack(x,d):
    W=np.zeros((len(x),d,d),complex)
    for k in range(d):W[:,k,k]=x[:,k]
    for t,(i,j) in enumerate(itertools.combinations(range(d),2)):
        W[:,i,j]=(x[:,d+2*t]+1j*x[:,d+2*t+1])/2;W[:,j,i]=W[:,i,j].conj()
    return W
def pools(f):
    n,d=f.shape;rows=f/np.linalg.norm(f,axis=1)[:,None];out=[];types=[]
    def add(U,meta):out.extend(U);types.extend(meta)
    def polar(T):
        u,e,v=np.linalg.svd(T);return u@v,e[:,-1]>1e-6
    for i,a in enumerate(rows):
        _,_,V=np.linalg.svd(a.conj()[None,:]);C=V[1:].conj().T
        choices=np.array(list(itertools.combinations([j for j in range(n) if j!=i],d-1)))
        T=(f[choices]@C.conj()).transpose(0,2,1)
        U,ok=polar(T);U=C@U[ok];B=np.concatenate([np.broadcast_to(a[None,:,None],(len(U),d,1)),U],axis=2)
        add(B,[['p',i]]*len(B))
        if d==4:
            # Recursively plant a projected contact; use a polar pair on its plane.
            for j in range(n):
                r=rows[j]-a*np.vdot(a,rows[j]);l=np.linalg.norm(r)
                if l<1e-8:continue
                r/=l;_,_,V=np.linalg.svd(np.array([a.conj(),r.conj()]));C2=V[2:].conj().T
                pairs=np.array(list(itertools.combinations([k for k in range(n) if k not in [i,j]],2)))
                U,ok=polar((f[pairs]@C2.conj()).transpose(0,2,1));U=C2@U[ok]
                add(np.concatenate([np.broadcast_to(np.column_stack((a,r)),(len(U),d,2)),U],axis=2),[['p',i]]*len(U))
    nplant=len(out);S=np.array(list(itertools.combinations(range(n),d)));U,ok=polar(f[S].transpose(0,2,1))
    add(U[ok],[['v',s.tolist()] for s in S[ok]])
    return np.array(out),types,nplant

def solve(f,iterations=25,screen=False):
    n,d=f.shape
    B,meta,np0=pools(f);E=f[:,:,None]*f[:,None,:].conj();white=np.sum(abs(f)**2,axis=1)[:,None,None]*np.eye(d)/d
    G=pack(B.transpose(0,2,1)[:,:,:,None]*B.transpose(0,2,1)[:,:,None,:].conj())
    comps=[np.linalg.svd(a.conj()[None,:])[2][1:].conj().T for a in f]
    vdir=pack(E-white)[:-1].ravel();rhs=np.r_[pack(white)[:-1].ravel(),1]
    h=highspy.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('threads',1);h.addRows(len(rhs),rhs,rhs,0,[],[],[])
    objs=[];records=[];seen=set()
    def cols(M,c,ub):
        A=sparse.csc_matrix(M);h.addCols(len(c),c,np.zeros(len(c)),ub,A.nnz,A.indptr,A.indices,A.data)
    cols(np.r_[-vdir,0][:,None],[-1],[1.]);cols(np.column_stack([np.eye(len(rhs)),-np.eye(len(rhs))]),[8.]*2*len(rhs),[100.]*2*len(rhs))
    start=h.getNumCol()
    def append(U,route,m):
        route=tuple(map(int,route));v=U.T;P=pack(v[:,:,None]*v[:,None,:].conj());effects=np.zeros((n,d*d));np.add.at(effects,list(route),P)
        a=np.r_[effects[:-1].ravel(),1];key=np.round(a,8).tobytes()
        if key in seen:return
        seen.add(key);objs.append(a);records.append((m,route,U))
    for i in range(n):append(B[0],[i]*d,meta[0])
    result={}
    for mode in ('plant','union'):
        best=None;upper=1.
        for it in range(iterations+1):
            if objs:
                cols(np.array(objs).T,[0.]*len(objs),[1e10]*len(objs));objs.clear()
            h.run();sol=h.getSolution();x=np.array(sol.col_value);y=np.array(sol.row_dual)
            if not sol.dual_valid:raise RuntimeError(h.getModelStatus())
            W=unpack(np.vstack([y[:-1].reshape(n-1,d*d),np.zeros(d*d)]),d);bound=-y[-1]
            valid=np.sum(abs(x[1:start]))<1e-8
            if valid:
                ids=np.flatnonzero(x[start:]>1e-12)
                best=(x[0],[(records[k],x[start+k]) for k in ids])
            extra=[];L=np0 if mode=='plant' else len(B);s=G[:L].reshape(-1,d*d)@np.vstack([y[:-1].reshape(n-1,d*d),np.zeros(d*d)]).T
            s=s.reshape(L,d,n);labels=s.argmax(2);sc=s.max(2).sum(1)
            sel=np.argpartition(sc,-min(96,L))[-min(96,L):]
            for j in sel:
                if sc[j]>bound+1e-8:append(B[j],labels[j],meta[j])
            hs=sc.max();plantroof=0
            # Continuous qutrit oracle. In four dimensions this step supplies
            # a rigorous relaxation using a common PSD majorant on each triple.
            for i,C in enumerate(comps):
                a=f[i]/np.linalg.norm(f[i]);pivot=(a.conj()@W@a).real;idx=pivot.argmax();Z=C.conj().T@W@C
                if d==3:
                    ev,U=np.linalg.eigh(Z[:,None]-Z[None,:]);vals=np.trace(Z,axis1=1,axis2=2).real[None,:]+ev[:,:,-1]+pivot[idx];plantroof=max(plantroof,vals.max())
                    for j,k in zip(*np.where(vals>=max(bound+1e-8,vals.max()-.002))):
                        V=C@U[j,k];append(np.column_stack([a,V[:,1],V[:,0]]),[idx,j,k],['p',i])
                else:
                    plantroof=max(plantroof,pivot[idx]+3*np.linalg.eigvalsh(Z)[:,-1].max())
                    # Adapt all three free columns by exact pair rotations.
                    rng=np.random.default_rng(5401+i*121+it)
                    random=rng.normal(size=(22,3,3))+1j*rng.normal(size=(22,3,3))
                    V=np.linalg.qr(random)[0]
                    for sweep in range(5):
                        for j,k in ((0,1),(0,2),(1,2)):
                            pair=V[:,:,[j,k]]
                            diag=np.einsum('mic,aij,mjc->mca',pair.conj(),Z,pair,optimize=True).real
                            labels2=diag.argmax(2)
                            diff=Z[labels2[:,0]]-Z[labels2[:,1]]
                            _,rot=np.linalg.eigh(pair.conj().transpose(0,2,1)@diff@pair)
                            V[:,:,[j,k]]=pair@rot[:,:,::-1]
                    ds=np.einsum('mic,aij,mjc->mca',V.conj(),Z,V,optimize=True).real
                    scores=pivot[idx]+ds.max(2).sum(1)
                    for j in np.argsort(scores)[-4:]:
                        if scores[j]>bound+1e-8:append(np.column_stack([a,C@V[j]]),[idx,*ds[j].argmax(1)],['p',i])
            if mode=='union':
                ev,U=np.linalg.eigh(W[:,None]-W[None,:]);vals=np.trace(W,axis1=1,axis2=2).real[None,:]+np.maximum(ev,0).sum(2)
                for j,k in zip(*np.where(vals>=max(bound+1e-8,vals.max()-.001))):
                    append(U[j,k],np.where(ev[j,k]>0,j,k),['b'])
                hs=max(hs,vals.max())
            hs=max(plantroof,hs)
            slope=np.vdot(W,E-white).real
            if slope>1e-5:
                ub=(hs-np.vdot(W,white).real)/slope
                if ub<upper:upper=ub;dual=W.copy()
            if not objs:break
        if best is None:best=(0.,[])
        result[mode]=(best,dual if upper<1 else np.zeros_like(W),upper)
    return result

def save(key,it):
    f=readframe(key);rec=dict(name=key,scale=SCALE,frame=packc(f));s=solve(f,it)
    for mode,((v,rr),W,up) in s.items():
        rec[mode]=dict(v=int(v*SCALE),W=packc(W),mix=[[m,r,packc(U),int(x*SCALE)] for (m,r,U),x in rr])
    file=root/(key+'.gz')
    if file.exists():
        old=json.loads(gzip.decompress(file.read_bytes()))
        for mode in ('plant','union'):
            if old[mode]['v']>rec[mode]['v']:
                rec[mode]['v']=old[mode]['v'];rec[mode]['mix']=old[mode]['mix']
            if 'aux'+mode in old:
                rec[mode]['W']=old[mode]['W'];rec['aux'+mode]=old['aux'+mode]
    (root/(key+'.gz')).write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0))
    print(key,[(t,round(k[0][0],6),round(k[2],6)) for t,k in s.items()],flush=True)
if __name__=='__main__':
    for key in sys.argv[2:]:save(key,int(sys.argv[1]))
