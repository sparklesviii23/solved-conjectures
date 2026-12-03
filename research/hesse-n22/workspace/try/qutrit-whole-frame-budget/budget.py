"""Whole-frame G2 volume loss; normalized PSD cost attack restricted to s_max/S <= 10/3."""
import argparse,itertools,json
from pathlib import Path
import numpy as np
import torch as T
from torch import linalg as L
T.set_default_dtype(T.float64)
eps=[0,1e-6,1e-5,1e-4,5e-4,.001,.002,.005,.01,.02]
def tr(a):return a.diagonal(dim1=-1,dim2=-2).sum(-1).real
def star(a):return a.mH
def proj(a):return a.unsqueeze(-1)@a.conj().unsqueeze(-2)
def geometry(c,r):
    n=len(c[0]); ix=T.tensor(list(itertools.combinations(range(n),3)),device=c.device)
    X=r[:,ix].transpose(-1,-2); u,sv,v=L.svd(X,full_matrices=False)
    m=c[:,ix].prod(-1)*sv.prod(-1).square()
    assert (m.sum(-1)-1).abs().max()<1e-8
    return ix,u@v,m
def loss(y,ix,W,r):
    t=y[:,ix]
    z=W.mH[:,:,None]@t@W[:,:,None]
    a=z.diagonal(dim1=-2,dim2=-1).real
    polar=sum(a[:,:,i,i] for i in range(3))
    best=polar
    Q=T.eye(3,device=y.device)-proj(r)
    for k in range(3):
        i,j=(k+1)%3,(k+2)%3
        diff=z[:,:,i]-z[:,:,j]
        gap=((diff[:,:,i,i].real-diff[:,:,j,j].real)**2+4*diff[:,:,i,j].abs()**2).sqrt()
        giv=a[:,:,k,k]+(a[:,:,i,i]+a[:,:,i,j]+a[:,:,j,i]+a[:,:,j,j]-gap)/2
        q=Q[:,ix[:,k]]; b=q@t[:,:,i]@q; d=q@t[:,:,j]@q; delta=b-d
        anchor=(tr(b+d)-(2*tr(delta@delta)-tr(delta)**2).clamp_min(0).sqrt())/2
        best=T.minimum(best,T.minimum(giv,anchor))
    U=W.clone()
    for _ in range(2):
        for i,j in [(1,2),(0,2),(0,1)]:
            p=U[:,:,:,[i,j]]; M=p.mH@(t[:,:,i]-t[:,:,j])@p
            a,b,d=M[:,:,0,0].real,M[:,:,0,1],M[:,:,1,1].real
            gap=((a-d)**2+4*b.abs()**2).sqrt(); top=(a+d+gap)/2
            first=(a-top).abs()>=(d-top).abs()
            x=T.where(first,a-top,b); h=T.where(first,b.conj(),d-top)
            norm=(x.abs()**2+h.abs()**2).sqrt().clamp_min(1e-30)
            ok=gap>=1e-14*(a.abs()+d.abs()).clamp_min(1)
            x=T.where(ok,x/norm,1); h=T.where(ok,h/norm,0)
            U[:,:,:,i]=p[:,:,:,0]*x[:,:,None]+p[:,:,:,1]*h[:,:,None]
            U[:,:,:,j]=-p[:,:,:,0]*h.conj()[:,:,None]+p[:,:,:,1]*x.conj()[:,:,None]
    sweep=sum(((U[:,:,:,i].conj())*(t[:,:,i]@U[:,:,:,i,None]).squeeze(-1)).sum(-1).real for i in range(3))
    return T.minimum(best,sweep).clamp_min(0)
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--cpu',action='store_true');parser.add_argument('--limit',type=int)
    args=parser.parse_args();dev='cpu' if args.cpu else 'cuda'
    hw='CPU' if args.cpu else T.cuda.get_device_name()
    assert args.cpu or 'RTX PRO 6000' in hw
    T.manual_seed(87631);T.set_num_threads(1)
    f=np.load('cases.npz'); names=f['names'][:args.limit]; rows=[]; projected=0
    lim=T.tensor(eps,device=dev)
    for n in sorted(set(len(f[f'{i}c']) for i in range(len(names)))):
        ids=[i for i in range(len(names)) if len(f[f'{i}c'])==n]
        for offset in range(0,len(ids),32):
            idx=ids[offset:offset+32]
            c,r,y=[T.as_tensor(np.stack([f[f'{i}{k}'] for i in idx]),device=dev) for k in 'cRY']
            b=len(idx);ix,W,m=geometry(c,r);q=T.eye(3,device=dev)-proj(r)
            # Project archived cost to PSD on its contact plane; enforce trace cap by mixing with Q/6.
            e,V=L.eigh(q@y@q); y=(V*e.clamp_min(0)[:, :, None,:])@V.mH
            def admissible(Y):
                Y=Y/((c*tr(Y)).sum(1)[:,None,None,None])
                mx=tr(Y).amax(1); blend=((10/3-1/3)/(mx-1/3).clamp_min(1e-12)).clamp(max=1)
                return blend[:,None,None,None]*Y+(1-blend[:,None,None,None])*q/6
            projected+=int((tr(y).amax(1)>10/3+1e-8).sum()); y=admissible(y)
            rare=c[:,:,None]<=lim
            mass=(c[:,:,None]*rare).sum(1)
            hit=rare[:,ix].any(2)
            actual_mass=(m[:,:,None]*hit).sum(1)
            assert (actual_mass-mass).max()<2e-8
            best=T.full((b,len(eps)),-1.,device=dev); bestwhole=best.clone(); bestrare=best.clone()
            winner=y; target=T.arange(b,device=dev)%len(eps)
            for step in range(33):
                if step:
                    N=T.randn(y.shape,dtype=y.dtype,device=dev); F=q@N
                    alt=F@F.mH
                    alt*=T.exp(1.7*T.randn(c.shape,device=dev))[:,:,None,None]
                    alt=admissible(alt)
                    frac=(.85,.40,.15,.06)[(step-1)//8]
                    cand=(1-frac)*winner+frac*alt
                else:cand=y
                local=m*loss(cand,ix,W,r)
                rare_loss=(local[:,:,None]*hit).sum(1)
                total=local.sum(1); nonrare=total[:,None]-rare_loss
                better=nonrare>best; update=better.gather(1,target[:,None]).flatten()
                winner=T.where(update[:,None,None,None],cand,winner)
                best=T.maximum(best,nonrare)
                bestwhole=T.where(better,total[:,None],bestwhole);bestrare=T.where(better,rare_loss,bestrare)
            for j,i in enumerate(idx):
                rows.append(dict(name=str(names[i]),n=n,rare=mass[j].tolist(),prob=actual_mass[j].tolist(),keep=best[j].tolist(),whole=bestwhole[j].tolist(),actual=bestrare[j].tolist()))
    report=dict(hardware=hw,torch=T.__version__,tuples=len(rows),costs_per_tuple=33,projected_to_cap=projected,cutoffs=[])
    for j,val in enumerate(eps):
        def margin(x):return 1/12-x['keep'][j]-10*x['rare'][j]
        h=min(rows,key=margin); active=[x for x in rows if x['rare'][j]>0]
        report['cutoffs'].append(dict(eps=val,active=len(active),fail=sum(margin(x)<-1e-8 for x in rows),worst=margin(h),name=h['name'],rare=h['rare'][j],keep=h['keep'][j],actual=h['actual'][j],total=h['whole'][j]))
    Path('rows.json').write_text(json.dumps(rows));Path('summary.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report),flush=True)
if __name__=='__main__':main()
