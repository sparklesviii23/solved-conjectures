"""Sparse column generation for lower/upper proposals, independently checked by frame_replay."""
from dual_search import *
import gzip
from collections import defaultdict
SCALE=10**12
def packc(A):return [np.rint(z*SCALE).astype(np.int64).tolist() for z in [A.real,A.imag]]
def enc(A):return [np.rint(z*SCALE).astype(np.int64) for z in [A.real,A.imag]]
def getframe(name):
    if name.startswith('axial'):
        _,dd,cc=name.split('-');d=int(dd);c=int(cc)/(10000 if len(cc)==4 else 1000)
        ff=np.array([[np.sqrt(c),0]]+[[np.sqrt((1-c)/3),np.exp(2j*np.pi*j/3)/np.sqrt(3)] for j in range(3)])
        return np.vstack([np.pad(ff,((0,0),(0,d-2))),np.eye(d)[2:]])
    if name.startswith('minframe'):
        x=np.array(json.loads((p/f'{name}.json').read_text()));return x[:,:,0]+1j*x[:,:,1]
    if name.startswith('fourier'):
        _,dd,cc=name.split('-');d=int(dd);c=int(cc)/1000;m={3:7,4:13}[d];ep=1e-30
        f=[np.eye(d)[0]*np.sqrt(c)]+[np.eye(d)[i]*np.sqrt(1-ep) for i in range(2,d)]
        amplitudes=np.sqrt([1-c,1]+[ep]*(d-2))/np.sqrt(m)
        return np.array(f+[amplitudes*np.exp(2j*np.pi*j*np.array([0,1,3,9][:d])/m) for j in range(m)])
    if name.startswith('random'):
        _,d,n,s=name.split('-');return frame('random',int(d),int(n),int(s))
    if name.startswith('adv'):
        x=np.array(json.loads((p/'adversaries.json').read_text())[name[-1]]['frame']);return x[:,:,0]+1j*x[:,:,1]
    if name.startswith('op'):
        k=name[:-1];d=int(name[-1]);x=np.array(json.loads((d0/'operator_refined.json').read_text())[str(d)]['highest'][k[2:]]['frame'])
        f=x[:,:,0]+1j*x[:,:,1];ev,U=np.linalg.eigh(f.conj().T@f);return f@(U*(ev**-.5))@U.conj().T
    if name in ('tet','flaghesse'):return frame(name,3 if name=='tet' else 4,0,0)
    if name=='wh':return frame('wh',3,0,0)
    if name=='double':return frame('double',4,0,0)
    if name=='sicsic':return frame('sicsic',4,0,0)
    raise ValueError(name)
def rawdata(f):
    n,d=f.shape;S=np.array(list(itertools.combinations(range(n),d)));T=f[S].transpose(0,2,1);q=abs(np.linalg.det(T))**2
    keep=q>5e-19;S=S[keep];T=T[keep];q=q[keep]
    u,e,w=np.linalg.svd(T);U=u@w;m,R=U.shape[:2]
    V=U.transpose(0,2,1).reshape(-1,d);G=V[:,:,None]*V[:,None,:].conj()
    return S,U,q,pack(G),G
