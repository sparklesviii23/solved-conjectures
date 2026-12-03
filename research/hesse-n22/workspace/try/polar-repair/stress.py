"""Numerical stress tests; spectra and solver optima are diagnostics."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['VECLIB_MAXIMUM_THREADS']='1'
import numpy as np,cvxpy as cp,itertools,json,sys,time
from pathlib import Path
from scipy.optimize import minimize_scalar
from scipy import sparse
p=Path(__file__).parent;d0=p.parent
def frame(kind,d,n,seed):
    rng=np.random.default_rng(seed)
    if kind in ('hesse','flaghesse','wh'):
        f=np.roll([0,1,-1],0) if kind!='wh' else np.array([0,4,5])
        f=f/np.linalg.norm(f);z=np.exp(2j*np.pi/3)
        arr=np.array([np.roll(f*z**(j*np.arange(3)),k)/np.sqrt(3) for j,k in itertools.product(range(3),repeat=2)])
        if d==4:arr=np.vstack([np.pad(arr,((0,0),(0,1))),[0,0,0,1]])
        return arr
    if kind in ('tet','double','sicsic'):
        f=np.array([[1/np.sqrt(2),0]]+[[1/np.sqrt(6),np.exp(2j*np.pi*j/3)/np.sqrt(3)] for j in range(3)])
        return np.vstack([np.pad(f,((0,0),(0,d-2))),np.pad(f if kind=='sicsic' else np.eye(d-2),((0,0),(2,0)))])
    if kind.startswith('op'):
        rec=json.loads((d0/'operator_refined.json').read_text())[str(d)]['highest'][kind[2:]]['frame'];x=np.array(rec);return np.linalg.qr(x[:,:,0]+1j*x[:,:,1])[0]
    x=rng.normal(size=(n,d))+1j*rng.normal(size=(n,d))
    if seed%3==0:
        x[:d]=np.diag(np.arange(1,d+1)*3)
    if seed%3==1:
        x[:n//2,1:]*=.15
    return np.linalg.qr(x)[0]
def basis(f):
    n,d=f.shape;S=np.array(list(itertools.combinations(range(n),d)));T=f[S].transpose(0,2,1)
    q=abs(np.linalg.det(T))**2;keep=q>1e-17;T=T[keep];S=S[keep];q=q[keep]
    a,_,b=np.linalg.svd(T);U=(a@b).transpose(0,2,1)
    G=(U[:,:,:,None]*U[:,:,None,:].conj()).reshape(-1,d,d)
    return S.ravel(),np.repeat(q,d),G
def canonical(f,D):
    ids,q,G=D;n,d=f.shape;c=np.sum(abs(f)**2,axis=1);E=f[:,:,None]*f[:,None,:].conj()
    L=np.zeros_like(E);np.add.at(L,ids,q[:,None,None]*G)
    def gap(l,v):
        r=np.linalg.eigvalsh(v*E+(1-v)*np.eye(d)*c[:,None,None]/d-l*L)
        # Include positivity on the default remainder (automatically guaranteed by binary budget).
        return min(np.min(r[:,0]),1-l-np.sum(r[:,-1])+np.max(r[:,-1]))
    lo=0;hi=1
    for _ in range(30):
        v=(lo+hi)/2
        res=minimize_scalar(lambda l:-gap(l,v),bounds=(0,1),method='bounded',options={'xatol':1e-9})
        if max(-res.fun,gap(0,v),gap(1,v))>=-1e-11:lo=v
        else:hi=v
    return lo
def pack(G):
    d=G.shape[-1]
    return np.stack([G[...,i,i].real for i in range(d)]+[part(G[...,i,j]) for i,j in itertools.combinations(range(d),2) for part in (np.real,np.imag)],axis=-1)
def unpack(v,d):
    X=[[None]*d for _ in range(d)]
    for i in range(d):X[i][i]=v[i]
    for k,(i,j) in enumerate(itertools.combinations(range(d),2)):
        X[i][j]=v[d+2*k]+1j*v[d+2*k+1];X[j][i]=v[d+2*k]-1j*v[d+2*k+1]
    return cp.bmat(X)
def optimized(f,D,bs,all_binary=False):
    ids,q,G=D;n,d=f.shape
    # Merge repeated columns from symmetric frames, up to diagnostic rounding.
    V=pack(G);keys=np.rint(V*1e10).astype('int64');_,ix,group=np.unique(keys,axis=0,return_index=True,return_inverse=True)
    mass=np.bincount(group,weights=q);V=V[ix]
    E=f[:,:,None]*f[:,None,:].conj();c=E.trace(axis1=1,axis2=2).real
    vv=[];states=[]
    for b in bs:
        R=cp.Variable((len(ix),n),nonneg=True);l=cp.Variable();v=cp.Variable();constraints=[l>=0,l<=1,v<=1,cp.sum(R,axis=1)==l*mass]
        caps=cp.Variable(n,nonneg=True);res=[]
        for i in range(n):
            K=v*E[i]+(1-v)*c[i]*np.eye(d)/d-unpack(V.T@R[:,i],d)
            res.append(K)
            if not all_binary and i!=b:constraints += [K>>0,caps[i]*np.eye(d)-K>>0]
        if not all_binary:constraints += [cp.sum(caps)<=1-l]
        else:
            edges=list(itertools.combinations(range(n),2));weights=cp.Variable(len(edges),nonneg=True);outs=[0]*n
            for k,(i,j) in enumerate(edges):
                X=cp.Variable((d,d),hermitian=True);constraints += [X>>0,weights[k]*np.eye(d)-X>>0];outs[i]+=X;outs[j]+=weights[k]*np.eye(d)-X
            constraints += [cp.sum(weights)==1-l]+[outs[i]==res[i] for i in range(n)]
        pr=cp.Problem(cp.Maximize(v),constraints)
        try:pr.solve(solver='CLARABEL')
        except cp.error.SolverError:pr.solve(solver='SCS',eps=2e-5,max_iters=1500)
        vv.append(float(v.value));states.append(dict(b=b,l=float(l.value),v=float(v.value)))
    return max(vv),states
if __name__=='__main__':
    mode=sys.argv[1];out={}
    if mode=='known':
        tasks=[(k,d,0,0) for k,d in [('hesse',3),('tet',3),('wh',3),('flaghesse',4),('double',4),('sicsic',4)]]
    elif mode=='op':
        tasks=[('op'+k,d,0,0) for d in [3,4] for k in json.loads((d0/'operator_refined.json').read_text())[str(d)]['highest']]
    else:tasks=[('random',d,n,seed) for d in [3,4] for n in range(d+1,d*d+1) for seed in range(3)]
    for k,d,n,seed in tasks:
        f=frame(k,d,n,seed);D=basis(f);a=canonical(f,D)
        bs=(list(range(len(f))) if mode=='op' else {'hesse':[0],'tet':[0,4],'wh':[0],'flaghesse':[0,9],'double':[0,4],'sicsic':[0]}.get(k,[]))
        key=f'{k}-{d}-{n}-{seed}';out[key]=dict(v1=a,n=len(f))
        if bs:
            val,states=optimized(f,D,bs);out[key].update(v2=val,defaults=states)
        print(key,out[key],flush=True)
        (p/f'stress_{mode}.json').write_text(json.dumps(out,indent=1))
