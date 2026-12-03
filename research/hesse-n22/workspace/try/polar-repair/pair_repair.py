"""Build feasible all-pairs protocols and reserve a small star for exact repair."""
from certgen import *
def gen(key,canonical=False):
    f=getframe(key);n,d=f.shape;S,U,q,H,G=rawdata(f);qq=np.repeat(q,d);D=prep(f)
    E=f[:,:,None]*f[:,None,:].conj();c=np.sum(abs(f)**2,1);Dr=c[:,None,None]*np.eye(d)/d
    pair=list(itertools.combinations(range(n),2))
    (_,W,*_),_=fit(f,D,stages=[(.01/n,70),(.001/n,140),(.0002/n,200)])
    score=(G.reshape(-1,d*d)@W.reshape(n,-1).conj().T).real;M=len(G)
    # Couple columns sharing near ties through several deterministic assignments.
    rng=np.random.default_rng(4013);routes=[S.ravel(),score.argmax(axis=1)]
    for k in range(80):
        jitter=rng.normal(size=(n,d,d))+1j*rng.normal(size=(n,d,d))
        jitter=(jitter+jitter.conj().transpose(0,2,1))/2
        noise=(G.reshape(-1,d*d)@jitter.reshape(n,-1).conj().T).real
        routes.append((score+(.001,.01,.04,.15)[k%4]*noise/n).argmax(1))
    if canonical:routes=[S.ravel()]
    blocks=[]
    for route in routes:
        A=np.zeros((n,d*d));np.add.at(A,route,H*qq[:,None]);blocks.append(A.ravel())
    mass=cp.Variable(len(routes),nonneg=True);weight=cp.Variable(len(pair),nonneg=True);v=cp.Variable()
    polar=cp.reshape(np.array(blocks).T@mass,(n,d*d),order='C')
    if d==3 and not canonical:
        response=cp.Variable((M,n),nonneg=True);lm=cp.Variable(nonneg=True)
        polar=response.T@(H*qq[:,None])
        con=[cp.sum(response,axis=1)==lm,lm+cp.sum(weight)==1]
    else:con=[cp.sum(mass)+cp.sum(weight)==1]
    out=[unpack(polar[i],d) for i in range(n)];Xs=[]
    for k,(i,j) in enumerate(pair):
        X=cp.Variable((d,d),hermitian=True);Xs.append(X);con +=[X>>0,weight[k]*np.eye(d)-X>>0];out[i]+=X;out[j]+=weight[k]*np.eye(d)-X
    con +=[out[i]==Dr[i]+v*(E[i]-Dr[i]) for i in range(n-1)]
    pr=cp.Problem(cp.Maximize(v),con);pr.solve(solver='CLARABEL',max_threads=1)
    # Mix with white noise, whose star decomposition has strictly positive slack.
    factor=.999;vk=int(v.value*factor*SCALE);l=lm.value if d==3 and not canonical else mass.value.clip(0).sum()
    resp=np.zeros((M,n))
    if d==3 and not canonical:
        resp=response.value.clip(0);resp/=np.maximum(1e-30,resp.sum(1)[:,None])
    else:
        for r,w in zip(routes,mass.value.clip(0)/max(l,1e-30)):resp[np.arange(M),r]+=w
    if l<1e-8:resp=np.zeros_like(resp);resp[:,0]=1;l=0
    arr=np.rint(resp*SCALE).astype('int64');arr[np.arange(M),np.argmax(arr,axis=1)]+=SCALE-arr.sum(1)
    edges=[];out=np.zeros_like(E)
    for k,(i,j) in enumerate(pair):
        w=max(0,weight.value[k]*factor)
        if w<1e-9:continue
        e,V=np.linalg.eigh(Xs[k].value*factor);X=(V*np.clip(e,0,w))@V.conj().T+1e-10*np.eye(d);w+=2e-10
        edges.append([i,j,int(np.ceil(w*SCALE)),packc(X)]);out[i]+=X;out[j]+=w*np.eye(d)-X
    lk=int(l*factor*SCALE);v0=vk/SCALE;R=Dr+v0*(E-Dr)-out-lk/SCALE*np.einsum('mi,mjk,m->ijk',resp,G,qq)
    b=int(np.argmax(c));caps=np.linalg.eigvalsh(R)[:,-1];sl=1-lk/SCALE-sum(k[2]/SCALE for k in edges)-sum(cs for j,cs in enumerate(caps) if j!=b)
    print(key,'pairs',v0,'slack',sl,flush=True)
    prefix='canonpair' if canonical else 'pair'
    rec=dict(v=vk,lambda_int=lk,b=b,cap=np.ceil((caps+sl/(2*n))*SCALE).astype('int64').tolist(),edges=edges,resp=[[[int(i),int(r[i])] for i in np.flatnonzero(r)] for r in arr])
    (p/f'{prefix}_{key}.gz').write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
 for key in sys.argv[1:]:gen(key.removeprefix('c@'),key.startswith('c@'))
