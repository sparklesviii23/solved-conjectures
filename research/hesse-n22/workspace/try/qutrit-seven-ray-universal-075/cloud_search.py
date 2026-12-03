"""Batched G1+ and volume-weighted G1+ cost and geometry search."""
import json,itertools,time,os
from pathlib import Path
import numpy as np
import torch as t
ROOT=Path(__file__).resolve().parent
device=os.environ.get('SEVEN_TEST_DEVICE','cuda')
t.set_default_dtype(t.float64)
seed=207075
rng=np.random.default_rng(seed)
t.manual_seed(seed)
TAU=1/12
TR=np.array(list(itertools.combinations(range(7),3)))
P=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def ten(x):return t.as_tensor(x,device=device)
def unpack(r):return np.array(r[0])+1j*np.array(r[1])
def polar(x):
    u,s,h=t.linalg.svd(x,full_matrices=False)
    return u@h
def prepare(cases):
    R=np.array([unpack(c['r']) for c in cases]);B=len(R)
    V=np.linalg.qr(np.concatenate((R[...,None],np.broadcast_to(np.eye(3),(B,7,3,3))),axis=-1))[0][...,1:]
    R,V=ten(R),ten(V);r=R[:,TR,:]
    U=[polar(r.transpose(-2,-1))]
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        W=V[:,TR[:,a]];m=W.mH@r[:,:,[b,c]].transpose(-2,-1)
        pair=W@polar(m/t.linalg.vector_norm(m,dim=-2,keepdim=True).clamp(min=1e-14))
        cols=[None]*3;cols[a]=r[:,:,a];cols[b]=pair[:,:,:,0];cols[c]=pair[:,:,:,1]
        U.append(t.stack(cols,-1))
    U=t.stack(U,2)
    I=ten(np.eye(3));assert (U.mH@U-I).abs().max().item()<1e-8
    costs=V[:,:,None]@ten(P)@V[:,:,None].mH
    # Change from per-ray Pauli coordinates to the current starting basis.
    local=U[:,:,:,None,None].mH@costs[:,TR][:,:,None]@U[:,:,:,None,None]
    coeff=t.zeros((B,35,4,3,4,3,4),device=device)
    for k,(a,b) in enumerate(((0,1),(0,2),(1,2))):
        c=3-a-b
        for h in range(3):
            M=local[:,:,:,h]
            if h==c:coeff[:,:,:,k,0,h]=-M[...,c,c].real
            else:
                coeff[:,:,:,k,0,h]=-(M[...,a,a]+M[...,b,b]).real/2
                sg=1 if h==a else -1
                coeff[:,:,:,k,1,h]=sg*M[...,a,b].real
                coeff[:,:,:,k,2,h]=sg*M[...,a,b].imag
                coeff[:,:,:,k,3,h]=sg*(M[...,a,a]-M[...,b,b]).real/2
            coeff[:,:,:,k,0,h,0]+=2*TAU
    w=ten(np.array([c['weights'] for c in cases]));tw=w[:,TR].prod(-1)*t.linalg.det(r).abs().square()
    return coeff,tw/tw.sum(-1,keepdim=True)
def project(y):
    length=t.linalg.vector_norm(y[:,:,1:],dim=-1)
    eig=t.cat((y[:,:,0]+length,y[:,:,0]-length),1)
    sort=eig.sort(descending=True).values
    thresh=((sort.cumsum(1)-1)/t.arange(1,15,device=device)).amax(1,keepdim=True)
    lo,hi=(eig-thresh).clamp(min=0).chunk(2,dim=1)
    return t.cat((((lo+hi)/2).unsqueeze(-1),y[:,:,1:]*((lo-hi)/(2*length.clamp(min=1e-15))).unsqueeze(-1)),dim=-1)
