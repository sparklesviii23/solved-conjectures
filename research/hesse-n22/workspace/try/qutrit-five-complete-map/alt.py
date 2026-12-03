import json, gzip, time, itertools, math
import numpy as np
from fractions import Fraction as F
import gpu as G
from domain import strata
R=G.ROOT; seed=750580; rng=np.random.default_rng(seed); started=time.monotonic()
G.PHS=[(u*(1-t*t)/(1+t*t)-v*2*t/(1+t*t),v*(1-t*t)/(1+t*t)+u*2*t/(1+t*t)) for u,v in [(1,0),(0,1),(-1,0),(0,-1)] for t in (F(0),F(1,5),F(5,12),F(2,3))]
rows=[]; scenes=[]
for k,(lo,hi) in enumerate(strata()):
 if k<3 or float(lo)>=.47:continue
 candidates=[]
 while len(candidates)<80:
  vec=rng.normal(size=5);vec-=vec.mean(); vec/=max(abs(vec));c=np.sort(.6+vec*rng.uniform(float(lo),float(hi)))[::-1]
  if min(c)<=.13 or max(c)>=1 or 1-max(c)<=.00225*min(c):continue
  lam=np.rint((1-c)*100000).astype(int);lam[-1]=200000-sum(lam[:4]);a,b,d,f,h=lam/100000
  xl=max(b-a,h-f-d,d-f-h);xh=min(a+b,d+f+h);x=round((xl+(xh-xl)*rng.uniform(.02,.98))*100000)/100000
  yl=max(h-f,abs(x-d));yh=min(h+f,x+d);y=round((yl+(yh-yl)*rng.uniform(.02,.98))*100000)/100000
  if x<=xl or x>=xh or y<=yl or y>=yh:continue
  shape=[F(int(z),100000) for z in lam[:4]]+[F(round(x*100000),100000),F(round(y*100000),100000)]
  ij=[tuple(map(int,rng.integers(16,size=2)))];E=G.frames(shape,ij)[0];c=np.trace(E,axis1=-2,axis2=-1).real;P=E/c[:,None,None];t=np.einsum('iab,jba->ij',P,P).real;rr=np.sqrt(1-c);g=1/rr-1;prob=rr*(1+rr);prob/=sum(prob);white=np.zeros(5)
  for i in range(5):
   J=np.arange(5)!=i;d=c[J]*(1+c[i]*t[i,J]/(1-c[i]));b=.8445 if min(d)>=.57 else .82
   white[J]+=prob[i]*((1/b-1)*d/c[J]+3*g[i]**2*t[i,J])
  loss=sum(c*white)/3+sum(c*np.maximum(0,1-1/(3*white)));candidates.append((float(loss),shape,ij[0]))
 score,shape,ij=max(candidates,key=lambda v:v[0]);scenes.append((k,shape));rows.append(dict(k=k,probes=len(candidates),score=score,angles=ij,shape=list(map(str,shape))))
# A separate near-flag repair at lower signal and a finer angular grid.
scenes.append((100,list(map(F,['.0012','.4988','.5000','.5','.4995','.57735']))))
meta={'seed':seed,'device':G.T.cuda.get_device_name(0),'scouts':rows,'strata':[]}
for k,shape in scenes:
 rec=[];errs=[]; keys=list(itertools.product(range(16),repeat=2))
 for off in range(0,256,32):
  er,g=G.solve(shape,keys[off:off+32],260,.790);errs.extend(er.tolist());rec.extend(G.pack(z) for z in g)
 (R/('alt-%d.json.gz'%k)).write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0));meta['strata'].append({'k':k,'shape':list(map(str,shape)),'residual_max':max(errs)});meta['seconds']=time.monotonic()-started;(R/'alt.json').write_text(json.dumps(meta,indent=2));print('ALT',k,max(errs),flush=True)
