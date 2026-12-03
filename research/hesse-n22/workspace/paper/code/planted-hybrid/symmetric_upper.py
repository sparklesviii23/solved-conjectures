from upper_proposals import *
from symmetry import patterns
def run(key):
 file=root/(key+'.gz');rec=json.loads(gzip.decompress(file.read_bytes()));f=readframe(key);n,d=f.shape
 E=f[:,:,None]*f[:,None,:].conj();t=np.sum(abs(f)**2,axis=1);P=E/t[:,None,None];Dr=t[:,None,None]*np.eye(d)/d
 k=3 if key in ('flaghesse','hesse') else 2;m=9 if k==3 else 4;Q=np.diag([1]*k+[0]*(d-k));F=np.eye(d)-Q
 reps=patterns(key,n,d);a,b,c,s=[cp.Variable() for _ in range(4)]
 if key=='sicsic':X=[a*A+b*(Q if j<m else F) for j,A in enumerate(P)]
 else:X=[a*A+b*Q+c*F if j<m else s*(2*A-F) if d-k==2 else np.zeros((d,d)) for j,A in enumerate(P)]
 cap=cp.Variable();con=[sum(cp.real(cp.trace(W@D)) for D,W in zip(E-Dr,X))==1,a>=0];offset=sum(cp.real(cp.trace(W@D)) for D,W in zip(Dr,X))
 C=[np.linalg.svd(r.conj()[None,:])[2][1:].conj().T for r in f];piv=[packc(np.column_stack([r/np.linalg.norm(r),cc])) for r,cc in zip(f,C)]
 save={}
 for i,ss in reps.items():
    Z=[C[i].conj().T@W@C[i] for W in X];point=cp.Variable()
    for W in X:con.append(cp.real(cp.trace(P[i]@W))<=point)
    for pat in ss:
        Y=cp.Variable((d-1,d-1),hermitian=True);tt=cp.Variable(d-1)
        con+=[Y+tt[p]*np.eye(d-1)-Z[j]>>0 for p,j in enumerate(pat)]+[point+cp.sum(tt)+cp.real(cp.trace(Y))<=cap,cp.sum(tt)==0]
        save[i,pat]=(Y,tt)
 subsets=np.array(list(itertools.combinations(range(n),d)));u,e,v=np.linalg.svd(f[subsets].transpose(0,2,1));U=u@v
 for mode in ('plant','union'):
    if mode=='union':
        from symmetry import group
        G=group(key)
        keys=set(min(tuple(sorted(g[j] for j in ix)) for g in G) for ix,ev in zip(subsets,e) if ev[-1]>1e-8)
        lookup=dict(zip(map(tuple,subsets),U))
        for ix in keys:
            B=lookup[ix];terms=cp.Variable(d)
            con+=[sum(terms)<=cap]
            for l in range(d):
                for W in X:con.append(cp.real(cp.trace(W@np.outer(B[:,l],B[:,l].conj())))<=terms[l])
        pairs=set(min(tuple(sorted((g[i],g[j]))) for g in G) for i,j in itertools.combinations(range(n),2))
        for i,j in pairs:
            Z=cp.Variable((d,d),hermitian=True);con.extend([Z>>0,Z-X[i]+X[j]>>0,cp.real(cp.trace(Z+X[j]))<=cap])
    pr=cp.Problem(cp.Minimize(cap-offset),con)
    try:pr.solve(solver='CLARABEL',max_threads=1)
    except cp.error.SolverError:pr.solve(solver='SCS',eps=1e-7,max_iters=18000)
    nums=[float(w.value) if w.value is not None else 0. for w in (a,b,c,s)]
    W=np.array([A.value if hasattr(A,'value') else A for A in X]);aux=dict(pivots=piv,coeff=[round(x*SCALE) for x in nums],pattern={})
    for i,ss in reps.items():
        z=[]
        for pat in ss:
            Y,tt=save[i,pat];B=Y.value
            err=max(np.linalg.eigvalsh(C[i].conj().T@W[j]@C[i]-tt.value[l]*np.eye(d-1)-B)[-1] for l,j in enumerate(pat))
            z.append([hermpack(B+(max(0,err)+1e-7)*np.eye(d-1)),np.rint(tt.value*SCALE).astype('int64').tolist()])
        aux['pattern'][str(i)]=z
    if mode=='union':
        aux['pol']=[packc(B) if ev[-1]>1e-8 else None for B,ev in zip(U,e)]
        aux['pairs']=[]
        for i,j in itertools.combinations(range(n),2):
            ev,V=np.linalg.eigh(W[i]-W[j]);aux['pairs'].append(hermpack((V*ev.clip(0))@V.conj().T+1e-8*np.eye(d)))
    rec[mode]['W']=hermpack(W);rec['aux'+mode]=aux
    print(key,mode,pr.value,flush=True)
 file.write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
 for key in sys.argv[1:]:run(key)
