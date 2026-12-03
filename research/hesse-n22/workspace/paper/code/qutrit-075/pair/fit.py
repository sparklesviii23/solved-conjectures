from pathlib import Path
from itertools import product
import sys,json,time,os
import numpy as np
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
from math import comb
from star_base import STAR, parameters
aa,bb,c,e,q,g,L,H,J,K=map(float,parameters(STAR)[:10])
w=2*c/3-4*e/9+2*q/9+2*L/3
hstar=1/3+2*aa+8*bb/9+4*H/3
MODE=os.environ.get("MODE","safe")
NORM=int(os.environ.get("NORM","1"))
PAD=float(os.environ.get("PAD",".000035"))
XX=int(os.environ.get("XX","41"))
EXTRA=int(os.environ.get("EXTRA","1"))
TILT=[(0.,0.),(0.28,.04),(.44,.103),(.6,.2),(.8,.4),(12/13,8/13),(1.,1.)]
NS=int(os.environ.get("NS","9"))
SHARP=int(os.environ.get("SHARP","0"))
ADAPT=int(os.environ.get("ADAPT","0"))
RATIO=int(os.environ.get("RATIO","0"))
ROW=int(os.environ.get("ROW","1"))
FLEX=int(os.environ.get("FLEX","0"))

def basis(n):
 return np.linalg.inv([[comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)] for x in np.linspace(0,1,n+1)])
