"""Constrained seven-ray two-axis search. CPU replay uses the same geometry generator."""
import hashlib
import json
import math
import time
import zipfile
from pathlib import Path
import numpy as np
import torch
import cloud_search as prior

ROOT = Path(__file__).resolve().parent
SEED = 752042
rng = np.random.default_rng(SEED)
PAIR = np.array([(i, j) for i in range(7) for j in range(7) if i != j])
TRI = prior.TR
STRICT = 2.e-6
def fields(rows):
    F, probs = prior.prepare(rows)
    rays = np.array([prior.unpack(row['r']) for row in rows])
    plane = np.linalg.qr(np.concatenate((rays[..., None], np.broadcast_to(np.eye(3), (*rays.shape[:2],3,3))), axis=-1))[0][..., 1:]
    V = prior.ten(plane)
    P = V[:,:,None] @ prior.ten(prior.P) @ V[:,:,None].mH
    return F,probs,P

def largest(H):
    # Closed Hermitian 3x3 eigenvalue; clipping stabilizes the gradient at repeated eigenvalues.
    mean = H.diagonal(dim1=-2,dim2=-1).real.mean(-1)
    A = H-mean[...,None,None]*torch.eye(3,device=H.device)
    scale = ((A.abs()**2).sum((-1,-2))/6).clamp(min=1e-30).sqrt()
    a,b,c = (A[...,i,i].real for i in range(3))
    x,y,z = A[...,0,1],A[...,1,2],A[...,2,0]
    det = a*b*c+2*(x*y*z).real-a*y.abs().square()-b*z.abs().square()-c*x.abs().square()
    rho=(det/(2*scale**3)).clamp(-1+1e-14,1-1e-14)
    return mean+2*scale*torch.cos(torch.acos(rho)/3)

def repeated(P,y, direct=False):
    Y = (P*y[:,:,:,None,None]).sum(2)
    i,j = PAIR.T
    D = Y[:,i]-Y[:,j]
    lam = torch.linalg.eigvalsh(D)[...,-1] if direct else largest(D)
    return (y[:,j,0]-10*y[:,i,0])/6 + lam

def responses(F,probs,y):
    field=torch.einsum('btspclz,btlz->btspc',F,y[:,TRI])
    full=field[...,0]+torch.linalg.vector_norm(field[...,1:],dim=-1)
    pair_pos = [(0,1),(0,2),(1,2)]
    den = torch.stack([2*(y[:,TRI[:,a],0]+y[:,TRI[:,b],0]) for a,b in pair_pos],-1)
    low=field[...,0]+field[...,3].abs()+field[...,1:3].square().sum(-1)/den[:,:,None,:].clamp(min=1e-16)
    return full.flatten(2), (probs*low.flatten(2).amax(-1)).sum(-1)

def cost_search(batch,iterations,temperature):
    F,p,P=fields(batch)
    b=len(batch)
    iso=torch.zeros((b,7,4),device=prior.device);iso[:,:,0]=1/14
    y0=iso.clone()
    for i,c in enumerate(batch):
        if c.get('costs') is not None:y0[i]=prior.ten(np.asarray(c['costs']))
    # Search separately for a failure of the actual maximum and the sufficient weighted bound.
    F,p,P,iso=[torch.cat((a,a)) for a in (F,p,P,iso)]
    y=prior.project(torch.cat((y0,y0))).detach().requires_grad_(True)
    optim=torch.optim.Adam([y],lr=.002)
    best=torch.full((2*b,),float('inf'),device=prior.device)
    witness=iso.detach().clone()
    for k in range(iterations+1):
        R=repeated(P,y).amax(-1)
        # R is convex. R(iso)<=-1/28 for every configuration. Strictify by mixing.
        pos=(R+STRICT).clamp(min=0)
        alpha=pos/(pos+1/28-STRICT)
        z=(1-alpha[:,None,None])*y+alpha[:,None,None]*iso
        pay,weighted=responses(F,p,z)
        val=torch.cat((pay[:b].flatten(1).amax(1),weighted[b:]))
        with torch.no_grad():
            mask=val<best
            best=torch.minimum(best,val)
            witness[mask]=z.detach()[mask]
        if k==iterations:break
        temp=temperature*(.018**(k/max(1,iterations-1)))
        loss=(temp*torch.logsumexp(pay[:b].flatten(1)/temp,dim=1)).sum()+weighted[b:].sum()
        optim.zero_grad();loss.backward()
        optim.param_groups[0]['lr']=.002*(.11**(k/max(1,iterations-1)));optim.step()
        with torch.no_grad():y.copy_(prior.project(y))
    with torch.no_grad():
        R=repeated(P,witness,True).amax(-1)
        approx=repeated(P,witness).amax(-1)
        assert (R-approx).abs().amax()<5e-8 and R.max()<-1.8e-6
        assert torch.min(witness[:,:,0]-torch.linalg.vector_norm(witness[:,:,1:],dim=-1))>=-1e-12
        assert (2*witness[:,:,0].sum(-1)-1).abs().max()<1e-12
        pay,weighted=responses(F,p,witness)
    ys=witness.cpu().tolist(); rep=R.cpu().tolist();vals=best.cpu().tolist()
    exact=pay.flatten(1).amax(1).cpu().tolist()
    return [dict(name=c['name'],g1=vals[i],weighted=vals[b+i],R=rep[i],weighted_R=rep[b+i],
                 g1_on_weighted=exact[b+i],cost=ys[i],weighted_cost=ys[b+i]) for i,c in enumerate(batch)]

def normalize(z):
    return z/np.linalg.norm(z,axis=1)[:,None]