def evaluate(cases,iters):
    F,w=prepare(cases);B=len(cases)
    F=t.cat((F,F));w=t.cat((w,w))
    init=np.zeros((B,7,4));init[:,:,0]=1/14
    for i,c in enumerate(cases):
        if c.get('costs') is not None:init[i]=c['costs']
    y=project(ten(np.concatenate((init,init)))).requires_grad_(True)
    optim=t.optim.Adam([y],lr=.003)
    best=t.full((2*B,),float('inf'),device=device);besty=y.detach().clone()
    for j in range(iters+1):
        field=t.einsum('btspclz,btlz->btspc',F,y[:,TR])
        pay=field[...,0]+t.linalg.vector_norm(field[...,1:],dim=-1)
        pg=pay.reshape(2*B,35,12)
        denom=(w*(2*TAU*y[:,TR,0].sum(-1))).sum(-1).clamp(min=1e-10)
        value=t.cat((pg[:B].flatten(1).amax(1),((w*pg.amax(-1)).sum(-1)/denom)[B:]))
        with t.no_grad():
            better=value<best;best=t.minimum(best,value);besty[better]=y[better]
        if j==iters:break
        temp=.003*(.025**(j/max(1,iters-1)))
        smooth=temp*t.logsumexp(pg/temp,dim=-1)
        loss=(temp*t.logsumexp(smooth[:B]/temp,dim=-1)).sum()+(((w*smooth).sum(-1)/denom)[B:]).sum()
        optim.zero_grad();loss.backward();optim.param_groups[0]['lr']=.002*(.15**(j/max(1,iters-1)));optim.step()
        with t.no_grad():y.copy_(project(y))
    values=best.cpu().numpy();ys=besty.cpu().numpy()
    return [dict(name=c['name'],pay=float(values[i]),weighted_margin=float(values[B+i]),cost=ys[i].tolist(),weighted_cost=ys[B+i].tolist()) for i,c in enumerate(cases)]
def neighbors(c,i,round_id):
    r=unpack(c['r']); w=np.array(c['weights']);amp=(.001,.005,.025,.08)[i%4]/(1+round_id)
    z=r+amp*(rng.normal(size=r.shape)+1j*rng.normal(size=r.shape)); z/=np.linalg.norm(z,axis=1)[:,None]
    S=np.einsum('i,ij,ik->jk',w,z,z.conj()); e,u=np.linalg.eigh(S)
    dest=np.clip(e,e[-1]/2,e[-1]); A=(u*np.sqrt(dest/e))@u.conj().T
    z=z@A.T;n=np.linalg.norm(z,axis=1);z/=n[:,None];nw=w*n*n;nw/=nw.sum()
    ev=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',nw,z,z.conj()));assert ev[-1]<=2.0000001*ev[0]
    return dict(name=f"r{round_id}-{c['name']}-{i}",r=[z.real.tolist(),z.imag.tolist()],weights=nw.tolist(),cond=ev[-1]/ev[0])
def run():
    assert device=='cuda' and 'RTX PRO 6000' in t.cuda.get_device_name()
    data=json.loads((ROOT/'seeds.json').read_text())
    details=json.loads((ROOT/'cpu-details.json').read_text());starts={x['name']:x['costs'] for x in details}
    for x in data:x['costs']=starts.get(x['name'])
    t0=time.monotonic();allrows=[];cases={x['name']:x for x in data}
    print('DEVICE',t.cuda.get_device_name(),t.__version__,flush=True)
    for k in range(3):
        rows=[]
        for i in range(0,len(data),24):
            rows.extend(evaluate(data[i:i+24],95 if k==0 else 155))
        allrows+=rows
        hard=list(dict.fromkeys([x['name'] for x in sorted(rows,key=lambda a:a['pay'])[:5]]+[x['name'] for x in sorted(rows,key=lambda a:a['weighted_margin'])[:5]]))
        print('ROUND',k,'sets',len(rows),'pay',min(r['pay'] for r in rows),'weighted',min(r['weighted_margin'] for r in rows),flush=True)
        top=list(dict.fromkeys([x['name'] for x in sorted(allrows,key=lambda a:a['pay'])[:12]]+[x['name'] for x in sorted(allrows,key=lambda a:a['weighted_margin'])[:12]]))
        report={'device':t.cuda.get_device_name(),'torch':t.__version__,'seed':seed,'seconds':time.monotonic()-t0,'count':len(allrows),'round':k,
                'scores':[{q:r[q] for q in ('name','pay','weighted_margin')} for r in allrows],
                'hard':[dict(geometry=cases[r['name']],**r) for r in allrows if r['name'] in top]}
        (ROOT/'gpu-result.json').write_text(json.dumps(report,separators=(',',':')))
        if k<2:
            lookup={r['name']:r for r in rows};data=[]
            for n in hard:
                for j in range(8):
                    c=neighbors(cases[n],j,k);c['costs']=lookup[n]['cost' if j%2==0 else 'weighted_cost'];data.append(c);cases[c['name']]=c
    import zipfile
    with zipfile.ZipFile(ROOT/'seven-gpu-results.zip','w',zipfile.ZIP_DEFLATED) as z:z.write(ROOT/'gpu-result.json','gpu-result.json')
    print('DONE',report['count'],round(report['seconds'],2),flush=True)
if __name__=='__main__':run()
