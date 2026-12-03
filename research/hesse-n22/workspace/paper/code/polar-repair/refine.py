"""Generate certificates using smoothing for screening and a restricted-response SDP."""
from certgen import *
def go(key):
    path=p/f'cert_{key}.gz';f=getframe(key);n,d=f.shape
    S,U,q,H,G=rawdata(f);D=prep(f);M=len(H);ids=S.ravel();qq=np.repeat(q,d)
    E=f[:,:,None]*f[:,None,:].conj();c=np.sum(abs(f)**2,1);white=c[:,None,None]*np.eye(d)/d
    blob=json.loads(gzip.decompress(path.read_bytes())) if path.exists() else dict(name=key,scale=SCALE,frame=packc(f),S=S.tolist(),U=packc(U),q=np.rint(q*SCALE).astype('int64').tolist(),cases={})
    defaults=[0] if key in ('wh','sicsic') else [0,4] if key=='double' else list(range(n))
    start=None
    for mode in ('canonical','optimized'):
        canon=mode=='canonical';previous=blob['cases'].get(mode,{})
        scored=[];ups=[];proposals={}
        for b in defaults:
            (val,W,l,probs),_=fit(f,D,b,canonical=canon,stages=[(.006/n,70),(.001/n,120),(.00015/n,140)])
            W=W-W[b]
            Z=[]
            for A in W:
                e,u=np.linalg.eigh(A);Z.append((u*np.maximum(e,0))@u.conj().T+1e-9*np.eye(d))
            ups.append(dict(b=b,W=packc(W),Z=packc(np.array(Z))));scored.append(val)
            proposals[b]=W
        best=previous.get('lower',dict(v=-1))
        for b in sorted(defaults,key=lambda b:-scored[defaults.index(b)])[:(len(defaults) if len(defaults)<=2 else 3)]:
            W=proposals[b]
            scores=(G.reshape(-1,d*d)@W.reshape(n,-1).conj().T).real
            if canon:allowed=[{int(i)} for i in ids]
            else:allowed=[set(np.flatnonzero(v>=v.max()-.0015/n)) for v in scores]
            for it in range(4):
                base=np.array([min(a) for a in allowed]);pairs=[(j,k) for j,a in enumerate(allowed) for k in a if k!=base[j]]
                v=cp.Variable();lam=cp.Variable();cap=cp.Variable(n,nonneg=True);con=[lam>=0,v>=0,cp.sum(cap)<=1-lam];L0=np.zeros((n,d*d));np.add.at(L0,base,H*qq[:,None]);out=lam*L0
                if pairs:
                    fr,to=np.array(pairs).T;kk=len(fr);x=cp.Variable(kk,nonneg=True)
                    group,ind=np.unique(fr,return_inverse=True)
                    con+=[sparse.coo_matrix((np.ones(kk),(ind,np.arange(kk))),shape=(len(group),kk))@x<=lam]
                    ix=np.arange(d*d);rr=lambda a:(a[:,None]*d*d+ix).ravel();data=(H[fr]*qq[fr,None]).ravel()
                    B=sparse.coo_matrix((np.r_[data,-data],(np.r_[rr(to),rr(base[fr])],np.tile(np.repeat(np.arange(kk),d*d),2))),shape=(n*d*d,kk))
                    out+=cp.reshape(B@x,(n,d*d),order='C')
                cons={}
                for i in range(n):
                    if i!=b:
                        A=white[i]+v*(E[i]-white[i])-unpack(out[i],d);y=A>>0;z=cap[i]*np.eye(d)-A>>0;con +=[y,z];cons[i]=(y,z)
                pr=cp.Problem(cp.Maximize(v),con)
                try:pr.solve(solver='CLARABEL',max_threads=1)
                except cp.error.SolverError:break
                if v.value is None:break
                prr=np.zeros((M,n));prr[np.arange(M),base]=1
                if pairs and lam.value>1e-10:
                    vals=x.value/lam.value;np.add.at(prr,(fr,to),vals);np.add.at(prr,(fr,base[fr]),-vals)
                prr=np.maximum(prr,0);prr/=prr.sum(1)[:,None]
                vk=int(v.value*.9994*SCALE);lk=max(0,int(lam.value*.9994*SCALE))
                ll=np.einsum('mi,mjk,m->ijk',prr,G,qq)
                ev=np.linalg.eigvalsh(white+vk/SCALE*(E-white)-lk/SCALE*ll);mask=np.arange(n)!=b;sl=1-lk/SCALE-ev[mask,-1].sum()
                if vk>best['v'] and sl>0 and ev[mask,0].min()>0:
                    best=dict(v=vk,lambda_int=lk,b=b,cap=np.ceil((ev[:,-1]+sl/(2*n))*SCALE).astype('int64').tolist())
                    if not canon:
                        r=np.rint(prr*SCALE).astype('int64');r[np.arange(M),np.argmax(r,axis=1)]+=SCALE-r.sum(1);best['resp']=[[[int(i),int(vv[i])] for i in np.flatnonzero(vv)] for vv in r]
                W=np.zeros((n,d,d),complex)
                for i,(y,z) in cons.items():W[i]=z.dual_value-y.dual_value
                W=(W+W.conj().transpose(0,2,1))/2;slope=np.vdot(W,E-white).real
                if slope<=1e-10:break
                W/=slope;scores=(G.reshape(-1,d*d)@W.reshape(n,-1).conj().T).real
                top=qq@(scores[np.arange(M),ids] if canon else scores.max(1))
                val=max(top,np.maximum(np.linalg.eigvalsh(W),0).sum(1).max())-np.vdot(W,white).real
                h=defaults.index(b)
                if val<scored[h]:
                    scored[h]=val;Z=[]
                    for A in W:
                        e,u=np.linalg.eigh(A);Z.append((u*np.maximum(e,0))@u.conj().T+1e-8*np.eye(d))
                    ups[h]=dict(b=b,W=packc(W),Z=packc(np.array(Z)))
                if canon or val<v.value+.00003:break
                for j,k in enumerate(np.argmax(scores,axis=1)):allowed[j].add(int(k))
        if best['v']<0:
            # Trivial protocol is feasible.
            best=dict(v=0,lambda_int=0,b=int(np.argmax(c)),cap=np.ceil((c/d+max(c)/(2*n*d))*SCALE).astype('int64').tolist())
            if not canon:best['resp']=[[[0,SCALE]]]*M
        print(key,mode,best['v']/SCALE,max(scored),flush=True)
        blob['cases'][mode]=dict(lower=best,upper=ups,diagnostic=[best['v']/SCALE,max(scored)])
    path.write_bytes(gzip.compress(json.dumps(blob,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
 for k in sys.argv[1:]:go(k)