def condition(z,w,kind):
    z=normalize(z);w=np.asarray(w,dtype=float);w=w/w.sum()
    ev,U=np.linalg.eigh(np.einsum('i,ij,ik->jk',w,z,z.conj()))
    if ev[0]<1e-10:return None
    if kind=='preserve':
        dest=np.clip(ev,ev[-1]/2,ev[-1])
    else:
        mid=rng.choice([1.,2.,rng.uniform(1,2)])
        ratio=2. if rng.random()<.88 else rng.uniform(1.05,2)
        dest=np.array([1.,min(mid,ratio),ratio])
    A=(U*np.sqrt(dest/ev))@U.conj().T
    r=z@A.T;n=np.linalg.norm(r,axis=1);r=r/n[:,None];w=w*n*n;w/=w.sum()
    ev=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w,r,r.conj()));ratio=ev[-1]/ev[0]
    if ratio>2+1e-10:return None
    assert np.max(np.abs(np.linalg.norm(r,axis=1)-1))<2e-12
    return dict(r=[r.real.tolist(),r.imag.tolist()],weights=w.tolist(),cond=float(ratio))
def noise():
    return rng.normal(size=(7,3))+1j*rng.normal(size=(7,3))

def family(k):
    z=noise();w=rng.dirichlet(rng.choice([.2,.7,2.,5.])*np.ones(7))
    n=3+k%5;w[n:]=0
    f=k%7; eps=10**rng.uniform(-4,-.25)
    if f==0: z[:,2]*=rng.uniform(.1,.8)
    if f==1: z=normalize(z[rng.choice(4,7)])+eps*noise()
    if f==2:
        t=rng.uniform(.52,.92)
        basis=np.array([[1,0,0],[t,np.sqrt(1-t*t),0],[0,0,1]],complex)
        z=basis[[0,1,2,0,1,2,0]]+eps*noise()
    if f==3: z=z.real+eps*1j*z.imag
    if f==4:
        angles=2*np.pi*np.arange(7)/7;d=rng.choice(np.arange(1,7),2,replace=False)
        z=np.stack([np.ones(7),np.exp(1j*d[0]*angles),np.exp(1j*d[1]*angles)],1)+eps*noise()
    if f==5:
        omega=np.exp(2j*np.pi/3);base=np.array([[0,1,-omega**s] for s in range(3)])
        z=np.concatenate([np.roll(base,-i,axis=1) for i in range(3)])[rng.choice(9,7,replace=False)]+eps*noise()
    row=condition(z,w,'edge')
    if row is None:return family(k)
    return dict(name=f'fresh-{k}',**row)

def perturb(c,k,g):
    r=prior.unpack(c['r']); w=np.array(c['weights'])
    eps=rng.choice([.0008,.003,.01,.03,.075,.16,.35])/(1+g/6)
    w*=np.exp(rng.normal(size=7)*rng.uniform(.01,.7))
    row=condition(r+eps*noise(),w,'preserve' if k%4 else 'edge')
    if row is None:return perturb(c,k,g)
    return dict(name=f'g{g}-{k}',parent=c['name'],**row)

def run():
    assert prior.device=='cuda' and 'RTX PRO 6000' in torch.cuda.get_device_name()
    torch.manual_seed(SEED)
    archive=json.loads((ROOT/'input.json').read_text())
    rows=archive+[family(k) for k in range(336)]
    print(torch.cuda.get_device_name(),torch.__version__,len(rows),flush=True)
    records={};all_scores=[];pool=[];t0=time.monotonic();rounds=[]
    for g in range(8):
        result=[]; start=time.monotonic()
        for i in range(0,len(rows),32):
            result+=cost_search(rows[i:i+32],(105 if g==0 else 145 if g<7 else 620),.003)
        for c,r in zip(rows,result):
            if c['name'] not in records:records[c['name']]=c
            all_scores.append({k:v for k,v in r.items() if not k.endswith('cost')})
        pool+=result
        pool=list({r['name']:r for r in sorted(pool,key=lambda a:a['g1'],reverse=True)}.values())
        top={r['name']:r for key in ('g1','weighted') for r in sorted(pool,key=lambda a:a[key])[:20]}
        pool=list(top.values())
        stat=dict(round=g,count=len(rows),seconds=time.monotonic()-start,g1=min(r['g1'] for r in result),weighted=min(r['weighted'] for r in result))
        rounds.append(stat);print(stat,flush=True)
        if g<6:
            parents=list({r['name']:r for key in ('g1','weighted') for r in sorted(pool,key=lambda a:a[key])[:7]}.values())
            rows=[]
            for h in range(160):
                parent=parents[h%len(parents)]
                nextrow=perturb(records[parent['name']],h,g)
                nextrow['costs']=parent['cost' if h%2 else 'weighted_cost']
                rows.append(nextrow)
            rows.extend(dict(family(1000*(g+1)+k)) for k in range(24))
        elif g==6:
            rows=[dict(records[r['name']],name='polish-'+r['name'],source=r['name'],costs=r[key]) for key in ('cost','weighted_cost') for r in pool]
            for i,c in enumerate(rows):c['name']+='-'+str(i)
    output=dict(device=torch.cuda.get_device_name(),torch=torch.__version__,seed=SEED,seconds=time.monotonic()-t0,rounds=rounds,
                scores=all_scores,hard=[dict(geometry=records[r['name']],**r) for r in pool])
    with zipfile.ZipFile(ROOT/'rotation-results.zip','w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('rotation-results.json',json.dumps(output,separators=(',',':')))
    print('TRANSFER_SHA256',hashlib.sha256((ROOT/'rotation-results.zip').read_bytes()).hexdigest(),flush=True)
if __name__=='__main__':run()
