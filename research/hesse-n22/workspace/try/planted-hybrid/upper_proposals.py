from search import *
import cvxpy as cp
def hermpack(A):
    z=packc(A);r,h=z
    def sym(x,y):
        for i in range(len(x)):
            y[i][i]=0
            for j in range(i+1,len(x)):x[j][i]=x[i][j];y[j][i]=-y[i][j]
    if A.ndim==3:
        for x,y in zip(r,h):sym(x,y)
    else:sym(r,h)
    return z
def run(key):
    file=root/(key+'.gz');rec=json.loads(gzip.decompress(file.read_bytes()));f=readframe(key);n,d=f.shape
    E=f[:,:,None]*f[:,None,:].conj();white=np.sum(abs(f)**2,1)[:,None,None]*np.eye(d)/d
    C=[np.linalg.svd(a.conj()[None,:])[2][1:].conj().T for a in f]
    piv=[packc(np.column_stack([a/np.linalg.norm(a),c])) for a,c in zip(f,C)]
    S=np.array(list(itertools.combinations(range(n),d)));T=f[S].transpose(0,2,1);u,e,v=np.linalg.svd(T);U=u@v
    for mode in ('plant','union'):
        r,h=map(np.array,rec[mode]['W']);W=(r+1j*h)/SCALE
        if d==4:
            # Compress the POVM relaxation for each contact. These constraints
            # remain valid for every adapted basis on its entire complement.
            X=[cp.Variable((d,d),hermitian=True) for _ in f];Y=[cp.Variable((d-1,d-1),hermitian=True) for _ in f];cap=cp.Variable()
            cons=[X[-1]==0,sum(cp.real(cp.trace(A@B)) for A,B in zip(X,E-white))==1]
            for i,cc in enumerate(C):
                for A in X:
                    cons.extend([Y[i]-cc.conj().T@A@cc>>0,cap>=cp.real(cp.trace(Y[i])+cp.trace(A@E[i])/np.vdot(f[i],f[i]).real)])
            if mode=='union':
                for i,j in itertools.combinations(range(n),2):
                    Z=cp.Variable((d,d),hermitian=True);cons.extend([Z>>0,Z-X[i]+X[j]>>0,cp.real(cp.trace(Z+X[j]))<=cap])
            obj=cp.Minimize(cap-sum(cp.real(cp.trace(A@B)) for A,B in zip(X,white)))
            for it in range(3 if mode=='union' else 1):
                pr=cp.Problem(obj,cons)
                try:pr.solve(solver='CLARABEL',max_threads=1)
                except cp.error.SolverError:break
                if X[0].value is None:break
                W=np.array([A.value for A in X]);Ys=[A.value for A in Y]
                if mode=='plant':break
                diag=np.einsum('mij,aik,mkj->mja',U.conj(),W,U,optimize=True).real;sc=diag.max(2).sum(1)
                for s in np.argsort(sc)[-5:]:
                    if sc[s]<cap.value+1e-5:break
                    ids=diag[s].argmax(1);cons.append(sum(cp.real(cp.trace(X[i]@np.outer(U[s,:,j],U[s,:,j].conj()))) for j,i in enumerate(ids))<=cap)
            if 'Ys' not in locals():continue
        if np.vdot(W,E-white).real<1e-4:continue
        aux=dict(pivots=piv)
        if d==4:
            out=[]
            for cc,Y0 in zip(C,Ys):
                delta=max(np.linalg.eigvalsh(cc.conj().T@A@cc-Y0)[-1] for A in W)
                out.append(hermpack(Y0+(max(0,delta)+1e-7)*np.eye(d-1)))
            aux['Y']=out
        rec[mode]['W']=hermpack(W)
        if mode=='union':
            aux['pol']=[packc(B) if ev[-1]>1e-8 else None for ev,B in zip(e,U)]
            aux['pairs']=[]
            for i,j in itertools.combinations(range(n),2):
                ev,V=np.linalg.eigh(W[i]-W[j]);aux['pairs'].append(hermpack((V*ev.clip(0))@V.conj().T+1e-8*np.eye(d)))
        rec['aux'+mode]=aux
    dest=root/(key+'.new');dest.write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0));dest.replace(file)
    print(key,flush=True)
if __name__=='__main__':
 for key in sys.argv[1:]:run(key)
