from pathlib import Path
import sys,json,numpy as np,torch as t
D=Path('phase1b-gpu'); root=Path('n22-dec02'); sys.path.insert(0,str(root/'try/qutrit-core4-proof'))
from pg import SIG,perp_basis,gurvits,lift
t.set_default_device('cuda');t.set_default_dtype(t.float64);t.manual_seed(9421)
cut=43253/4759518; idx=t.arange(3)
def optimize(d):
 c=np.array(d['c']);R=np.array(d['re'])+1j*np.array(d['im']); T,w,_=gurvits(c,R);T=np.array(T);w=t.tensor(w); c=t.tensor(c);u,_,v=np.linalg.svd(R[T].transpose(0,2,1)); V=np.array([perp_basis(r) for r in R]); B=V[T].conj().swapaxes(-2,-1)@(u@v)[:,None];H=t.tensor(np.einsum('tsip,mij,tsjq->tsmpq',B.conj(),SIG,B)); T=t.tensor(T); R=t.tensor(R);V=t.tensor(V); sig=t.tensor(SIG)
 def matrix(y):return V @ t.einsum('nm,mij->nij',y.to(sig.dtype),sig) @ V.mH
 def cost(y):
  Z=t.einsum('tsm,tsmpq->tspq',y[T].to(H.dtype),H);G=t.stack([Z[:,i,:,i] for i in range(3)],2);om=G-G.mH;O=om[:,None];C=O@Z-Z@O;cur=(O@C-C@O)[:,idx,idx,idx].real.sum(1);g=(abs(om)**2).sum((1,2));lam=(y[:,0]+t.linalg.vector_norm(y[:,1:],dim=1))[T].max(1).values;step=t.where(cur>1e-14,g/t.where(cur>1e-14,cur,1.),1/((1+2**.5)*lam.clamp_min(1e-14))); A=om*(step/2)[:,None,None];E=t.eye(3);U=t.linalg.solve(E+A,E-A);val=t.einsum('tpa,tapq,tqa->t',U.conj(),Z,U).real;return w@t.minimum(val,Z[:,idx,idx,idx].real.sum(1))
 def axis(y):
  P=R[:,:,None]*R[:,None,:].conj();h=t.einsum('n,nij,nab->iajb',c.to(P.dtype),P,matrix(y)).reshape(9,9);x=t.cat([R,t.randn(192,3,dtype=R.dtype)]);
  for j in range(100):
   x=x/t.linalg.vector_norm(x,dim=1,keepdim=True);xx=(x[:,:,None]*x[:,None,:]).flatten(1);hx=xx@h.T;val=(xx.conj()*hx).sum(1).real;g=((hx.reshape(-1,3,3)+hx.reshape(-1,3,3).transpose(1,2))@x.conj().unsqueeze(2)).squeeze(2);x=x-.7*(g-2*val[:,None]*x) if j<99 else x
  return x[val.argmin()].detach(),val.min().item()
 seed=t.tensor(d['rules']['CAY'][1]);iso=t.zeros_like(seed);iso[:,0]=1/6;seed=.82*seed+.18*iso; ev,e=t.linalg.eigh(t.einsum('nm,mij->nij',seed.to(sig.dtype),sig));L=(e*ev.clamp_min(0).sqrt()[:,None,:]).detach().requires_grad_();opt=t.optim.Adam([L],lr=.006);axes=R.clone();best=None
 for it in range(210):
  M=L@L.mH;y=t.einsum('mij,nji->nm',sig,M).real/2;y=y/(2*c@y[:,0]);val=cost(y)
  if it%7==0:
   f,a=axis(y.detach());axes=t.cat([axes,f[None]]);v=1-3*val.item()
   if a>=cut+1e-5 and (best is None or v<best[0]):best=(v,y.detach().cpu().tolist(),a)
  J=((abs(axes@R.conj().T)**2)*t.einsum('fi,nij,fj->fn',axes.conj(),matrix(y),axes).real)@c; obj=-val+6*t.relu(cut+3e-4-J.min());opt.zero_grad();obj.backward();opt.step()
 return best
for n in (4,5,6,7,8,9,10,12):
 data=json.loads((root/f'try/qutrit-irreducible-g1/n{n}.json').read_text());axes=json.loads((D/f'axes{n}-CAY.json').read_text()); ids=sorted(range(len(data)),key=lambda i:data[i]['rules']['CAY'][0]+3*max(0,cut-axes[i]))[:5]; ids.extend(sorted(range(len(data)),key=lambda i: data[i]['rules']['CAY'][0] if data[i]['lower']>6*cut else 10)[:2]);best=None
 for i in sorted(set(ids)):
  a=optimize(data[i]);
  if a is not None and (best is None or a[0]<best['v']):best=dict(v=a[0],y=a[1],axis=a[2],record=i)
 (D/f'cay{n}.json').write_text(json.dumps(best));print('float CAY',n,None if best is None else (best['v'],best['record'],best['axis']),flush=True)
