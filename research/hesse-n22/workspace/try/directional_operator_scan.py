"""Finite diagnostic for conditional error operators; NumPy only."""
import numpy as np
from itertools import combinations
from pathlib import Path
import json
rng=np.random.default_rng(20261130)
def weights(c,d):
    v,l={3:(.757,.659),4:(.723,.744)}[d]
    T=np.sqrt((1+(d-1)*v)/((d-1)*(1-v)))
    return np.sqrt(1e-5+(1-l*c)*np.maximum(0,T-1/np.sqrt((d-1)*np.maximum(1e-15,1-c)))**2)
def eval_frame(F,d):
    c=(abs(F)**2).sum(1);V=F/np.sqrt(c[:,None])
    proj=V[:,:,None]*V.conj()[:,None,:];I=np.eye(d);n=len(c)
    ids=np.array(list(combinations(range(n),d)));T=V[ids].transpose(0,2,1)
    p=abs(np.linalg.det(F[ids]))**2
    def measure(E):
        B=np.zeros((n,d,d),complex)
        for j in range(d):np.add.at(B,ids[:,j],p[:,None,None]*E[:,j])
        K=(I-proj)@B@(I-proj)/c[:,None,None]
        lam,U=np.linalg.eigh(K);a=int(lam[:,-1].argmax());e=U[a,:,-1]
        x=abs(V.conj()@V[a])**2;y=abs(V.conj()@e)**2
        return [float(lam[a,-1]),float(c[a]),float(c@(x*y)),a],U[:,:,-1]
    out=[]
    w=weights(c,d)
    for ww in [np.ones(n),w]:
        L,_,R=np.linalg.svd(T*ww[ids][:,None,:]);cols=(L@R).transpose(0,2,1)
        row,axis=measure(cols[:,:,:,None]*cols.conj()[:,:,None,:]);out.append(row)
    if d==3:
        R=I-proj-axis[:,:,None]*axis.conj()[:,None,:]
        M=((proj+R/8)*(w*w)[:,None,None])[ids]
        lam,U=np.linalg.eigh(M.sum(1));inv=(U*(1/np.sqrt(np.maximum(1e-16,lam)))[:,None,:])@U.conj().transpose(0,2,1)
        X=inv[:,None]@M@inv[:,None];tr=X.trace(axis1=2,axis2=3).real
        kept=X/np.maximum(1,tr)[:,:,None,None];D=np.maximum(0,1-tr)
        X=kept+(X-kept).sum(1)[:,None]*(D/np.maximum(1e-16,D.sum(1))[:,None])[:,:,None,None]
        out.append(measure(X)[0])
    return out
if __name__=='__main__':
    result={}
    for d in (3,4):
        best={};tot=0
        for n in range(d+1,d*d+1):
            for _ in range(12):
                X=rng.normal(size=(n,d))+1j*rng.normal(size=(n,d))
                X*=np.exp(rng.uniform(-2,2,size=n))[:,None]
                F=np.linalg.qr(X)[0];tot+=1
                for name,a in zip(['ordinary','weighted','repaired_pgm'],eval_frame(F,d)):
                    if name not in best or a[0]>best[name]['stats'][0]:
                        best[name]=dict(stats=a,frame=np.stack((F.real,F.imag),axis=-1).tolist())
        result[d]=dict(count=tot,highest=best)
        print(d,{k:r['stats'] for k,r in best.items()},flush=True)
    refine_rng=np.random.default_rng(78412)
    for d,sample in result.items():
        sample['refined']={}
        for mode,(name,entry) in enumerate(sample['highest'].items()):
            raw=np.array(entry['frame']);F=raw[:,:,0]+1j*raw[:,:,1];best=entry['stats']
            for step in range(240):
                a,b=refine_rng.choice(len(F),2,replace=False)
                angle=refine_rng.normal(0,.20*(1-step/250)+.005)
                phase=np.exp(2j*np.pi*refine_rng.random());G=F.copy()
                G[a]=np.cos(angle)*F[a]+phase*np.sin(angle)*F[b]
                G[b]=-phase.conj()*np.sin(angle)*F[a]+np.cos(angle)*F[b]
                stats=eval_frame(G,d)[mode]
                if stats[0]>best[0]:F=G;best=stats
            sample['refined'][name]=dict(frame=np.stack((F.real,F.imag),axis=-1).tolist(),stats=best)
    import sys
    with Path(sys.argv[1]).open('x') as f:json.dump(result,f,separators=(',',':'))