def fit(v,ml,mh,npb=9,nsb=6):
 start=time.time();al=(1-v)/3;R=3/(1-v)-2
 P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1)
 nodes=[];idx={};cells=[]
 for ip in range(npb):
  for js in range(nsb):
   pl,pr=P[ip:ip+2];sl,sr=S[js:js+2]
   if sr<(1-v)/(v*(2-3*pl)) or sl>min((1+2*v)/(1-v+3*v*pl),ml+(1-ml)/pl if pl else 100):continue
   for ii,jj in product(range(ip,ip+2),range(js,js+2)):
    if (ii,jj) not in idx:idx[ii,jj]=len(nodes);nodes.append((ii,jj))
   cells.append((ip,js))
 n=len(nodes)
 edges=sorted({(ip+offset,js) for ip,js in cells for offset in range(2)}) if FLEX else []
 drop_indices={edge:5*n+k for k,edge in enumerate(edges)}
 D=5*n+len(edges)+5
 rows=[];cols=[];val=[];bs=[]
 def add(rr,b):
  m=len(bs);bs.append(b)
  for k,z in rr.items():
   if abs(z)>1e-12:rows.append(m);cols.append(k);val.append(z)
 # label row constraint in p and s with exact Bernstein degrees for family
 I3=basis(3);I2=basis(2)
 for ip,js in cells:
  ix=[idx[ip+a,js+b] for a,b in product(range(2),repeat=2)]
  keys=[5*i+d for i in ix for d in range(5)]+[D-5,D-4,D-3,D-2,D-1]
  if FLEX:
   keys.extend(drop_indices[ip+offset,js] for offset in range(2))
  for plocal,slocal in product(range(ROW),repeat=2):
   plo=plocal/ROW
   slo=slocal/ROW
   shi=(slocal+1)/ROW
   ple=P[ip]*(1-plo)+P[ip+1]*plo
   sle=S[js]*(1-slo)+S[js+1]*slo
   sri=S[js]*(1-shi)+S[js+1]*shi
   if sri<(1-v)/(v*(2-3*ple)) or sle>min((1+2*v)/(1-v+3*v*ple),ml+(1-ml)/ple if ple else 100):continue
   for endpoint in range(1+NORM):
    mat=np.zeros((4,3,26+2*FLEX))
    for i,tau in enumerate(np.linspace(plocal/ROW,(plocal+1)/ROW,4)):
     for j,eta in enumerate(np.linspace(slocal/ROW,(slocal+1)/ROW,3)):
      p=(1-tau)*P[ip]+tau*P[ip+1];s=(1-eta)*S[js]+eta*S[js+1]
      interp=np.outer([1-tau,tau],[1-eta,eta]).flatten()
      mat[i,j,:20]=np.outer(interp,[-3*p*(1-p),-3*p*(1/3-p),-p,-3*p*(1-p*s),-p*(al*s-(.5-al)*mh+endpoint*((1-2*al)*mh-al*s)/2)]).flatten()
      mat[i,j,20:26]=[-p*(2*al-v*mh/3),p*(endpoint*((1-2*al)*mh-al*s)-ml/3),1-9*p,p*(s-1),p,p*((w-v)*s+3*v*hstar*s*p*p)]
      if FLEX:
       mat[i,j,26:]=p*(S[js+1]-S[js])*eta*(1-eta)/4*np.array([1-tau,tau])
    if FLEX:
     mat=mat[:,:,[*range(25),26,27,25]]
    ct=np.einsum('ai,bj,ijk->abk',I3,I2,mat).reshape(-1,26+2*FLEX)
    for row in ct:add(dict(zip(keys,row[:-1])),row[-1])
  for off,k in enumerate((0,2)):
   row_shape={5*ix[k]+4:1,5*ix[k+1]+4:-1}
   if FLEX:
    row_shape[drop_indices[ip+off,js]]=-1
   add(row_shape,0)
 ip,js=np.array(nodes).T;pp=P[ip];ss=S[js]
 # outer hull of adjacent cells; use physical ratio bounds to omit impossible pairs
 i,j=np.triu_indices(n)
 sl=S[np.maximum(js-1,0)];sh=S[np.minimum(js+1,nsb)]
 pl=P[np.maximum(ip-1,0)]
 c1=1-2*al-al*sl[j]/sh[i];c2=1-2*al-al*sl[i]/sh[j]
 xMax=np.minimum(1,np.maximum(0,(1-3*pl[i])*(1-3*pl[j]))/(9*np.maximum(1e-12,pl[i]*pl[j])))
 valid=(c1>=0)&(c2>=0)&(pl[i]*sl[i]+pl[j]*sl[j]+(1-pl[i]-pl[j])*ml<=1+1e-9)
 i=i[valid];j=j[valid];c1=c1[valid];c2=c2[valid];xMax=xMax[valid]
 p,u,s,t=pp[i],pp[j],ss[i],ss[j]
 def array(xx):
  fx=(xx-1/3)**2;fy=(xx-1/3)*2/3;h=1/3+2*aa*xx+bb*(xx-1/9)+H*(fx+2*fy)
  bX=2/3*(c+q)+2*L*xx+J*fx+2*K*fy;bY=2/3*(2*e+2*g*xx-c-q*xx)-2*L-J*fy-2*K*fx;bZ=-2/3*(e+g)
  b=h-(bX+bY+2*xx*bZ)/3;U=b-(1-v)*h;V=(1+2*v)*h-b
  return s*(u*U+p*V)+t*(p*U+u*V),s*(u*bY-p*bX),t*(p*bY-u*bX)
 # Seek dual profiles; rational polygon checks are separate.
 span1=c1*c1/(c1+c2*sh[j]/sl[i]+1e-15)
 span2=c2*c2/(c2+c1*sh[i]/sl[j]+1e-15)
 floor=np.minimum(np.minimum(sl[i]/sh[j],sl[j]/sh[i]),1)
 xx=np.linspace(0,1,XX)[:,None]*xMax
 extras=[]
 if EXTRA:
  ya=[(0*c1,0*c1),(c1,-span1),(0*c1+1,0*c1-1)]
  za=[(0*c2,0*c2),(c2,-span2),(0*c2+1,0*c2-1)]
  gg=[((1+floor)*v*(1+z*z)/(2*z)+1-floor,-(1+floor)*v/(2*z)-1+floor) for z in (.5,.65,.8,.95)]
  lines=[(ya[1],ya[2]),(za[1],za[2])]+[(l,j) for k,l in enumerate(gg) for j in gg[k+1:]]
  lines.extend(((a+c,b+d),g) for a,b in ya for c,d in za for g in gg)
  extras.extend(np.clip(np.divide(q-w,b-d,out=0*xMax,where=np.abs(b-d)>1e-15),0,xMax) for (w,b),(q,d) in lines)
  xx=np.concatenate([xx,np.array(extras),np.maximum(0,xMax-(np.linspace(0,.25,15)[:,None])**2)])
 if SHARP:
  xx=np.concatenate([xx,*[np.minimum(xMax,np.arange(1,SHARP)[:,None]/SHARP-1e-9)]])
 uc=np.sqrt(1-xx); lpol=(1-uc)/2
 ct,ax,ay=array(xx)
 ux=np.minimum(1-xx,c1); uy=np.minimum(1-xx,c2)
 span1=c1*c1/(c1+c2*sh[j]/sl[i]+1e-15);span2=c2*c2/(c2+c1*sh[i]/sl[j]+1e-15)
 ux=np.minimum(ux,c1-span1*xx);uy=np.minimum(uy,c2-span2*xx)
 floor=np.minimum(np.minimum(sl[i]/sh[j],sl[j]/sh[i]),1)
 cap=np.minimum(1-xx,v*np.minimum.reduce([(1+z*z-xx)/(2*z) for z in (.5,.65,.8,.95)]))*(1+floor)+(1-xx)*(1-floor)
 ux=np.minimum(ux,cap);uy=np.minimum(uy,cap)
 vx=np.stack([0*xx,ux,0*xx,ux,np.minimum(ux,cap-uy)]); vy=np.stack([0*xx,0*xx,uy,np.minimum(uy,cap-ux),uy])
 if MODE == "optimistic":
  ts=np.linspace(0,1,NS)[:,None,None]
  vx=np.concatenate([vx,ts*ux,ts*vx[4:5]+(1-ts)*ux])
  vy=np.concatenate([vy,np.minimum(uy,cap-ts*ux),ts*uy+(1-ts)*vy[3:4]])
 if MODE == "safe":
  rys=[];rzs=[]
  discounts=[k*k*uc/(1+np.sqrt(1-k*k*xx)) for k,_ in TILT]
  for ((k,_),(kk,_)),(a,b) in zip(zip(TILT,TILT[1:]),zip(discounts,discounts[1:])):
   gap=(b-a)/(kk-k)
   for sl0,sh0,sh1,um,vm,target,target2 in ((sl[i],sh[i],sh[j],ux,uy,rys,rzs),
                                           (sl[j],sh[j],sh[i],uy,ux,rzs,rys)):
    angle=np.maximum(0,sl0*(1-gap)); z=sh1*(1+gap)
    r=z/(z+angle)
    tot=np.minimum(np.minimum(um/r,cap),np.divide(vm,1-r,out=np.full_like(um,np.inf),where=r<1))
    target.append(r*tot);target2.append((1-r)*tot)
  vx=np.concatenate([vx,np.array(rys)]);vy=np.concatenate([vy,np.array(rzs)])
 if RATIO:
  r1,r2=sl[i]/sh[j],sl[j]/sh[i]
  spread=v
  if SHARP:
   h0=np.maximum(0,np.maximum((sl[i]-sh[j])/(sl[i]+sh[j]),(sl[j]-sh[i])/(sl[j]+sh[i])))
   xlower=np.minimum(SHARP-1,np.floor(xx*SHARP+1e-9))/SHARP
   spread=np.maximum(0,v-xlower*(1-al)**2*h0**2/(2*v))
  bound=spread*np.minimum.reduce([(1+z*z-xx)/(2*z) for z in (.5,.65,.8,.95)])
  extra_y=[];extra_z=[]
  for qa,qb in ((r1,np.ones_like(r2)),(np.ones_like(r1),r2)):
   qcap=(qa+qb)*bound
   yy=np.divide(qcap-qb*cap,qa-qb,out=cap*.5,where=qa!=qb)
   for y,z in ((ux,(qcap-qa*ux)/qb),((qcap-qb*uy)/qa,uy),
               (yy,cap-yy),(bound,bound)):
    r=np.divide(y,y+z,out=np.full_like(xx,.5),where=(y+z)>0)
    r=np.clip(r,1e-12,1-1e-12)
    tot=np.minimum(np.minimum(ux/r,uy/(1-r)),cap)
    extra_y.append(r*tot);extra_z.append((1-r)*tot)
  vx=np.concatenate([vx,np.array(extra_y)])
  vy=np.concatenate([vy,np.array(extra_z)])
  high=(vx>=vy)
  den=np.where(high,r1*vx+vy,vx+r2*vy)
  numer=np.where(high,(1+r1)*bound,(1+r2)*bound)
  factor=np.divide(numer,den,out=np.ones_like(vx),where=den>0)
  factor=np.minimum(factor,1)
  vx*=factor;vy*=factor
 if SHARP:
  for theta in (.35,.55,.7,.85,1):
   xcap=np.minimum(1,np.ceil(xx*SHARP+1e-9)/SHARP)
   coef1=xcap*theta**2*sh[j]/sl[i]
   coef2=xcap*theta**2*sh[i]/sl[j]
   fact1=c1*(1-(2*theta-theta**2)*xx)
   fact2=c2*(1-(2*theta-theta**2)*xx)
   for numer, den in ((fact1,vx-coef1*vy),(fact2,vy-coef2*vx)):
    factor=np.divide(numer,den,out=np.ones_like(vx),where=den>0)
    factor=np.minimum(factor,1)
    vx*=factor;vy*=factor
 low_a,high_a=sl[i]*vx,sh[i]*vx
 low_b,high_b=sl[j]*vy,sh[j]*vy
 node_total=s*vx+t*vy
 if MODE=="optimistic":
  C=(node_total-np.hypot(uc*node_total,np.sqrt(xx)*(s*vx-t*vy)))/2
 elif MODE=="polar":
  C=lpol*node_total
 else:
  C=lpol*node_total
  best=np.zeros_like(C)
  for (tilt,_),discount in zip(TILT[1:],discounts[1:]):
   gain_a=(tilt-discount)*low_a-(tilt+discount)*high_b
   gain_b=(tilt-discount)*low_b-(tilt+discount)*high_a
   np.maximum(best,xx*np.maximum(gain_a,gain_b)/2,out=best)
  C-=best
 if ADAPT:
  gain_y=sl[i]*vx-(1-xx)*((1-al)*sl[i]+al*mh)
  gain_z=sl[j]*vy-(1-xx)*((1-al)*sl[j]+al*mh)
  C-=np.maximum(0,np.maximum(gain_y,gain_z))
 fixed=set();zz=np.zeros(D);rng=np.random.default_rng(249)
 def grow(indices,wi):
  for a,b in indices:
   k1=wi[a,b];rx=vx[k1,a,b];ry=vy[k1,a,b];key=(int(a),int(b),int(k1))
   if key in fixed:continue
   fixed.add(key);row={}
   for ident,vs in [(i[b],[1,xx[a,b],rx,t[b]]),(j[b],[1,xx[a,b],ry,s[b]])]:
    for k,f in enumerate(vs):row[5*ident+k]=row.get(5*ident+k,0)+f
   xx0=xx[a,b];cost=C[k1,a,b]
   for ident,other in [(i[b],t[b]),(j[b],s[b])]:
    row[5*ident+4]=row.get(5*ident+4,0)+.5*(cost-al*(1-xx0)*other)
   row[D-5]=cost
   add(row,ct[a,b]+ax[a,b]*rx+ay[a,b]*ry-PAD)
 limit=-3
 for it in range(80):
  va,vb,vc,vd,lam=zz[:5*n].reshape(n,5).T
  polar=zz[-5]+.5*(lam[i]+lam[j])
  ex=(vc[i]-ax)*vx+(vc[j]-ay)*vy+polar*C
  wi=ex.argmax(axis=0)
  viol=va[i]+va[j]+(vb[i]+vb[j])*xx+vd[i]*t+vd[j]*s-ct+ex.max(axis=0)-.5*al*(1-xx)*(lam[i]*t+lam[j]*s)
  mx=viol.max()
  if mx<=max(.0000001,PAD*.45) and it:break
  bad=np.argwhere(viol>-PAD*.76)
  if len(bad)>3500:
   rank=np.argpartition(-viol.ravel(),1200)[:1200]
   bad=np.concatenate([np.array(np.unravel_index(rank,viol.shape)).T,bad[rng.choice(len(bad),2000,replace=False)]])
  grow(bad,wi)
  mat=coo_matrix((val,(rows,cols)),shape=(len(bs),D)).tocsr()
  if it==10:limit=min(.0005, max(-1,zz[-1]-.0008))
  obj=np.r_[np.zeros(D-1),-1.] if limit<-.0005 else np.r_[np.resize([.013,-.005,.008,.002,.005],5*n),np.full(len(edges),.002),0.005,0.003,0,0,-.05]
  res=linprog(obj,A_ub=mat,b_ub=bs,bounds=([(-2,2)]*4+[(0,10)])*n+[(0,10)]*len(edges)+[(0,15),(0,10*NORM),(-8,0),(-8,8),(limit,8)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
  if not res.success:
   print(res.message,'iter',it,'limit',limit,flush=True)
   if limit>0:limit=-1;continue
   return
  zz=res.x
  if it>=9 and limit<-.0005 and zz[-1]<-.00010:break
  if it%5==0:print('iter',it,'margin',round(zz[-1],7),'viol',round(mx,7),'elapsed',round(time.time()-start,1),flush=True)
 ms=np.array([mx])
 print('result',v,ml,mh,npb,nsb,'margin',zz[-1],'worst',ms.max(),'time',time.time()-start,flush=True)
 if zz[-1]>0:
  file=Path(__file__).resolve().parent/'research'/('fit_%s_%s_%s_%s_%s_%s_%s_%s_%s_%s_%s.json'%(MODE,v,ml,mh,npb,nsb,SHARP,ADAPT,RATIO,ROW,FLEX))
  file.write_text(json.dumps(dict(v=v,ml=ml,mh=mh,P=P.tolist(),S=S.tolist(),nodes=nodes,coefs=np.r_[zz[:5*n],zz[-3:]].tolist(),polar=float(zz[-5]),normal=float(zz[-4]),mode=MODE,sharp=SHARP,adapt=ADAPT,ratio=RATIO,row=ROW)))
if __name__=='__main__':fit(*[float(z) for z in sys.argv[1:4]],*[int(z) for z in sys.argv[4:]])