def run(name):
    f=getframe(name);n,d=f.shape;sets,U,q,H,GG=rawdata(f);ids=sets.ravel();qq=np.repeat(q,d);D=prep(f)
    E=f[:,:,None]*f[:,None,:].conj();c=np.sum(abs(f)**2,axis=1);Dr=c[:,None,None]*np.eye(d)/d
    blob=dict(name=name,scale=SCALE,frame=packc(f),S=sets.tolist(),U=packc(U),q=np.rint(q*SCALE).astype('int64').tolist(),cases={})
    defaults=[0] if name in ['wh','sicsic'] else ([0,4] if name=='double' else list(range(n)))
    if name.startswith('axial'):defaults=[0,1]+list(range(4,n))
    if name.startswith('fourier'):defaults=list(range(d))
    for variant in ['canonical','optimized']:
        bestlo=-1;overallhi=0;ups=[]
        for b in defaults:
            (_,Wfit,*_),_=fit(f,D,b,canonical=variant=='canonical',stages=[(.02/n,60),(.003/n,80),(.0004/n,120)])
            if variant=='canonical':allowed=[{int(i)} for i in ids]
            else:
                W=Wfit
                score=(GG.reshape(-1,d*d)@W.reshape(n,-1).conj().T).real
                allowed=[set(np.flatnonzero(row>=row.max()-.002/n)) for row in score]
            for it in range(10):
                base=np.array([min(a) for a in allowed]);M=len(base)
                fr=[];to=[]
                for j,a in enumerate(allowed):
                    for k in a:
                        if k!=base[j]:fr.append(j);to.append(k)
                fr=np.array(fr,dtype=int);to=np.array(to,dtype=int);K=len(fr)
                v=cp.Variable();lam=cp.Variable();caps=cp.Variable(n,nonneg=True)
                L0=np.zeros((n,d*d));np.add.at(L0,base,H*qq[:,None]);cons=[lam>=0,lam<=1,cp.sum(caps)<=1-lam,v<=1]
                if K:
                    choice=cp.Variable(K,nonneg=True)
                    groups,ind=np.unique(fr,return_inverse=True);M0=sparse.coo_matrix((np.ones(K),(ind,np.arange(K))),shape=(len(groups),K))
                    cons.append(M0@choice<=lam)
                    kk=np.arange(K)[:,None];ix=np.arange(d*d)
                    dest=to[:,None]*d*d+ix;src=base[fr,None]*d*d+ix
                    data=H[fr]*qq[fr,None]
                    mat=sparse.coo_matrix((np.r_[data.ravel(),-data.ravel()],(np.r_[dest.ravel(),src.ravel()],np.tile(np.broadcast_to(kk,dest.shape).ravel(),2))),shape=(n*d*d,K)).tocsc()
                    total=cp.reshape(mat@choice,(n,d*d),order='C')+lam*L0
                else:total=lam*L0
                cones={}
                for i in range(n):
                    if i==b:continue
                    rem=Dr[i]+v*(E[i]-Dr[i])-unpack(total[i],d)
                    y=rem>>0;z=caps[i]*np.eye(d)-rem>>0;cons += [y,z];cones[i]=(y,z)
                pr=cp.Problem(cp.Maximize(v),cons)
                try:pr.solve(solver='CLARABEL',max_threads=1,tol_gap_abs=5e-9,tol_feas=5e-9)
                except cp.error.SolverError:pr.solve(solver='SCS',eps=1e-6,max_iters=3500)
                if v.value is None:raise RuntimeError(pr.status)
                W=np.zeros((n,d,d),complex)
                for i,(y,z) in cones.items():W[i]=z.dual_value-y.dual_value
                W=(W+W.conj().transpose(0,2,1))/2
                slope=(W.conj()*(E-Dr)).sum().real
                if slope<=0:W=Wfit-Wfit[b];slope=(W.conj()*(E-Dr)).sum().real
                assert slope>0
                W/=slope
                score=(GG.reshape(-1,d*d)@W.reshape(n,-1).conj().T).real
                wp=np.maximum(np.linalg.eigvalsh(W),0).sum(1).max()
                hp=qq@(score[np.arange(len(ids)),ids] if variant=='canonical' else score.max(axis=1))
                ub=max(wp,hp)-(Dr*W.conj()).sum().real
                if variant=='canonical' or ub-v.value<.00012 or it==9:break
                for j,k in enumerate(np.argmax(score,axis=1)):allowed[j].add(int(k))
            R=np.zeros((M,n));R[np.arange(M),base]=1
            if K and lam.value>1e-8:
                z=np.maximum(0,choice.value/lam.value)
                np.add.at(R,(fr,to),z);np.add.at(R,(fr,base[fr]),-z)
            R=np.maximum(R,0);R/=R.sum(axis=1)[:,None]
            ll=np.einsum('mi,mjk,m->ijk',R,GG,qq)
            def gate(t):
                v0=t*v.value;l0=t*lam.value
                Z=Dr+v0*(E-Dr)-l0*ll
                e=np.linalg.eigvalsh(Z);keep=np.arange(n)!=b
                return np.min(e[keep,0])>2e-9 and np.sum(e[keep,-1])<1-l0-2e-9
            lo=0.;hi=.999999
            for _ in range(30):
                t=(lo+hi)/2
                if gate(t):lo=t
                else:hi=t
            # Allow room for the rigorous polar error and rare labels.
            t=lo*.9996;lower=t*v.value
            if lower>bestlo:
                bestlo=lower;lk=int(t*lam.value*SCALE);vk=int(lower*SCALE)
                rr=np.rint(R*SCALE).astype(np.int64);rr[np.arange(M),np.argmax(rr,axis=1)]+=SCALE-rr.sum(axis=1)
                bounds=np.linalg.eigvalsh(Dr+vk/SCALE*(E-Dr)-lk/SCALE*ll)[:,-1]
                margin=(1-lk/SCALE-bounds[np.arange(n)!=b].sum())/(2*n)
                lowerdata=dict(b=b,lambda_int=lk,v=vk,cap=np.ceil((bounds+max(1e-10,margin))*SCALE).astype(np.int64).tolist())
                if variant!='canonical':lowerdata['resp']=[[[int(i),int(row[i])] for i in np.flatnonzero(row)] for row in rr]
            Wfit=Wfit-Wfit[b]
            vv=(GG.reshape(-1,d*d)@Wfit.reshape(n,-1).conj().T).real
            hf=qq@(vv[np.arange(len(ids)),ids] if variant=='canonical' else vv.max(axis=1))
            uf=max(hf,np.maximum(np.linalg.eigvalsh(Wfit),0).sum(1).max())-(Dr*Wfit.conj()).sum().real
            if uf<ub:W=Wfit;ub=uf
            upmat=[]
            for A in W:
                e,P=np.linalg.eigh(A);upmat.append((P*np.maximum(e,0))@P.conj().T+1e-8*np.eye(d))
            ups.append(dict(b=b,W=packc(W),Z=packc(np.array(upmat))))
            overallhi=max(overallhi,ub)
        blob['cases'][variant]=dict(lower=lowerdata,upper=ups,diagnostic=[float(bestlo),float(overallhi)])
        print(name,variant,bestlo,overallhi,flush=True)
    output=p/f'cert_{name}.gz';output.write_bytes(gzip.compress(json.dumps(blob,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
    for name in sys.argv[1:]:run(name)
