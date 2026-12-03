from pathlib import Path
from itertools import product, combinations
import sys,json,time,os
import numpy as np
from scipy.sparse import coo_matrix,vstack
from scipy.optimize import linprog
from math import comb
from fractions import Fraction as F
from zipfile import ZipFile

here = Path(__file__).resolve().parent
prior = here.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'
sys.path.insert(0,str(prior))
from pairs import polynomials

def basis(n):
 return np.linalg.inv([[comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)] for x in np.linspace(0,1,n+1)])
def fit(v,ml,mh,npb=9,nsb=6, use_plant=1, use_retention=1):
 num_x=int(os.environ.get('NUM_X','31'))
 pinch=int(os.environ.get('PINCH','1'))
 plane=int(os.environ.get('PLANE','1'))
 switch=int(os.environ.get('SWITCH','0'))
 detuned=int(os.environ.get('DETUNED','1'))
 gain_strong=int(os.environ.get('GAIN_STRONG','1'))
 pad=float(os.environ.get('PAD','.00004'))
 start=time.time();al=(1-v)/3;R=3/(1-v)-2
 w,hstar,*poly=polynomials(F(str(v)))
 w=float(w); hstar=float(hstar)
 p_bx,p_by,p_u,p_v=(np.array(k,dtype=np.float64) for k in poly)
 P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1);maxs=len(S)
 nodes=[];idx={};cells=[]
 for ip in range(npb):
  for js in range(nsb):
   pl,pr=P[ip:ip+2];sl,sr=S[js:js+2]
   if sr<(1-v)/(v*(2-3*pl)) or sl>min((1+2*v)/(1-v+3*v*pl),ml+(1-ml)/pl if pl else 100):continue
   for ii,jj in product(range(ip,ip+2),range(js,js+2)):
    if (ii,jj) not in idx:idx[ii,jj]=len(nodes);nodes.append((ii,jj))
   cells.append((ip,js))
 n=len(nodes);D=7*n+5
 rows=[];cols=[];val=[];bs=[]
 def add(rr,b):
  m=len(bs);bs.append(b)
  for k,z in rr.items():
   if abs(z)>1e-12:rows.append(m);cols.append(k);val.append(z)
 # label row constraint in p and s with exact Bernstein degrees for family
 I3=basis(3);I2=basis(2)
 for ip,js in cells:
  ix=[idx[ip+a,js+b] for a,b in product(range(2),repeat=2)];keys=[7*i+d for i in ix for d in range(7)]+[D-5,D-4,D-3,D-2,D-1]
  mat=np.zeros((4,3,34))
  for i,tau in enumerate(np.linspace(0,1,4)):
   for j,eta in enumerate(np.linspace(0,1,3)):
    p=(1-tau)*P[ip]+tau*P[ip+1];s=(1-eta)*S[js]+eta*S[js+1]
    interp=np.outer([1-tau,tau],[1-eta,eta]).flatten()
    mat[i,j,:28]=np.outer(interp,[-3*p*(1-p),-3*p*(1/3-p),-p,-3*p*(1-p*s),-p*(al*s-(.5-al)*mh), p*((1-2*al)*mh-al*s)/2,-p*al*s]).flatten()
    mat[i,j,28:]=[-p*(2*al-v*mh/3),-p*ml/6,1-9*p,p*(s-1),p,p*((w-v)*s+3*v*hstar*s*p*p)]
  ct=np.einsum('ai,bj,ijk->abk',I3,I2,mat).reshape(-1,34)
  for row in ct:add(dict(zip(keys,row[:-1])),row[-1])
  for i in ix:
   add({D-4:1,7*i+4:-1,7*i+5:-1},0)
  for i,j in zip(ix[::2],ix[1::2], strict=True):
   add({7*i+4:1,7*j+4:-1},0)
 ip,js=np.array(nodes).T;pp=P[ip];ss=S[js]
 # outer hull of adjacent cells; use physical ratio bounds to omit impossible pairs
 i,j=np.triu_indices(n)
 sl=S[np.maximum(js-1,0)];sh=S[np.minimum(js+1,nsb)]
 pl=P[np.maximum(ip-1,0)];ph=P[np.minimum(ip+1,npb)]
 c1=1-2*al-al*sl[j]/sh[i];c2=1-2*al-al*sl[i]/sh[j]
 xMax=np.minimum(1,np.maximum(0,(1-3*pl[i])*(1-3*pl[j]))/(9*np.maximum(1e-12,pl[i]*pl[j])))
 valid=(c1>=0)&(c2>=0)&(pl[i]*sl[i]+pl[j]*sl[j]+(1-pl[i]-pl[j])*ml<=1+1e-9)
 i=i[valid];j=j[valid];c1=c1[valid];c2=c2[valid];xMax=xMax[valid]
 p,u,s,t=pp[i],pp[j],ss[i],ss[j]
 def array(xx):
  bX,bY,U,V = [np.polynomial.polynomial.polyval(xx,b) for b in (p_bx,p_by,p_u,p_v)]
  return s*(u*U+p*V)+t*(p*U+u*V),s*(u*bY-p*bX),t*(p*bY-u*bX)
 # Seek dual profiles; rational polygon checks are separate.
 xx=np.linspace(0,1,num_x)[:,None]*xMax
 if os.environ.get('SLAB_ENDS') == '1':
  breaks=np.linspace(0,1,17)[1:-1]
  breaks=np.r_[breaks-1e-8,breaks+1e-8][:,None]
  xx=np.concatenate([xx,np.minimum(xMax,breaks)],axis=0)
 uc=np.sqrt(1-xx); lpol=(1-uc)/2
 ct,ax,ay=array(xx)
 ux=np.minimum(1-xx,c1); uy=np.minimum(1-xx,c2)
 span1=c1*c1/(c1+c2*sh[j]/sl[i]+1e-15);span2=c2*c2/(c2+c1*sh[i]/sl[j]+1e-15)
 ux=np.minimum(ux,c1-span1*xx);uy=np.minimum(uy,c2-span2*xx)
 floor=np.minimum(np.minimum(sl[i]/sh[j],sl[j]/sh[i]),1)
 h0=np.maximum(0,np.maximum((sl[i]-sh[j])/(sl[i]+sh[j]),(sl[j]-sh[i])/(sl[j]+sh[i])))
 v_loc=v-np.floor(16*xx+1e-10)/16*(1-al)**2*h0**2/(2*v) if detuned else v
 cap=np.minimum(1-xx,v_loc*np.minimum.reduce([(1+z*z-xx)/(2*z) for z in (.5,.65,.8,.95)]))*(1+floor)+(1-xx)*(1-floor)
 ux=np.minimum(ux,cap);uy=np.minimum(uy,cap)
 M=1-xx
 k=1-al
 O=np.ones_like(xx);Z=np.zeros_like(xx)
 # Lower bound sqrt(1-x) by a step function on fixed slabs in x.
 qvis=F(81649,100000)
 beta=float((1-qvis)/2);kap=1-beta
 n_steps=16
 tilts=[(0.,0.),(.28,.04),(.44,.103),(.6,.2),(.8,.4),(12/13,8/13),(1.,1.)]
 u_grid=np.sqrt(1-np.minimum(1,(np.ceil(n_steps*xx-1e-10)/n_steps)))
 rlo=sl[j]/sh[i]
 rhi=sh[j]/sl[i]
 slo=sl[i]/sh[j]
 shi=sh[i]/sl[j]
 faces=[(-O,Z,Z),(Z,-O,Z),(O,Z,ux),(Z,O,uy),(O,O,cap)]
 if pinch:
  faces.extend([(1+u_grid,-(1-u_grid)*rhi,M*((v+k)+(v-k)*rlo)),
                (-(1-u_grid)*shi,1+u_grid,M*((v+k)+(v-k)*slo))])
 d_low=kap*(np.floor(n_steps*xx+1e-10)/n_steps)-beta
 c1_sw=np.where(d_low>=0,d_low*sl[j],d_low*sh[j])
 c2_sw=np.where(d_low>=0,d_low*sl[i],d_low*sh[i])
 skew1=sl[i]-sh[j] if al>=beta else sh[i]-sl[j]
 skew2=sl[j]-sh[i] if al>=beta else sh[j]-sl[i]
 g1=(al-beta)*skew1*(1-xx)
 g2=(al-beta)*skew2*(1-xx)
 switched_faces=[(float(qvis)*sh[i],-c1_sw,g1),(-c2_sw,float(qvis)*sh[j],g2)]
 points=[]
 for (a,b,c),(d,e,f) in combinations(faces+(switched_faces if switch else []),2):
  determinant=a*e-b*d
  parallel=np.abs(determinant)<1e-12
  determinant=np.where(parallel,1,determinant)
  y=(c*e-b*f)/determinant; z=(a*f-c*d)/determinant
  valid=(~parallel)&np.logical_and.reduce([g*y+h*z<=k+1e-12 for g,h,k in faces])
  points.append((np.where(valid,y,0),np.where(valid,z,0)))
 vx,vy=map(np.stack,zip(*points))
 if plane:
  u_upper=np.sqrt(1-np.maximum(0,(np.floor(n_steps*xx+1e-10)/n_steps)))
  for (a0,b0),(a1,b1) in zip(tilts,tilts[1:]):
   if gain_strong:
    disc=lambda k: k*k*u_upper/(1+np.sqrt(1-k*k+k*k*u_upper*u_upper))
    h_u=(disc(a1)-disc(a0))/(a1-a0)
   else:
    h_u=(b1-b0)/(a1-a0)*u_upper
   for xlow,xhigh,other_high,swap in ((sl[i],sh[i],sh[j],False),(sl[j],sh[j],sh[i],True)):
    den=xlow*(1-h_u) if gain_strong else xlow-h_u*xhigh
    ratio=other_high*(1+h_u)/(np.maximum(1e-12,den))
    upper=np.full_like(xx,1e3)
    for a,b,c in faces:
     cf=(b*ratio+a) if swap else (a*ratio+b)
     upper=np.minimum(upper,np.where(cf>1e-10,c/np.where(cf>1e-10,cf,1),1e3))
    upper=np.where(den>0,upper,0)
    if swap:
     y,z=upper,ratio*upper
    else:
     y,z=ratio*upper,upper
    vx=np.concatenate([vx,y[None]])
    vy=np.concatenate([vy,z[None]])
    if switch:
     for a,b,c in switched_faces:
      co=b*ratio+a if swap else a*ratio+b
      sign=np.abs(co)>1e-12
      radial=c/np.where(sign,co,1)
      radial=np.where(sign&(radial>=0)&(radial<=upper)&(den>0),radial,0)
      y,z=(radial,ratio*radial) if swap else (ratio*radial,radial)
      vx=np.concatenate([vx,y[None]])
      vy=np.concatenate([vy,z[None]])
 C=lpol*(s*vx+t*vy)
 if plane:
  difference=np.maximum(sl[i]*vx-sh[j]*vy,sl[j]*vy-sh[i]*vx)
  high_sum=sh[i]*vx+sh[j]*vy
  gain=np.zeros_like(C)
  for tilt,chord in tilts[1:]:
   if gain_strong:
    discount=tilt*tilt*u_upper/(1+np.sqrt(1-tilt*tilt+tilt*tilt*u_upper*u_upper))
    improve=np.maximum((tilt-discount)*sl[i]*vx-(tilt+discount)*sh[j]*vy,
                       (tilt-discount)*sl[j]*vy-(tilt+discount)*sh[i]*vx)
   else:
    improve=tilt*difference-chord*u_upper*high_sum
   np.maximum(gain,xx*improve/2,out=gain)
  C-=gain
 switchi=np.maximum(0,g1-float(qvis)*sh[i]*vx+c1_sw*vy) if switch else 0
 switchj=np.maximum(0,g2-float(qvis)*sh[j]*vy+c2_sw*vx) if switch else 0
 cart=np.arange(len(i))
 fixed=set();zz=np.zeros(D);rng=np.random.default_rng(249)
 def append_point(b,xx0,rx,ry,cost,skip_sw=False):
  row={}
  uv=s[b]*u[b]+t[b]*p[b]
  vu=s[b]*p[b]+t[b]*u[b]
  ev=[np.polynomial.polynomial.polyval(xx0,k) for k in (p_bx,p_by,p_u,p_v)]
  ct0=uv*ev[2]+vu*ev[3]
  ax0=s[b]*(u[b]*ev[1]-p[b]*ev[0])
  ay0=t[b]*(p[b]*ev[1]-u[b]*ev[0])
  for ident,vs in [(i[b],[1,xx0,rx,t[b]]),(j[b],[1,xx0,ry,s[b]])]:
   for k,f in enumerate(vs):row[7*ident+k]=row.get(7*ident+k,0)+f
  for ident,other in [(i[b],t[b]),(j[b],s[b])]:
   row[7*ident+4]=row.get(7*ident+4,0)+.5*(cost-al*(1-xx0)*other)
  plant = beta-kap*xx0
  gaini=gainj=0
  if switch and not skip_sw:
   low=kap*np.floor(n_steps*xx0+1e-10)/n_steps-beta
   cost1=low*(sl[j][b] if low>=0 else sh[j][b])
   cost2=low*(sl[i][b] if low>=0 else sh[i][b])
   gaini=max(0,(al-beta)*skew1[b]*(1-xx0)-float(qvis)*sh[i][b]*rx+cost1*ry)
   gainj=max(0,(al-beta)*skew2[b]*(1-xx0)-float(qvis)*sh[j][b]*ry+cost2*rx)
  row[7*i[b]+6]=-(al-beta)*(1-xx0)*t[b]-plant*ry*t[b]-gaini
  row[7*j[b]+6]=row.get(7*j[b]+6,0)-(al-beta)*(1-xx0)*s[b]-plant*rx*s[b]-gainj
  row[D-5]=cost
  add(row,ct0+ax0*rx+ay0*ry-pad)

 if spec:=os.environ.get('WARM'):
  data=json.loads(Path(spec).read_text())
  assert data['nodes']==[list(x) for x in nodes]
  zz=np.r_[data['coefs'][:-3],data['polar'],data['retention'],data['coefs'][-3:]]
 if spec:=os.environ.get('CUTS'):
  pair_map={(nodei,nodej):k for k,(nodei,nodej) in enumerate(zip(i,j))}
  for name in spec.split(':'):
   for n0,m0,xx0,rx,ry,bonus in json.loads(Path(name).read_text()):
    ia,ja=idx[tuple(n0)],idx[tuple(m0)]
    if ia>ja:
     ia,ja=ja,ia
     rx,ry=ry,rx
    k=pair_map[ia,ja]
    cost=(1-(1-xx0)**.5)*(rx*s[k]+ry*t[k])/2-bonus
    append_point(k,xx0,rx,ry,cost,True)

 def grow(indices,wi):
  for a,b in indices:
   k1=wi[a,b];rx=vx[k1,a,b];ry=vy[k1,a,b];key=(int(a),int(b),int(k1))
   if key in fixed:continue
   fixed.add(key);row={}
   for ident,vs in [(i[b],[1,xx[a,b],rx,t[b]]),(j[b],[1,xx[a,b],ry,s[b]])]:
    for k,f in enumerate(vs):row[7*ident+k]=row.get(7*ident+k,0)+f
   xx0=xx[a,b];cost=C[k1,a,b]
   for ident,other in [(i[b],t[b]),(j[b],s[b])]:
    row[7*ident+4]=row.get(7*ident+4,0)+.5*(cost-al*(1-xx0)*other)
   plant = beta-kap*xx0
   row[7*i[b]+6]=-(al-beta)*(1-xx0)*t[b]-plant*ry*t[b]-(switchi[k1,a,b] if switch else 0)
   row[7*j[b]+6]=row.get(7*j[b]+6,0)-(al-beta)*(1-xx0)*s[b]-plant*rx*s[b]-(switchj[k1,a,b] if switch else 0)
   row[D-5]=cost
   add(row,ct[a,b]+ax[a,b]*rx+ay[a,b]*ry-pad)
 limit=-3
 for it in range(80):
  va,vb,vc,vd,lam,rho,theta=zz[:7*n].reshape(n,7).T
  polar=zz[-5]+.5*(lam[i]+lam[j])
  plant = beta-kap*xx
  ex=(vc[i]-ax-plant*s*theta[j])*vx+(vc[j]-ay-plant*t*theta[i])*vy+polar*C
  if switch:
   ex-=switchi*theta[i]+switchj*theta[j]
  wi=ex.argmax(axis=0)
  viol=va[i]+va[j]+(vb[i]+vb[j])*xx+vd[i]*t+vd[j]*s-ct+ex.max(axis=0)-.5*al*(1-xx)*(lam[i]*t+lam[j]*s)-(al-beta)*(1-xx)*(theta[i]*t+theta[j]*s)
  mx=viol.max()
  if mx<=.000015 and it:break
  bad=np.argwhere(viol>-.000024)
  if len(bad)>3500:
   rank=np.argpartition(-viol.ravel(),1200)[:1200]
   bad=np.concatenate([np.array(np.unravel_index(rank,viol.shape)).T,bad[rng.choice(len(bad),2000,replace=False)]])
  grow(bad,wi)
  mat=coo_matrix((val,(rows,cols)),shape=(len(bs),D)).tocsr()
  if it==12 and zz[-1]>.0002:limit=min(.0006, max(.00013,zz[-1]-.0003))
  obj=np.r_[np.zeros(D-1),-1.] if limit<-.0005 else np.r_[np.resize([.013,-.005,.008,.002,.005,.005,.005],D-5),0.005,0.005,0,0,-.05]
  res=linprog(obj,A_ub=mat,b_ub=bs,bounds=([(-2,2)]*4+[(0,10),(0,10*use_retention),(0,10*use_plant)])*n+[(0,15),(0,10*use_retention),(-8,0),(-8,8),(limit,8)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
  if not res.success:
   print(res.message,'iter',it,'limit',limit,flush=True)
   if limit>0:limit=-1;continue
   return
  zz=res.x
  if it>=6 and limit<-.0005 and zz[-1]<-.00005:break
  if it%5==0:print('iter',it,'margin',round(zz[-1],7),'viol',round(mx,7),'elapsed',round(time.time()-start,1),flush=True)
 ms=np.array([mx])
 print('result',v,ml,mh,npb,nsb,'margin',zz[-1],'worst',ms.max(),'time',time.time()-start,flush=True)
 if zz[-1]>0:
  file=here/('%s_%s_%s_%s_%s_%s.json'%('switch' if switch else 'pinch',v,ml,mh,npb,nsb))
  file.write_text(json.dumps(dict(v=v,ml=ml,mh=mh,P=P.tolist(),S=S.tolist(),nodes=nodes,coefs=np.r_[zz[:-5],zz[-3:]].tolist(),polar=float(zz[-5]),retention=float(zz[-4]),switch=bool(switch))))
if __name__=='__main__':fit(*[float(z) for z in sys.argv[1:4]],*[int(z) for z in sys.argv[4:]])
