from pathlib import Path
from itertools import product
import sys,json,time
import numpy as np
from scipy.sparse import coo_matrix,vstack
from scipy.optimize import linprog
from math import comb
from simulator import score
rdir=Path(__file__).resolve().parents[2]/'joint-certificates/qutrit-moments'
sys.path.insert(0,str(rdir))
from fit_stars import data,enhanced
from check import parameters,STAR
origin=np.array(parameters(STAR)[:10],float)
w=2*origin[2]/3-4*origin[3]/9+2*origin[4]/9+2*origin[6]/3
hstar=1/3+2*origin[0]+8*origin[1]/9+4*origin[7]/3
wgrad=np.array([0,0,2/3,-4/9,2/9,0,2/3,0,0,0]);hgrad=np.array([2,8/9,0,0,0,0,0,4/3,0,0])


def basis(n):
 return np.linalg.inv([[comb(n,i)*x**i*(1-x)**(n-i) for i in range(n+1)] for x in np.linspace(0,1,n+1)])
def fit(v,ml,mh,npb=9,nsb=6):
 start=time.time();al=(1-v)/3;R=3/(1-v)-2
 P=np.linspace(0,1/3,npb+1);S=np.geomspace(ml,mh*R,nsb+1);maxs=len(S)
 nodes=[];idx={};cells=[]
 for ip in range(npb):
  for js in range(nsb):
   pl,pr=P[ip:ip+2];sl,sr=S[js:js+2]
   if sr<(1-v)/(v*(2-3*pl)) or sl>min((1+2*v)/(1-v+3*v*pl),ml+(1-ml)/pl if pl else 100):continue
   for ii,jj in product(range(ip,ip+2),range(js,js+2)):
    if (ii,jj) not in idx:idx[ii,jj]=len(nodes);nodes.append((ii,jj))
   cells.append((ip,js))
 n=len(nodes);D=5*n+14
 rows=[];cols=[];val=[];bs=[]
 def add(rr,b):
  m=len(bs);bs.append(b)
  for k,z in rr.items():
   if abs(z)>1e-12:rows.append(m);cols.append(k);val.append(z)
 # label row constraint in p and s with exact Bernstein degrees for family
 I3=basis(3);I2=basis(2)
 for ip,js in cells:
  ix=[idx[ip+a,js+b] for a,b in product(range(2),repeat=2)];keys=[5*i+d for i in ix for d in range(5)]+list(range(D-14,D))
  mat=np.zeros((4,3,35))
  for i,tau in enumerate(np.linspace(0,1,4)):
   for j,eta in enumerate(np.linspace(0,1,3)):
    p=(1-tau)*P[ip]+tau*P[ip+1];s=(1-eta)*S[js]+eta*S[js+1]
    interp=np.outer([1-tau,tau],[1-eta,eta]).flatten()
    mat[i,j,:20]=np.outer(interp,[-3*p*(1-p),-3*p*(1/3-p),-p,-3*p*(1-p*s),-p*(al*s-(.5-al)*mh)]).flatten()
    mat[i,j,20:30]=-p*s*(wgrad+3*v*p*p*hgrad)
    mat[i,j,30:]=[-p*(2*al-v*mh/3),1-9*p,p*(s-1),p,p*((w-v)*s+3*v*hstar*s*p*p)]
  ct=np.einsum('ai,bj,ijk->abk',I3,I2,mat).reshape(-1,35)
  for row in ct:add(dict(zip(keys,row[:-1])),row[-1])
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
 def array(xx,par):
  aa,bb,c,e,q,g,L,H,J,K=par
  fx=(xx-1/3)**2;fy=(xx-1/3)*2/3;h=1/3+2*aa*xx+bb*(xx-1/9)+H*(fx+2*fy)
  bX=2/3*(c+q)+2*L*xx+J*fx+2*K*fy;bY=2/3*(2*e+2*g*xx-c-q*xx)-2*L-J*fy-2*K*fx;bZ=-2/3*(e+g)
  b=h-(bX+bY+2*xx*bZ)/3;U=b-(1-v)*h;V=(1+2*v)*h-b
  return s*(u*U+p*V)+t*(p*U+u*V),s*(u*bY-p*bX),t*(p*bY-u*bX)
 # Seek dual profiles; rational polygon checks are separate.
 span1=c1*c1/(c1+c2*sh[j]/sl[i]+1e-15);span2=c2*c2/(c2+c1*sh[i]/sl[j]+1e-15)
 floor=np.minimum(np.minimum(sl[i]/sh[j],sl[j]/sh[i]),1)
 ya=[(0*c1,0*c1),(c1,-span1),(0*c1+1,0*c1-1)]
 za=[(0*c2,0*c2),(c2,-span2),(0*c2+1,0*c2-1)]
 gg=[((1+floor)*v*(1+z*z)/(2*z)+1-floor,-(1+floor)*v/(2*z)-1+floor) for z in (.5,.65,.8,.95)]
 lines=[(ya[1],ya[2]),(za[1],za[2])]+[(l,j) for k,l in enumerate(gg) for j in gg[k+1:]]
 lines.extend(((a+c,b+d),g) for a,b in ya for c,d in za for g in gg)
 extra=[np.clip(np.divide(q-w,b-d,out=0*xMax,where=np.abs(b-d)>1e-15),0,xMax) for (w,b),(q,d) in lines]
 xx=np.concatenate((np.linspace(0,1,101)[:,None]*xMax,np.stack(extra),np.maximum(0,xMax[None,:]-(np.linspace(0,.3,20)[:,None])**2)))
 uc=np.sqrt(1-xx); lpol=(1-uc)/2
 ct,ax,ay=array(xx,origin)
 ux=np.minimum(1-xx,c1-span1*xx);uy=np.minimum(1-xx,c2-span2*xx)
 cap=np.minimum(1-xx,v*np.minimum.reduce([(1+z*z-xx)/(2*z) for z in (.5,.65,.8,.95)]))*(1+floor)+(1-xx)*(1-floor)
 ux=np.minimum(ux,cap);uy=np.minimum(uy,cap)
 vx=np.stack([0*xx,ux,0*xx,ux,np.minimum(ux,cap-uy)]); vy=np.stack([0*xx,0*xx,uy,np.minimum(uy,cap-ux),uy])
 cart=np.arange(len(i))
 fixed=set();zz=np.zeros(D);rng=np.random.default_rng(249)
 def grow(indices,wi):
  if not len(indices):return
  a0,b0=indices.T
  kk=wi[a0,b0]
  inputs=(v,xx[a0,b0],p[b0],u[b0],s[b0],t[b0],vx[kk,a0,b0],vy[kk,a0,b0])
  ref=score(np.zeros(10),*inputs)
  ds=np.array([score(vv,*inputs)-ref for vv in np.eye(10)])
  for index,(a,b) in enumerate(indices):
   k1=wi[a,b];rx=vx[k1,a,b];ry=vy[k1,a,b];key=(int(a),int(b),int(k1))
   if key in fixed:continue
   fixed.add(key);row={}
   for ident,vs in [(i[b],[1,xx[a,b],rx,t[b]]),(j[b],[1,xx[a,b],ry,s[b]])]:
    for k,f in enumerate(vs):row[5*ident+k]=row.get(5*ident+k,0)+f
   xx0=xx[a,b];cost=lpol[a,b]*(rx*s[b]+ry*t[b])
   for ident,other in [(i[b],t[b]),(j[b],s[b])]:
    row[5*ident+4]=row.get(5*ident+4,0)+.5*(cost-al*(1-xx0)*other)
   for k in range(10):
    row[D-14+k]=-ds[k,index]
   row[D-4]=cost
   add(row,base_ct[a,b]+base_ax[a,b]*rx+base_ay[a,b]*ry-0.00006)
 base_ct,base_ax,base_ay=ct,ax,ay
 grid,mats=data()
 # constrain each chosen ternary effect to be positive over physical input Grams
 def cut(mat,vec):
  vals=np.einsum('i,kij,j->k',vec.conj(),mat,vec).real
  add({D-14+k:-vv for k,vv in enumerate(vals)},1/3+vals@origin-.0005)
 def psdcuts(theta,local=False):
  par=theta+origin
  vals,vec=np.linalg.eigh(np.einsum('k,nkij->nij',par,mats))
  select=np.argsort(vals[:,0])
  for j in select[:120]:
   if vals[j,0]+1/3>.0015:break
   cut(mats[j],vec[j,:,0])
  if local:
   from scipy.optimize import minimize
   pts=[]
   for j in select[:600]:
    if all(np.linalg.norm(grid[j]-pt)>.25 for pt in pts):pts.append(grid[j])
    if len(pts)==7:break
   for pt in pts:
    fun=lambda z:np.linalg.eigvalsh(np.einsum('k,kij->ij',par,enhanced(*z)))[0]+1/3
    opt=minimize(fun,pt,method='Nelder-Mead',bounds=[(0,1)]*4,options={'maxiter':90})
    mat=enhanced(*opt.x)
    _,vec=np.linalg.eigh(np.einsum('k,kij->ij',par,mat))
    if opt.fun<.00047:cut(mat,vec[:,0])
  return vals[select[0],0]+1/3
 limit=-3
 for it in range(80):
  va,vb,vc,vd,lam=zz[:5*n].reshape(n,5).T
  eig=psdcuts(zz[-14:-4],it>=7 and it%2==1)
  ct,ax,ay=array(xx,origin+zz[-14:-4])
  polar=zz[-4]+.5*(lam[i]+lam[j])
  ex=(vc[i]-ax+polar*lpol*s)*vx+(vc[j]-ay+polar*lpol*t)*vy
  wi=ex.argmax(axis=0)
  viol=va[i]+va[j]+(vb[i]+vb[j])*xx+vd[i]*t+vd[j]*s-ct+ex.max(axis=0)-.5*al*(1-xx)*(lam[i]*t+lam[j]*s)
  mx=viol.max()
  if mx<=.000015 and it>12 and eig>.00046 and it%2==0:break
  bad=np.argwhere(viol>-.000024)
  if len(bad)>3500:
   rank=np.argpartition(-viol.ravel(),1200)[:1200]
   bad=np.concatenate([np.array(np.unravel_index(rank,viol.shape)).T,bad[rng.choice(len(bad),2000,replace=False)]])
  grow(bad,wi)
  mat=coo_matrix((val,(rows,cols)),shape=(len(bs),D)).tocsr()
  if it==8:limit=min(.001, max(-1,zz[-1]-.002))
  obj=np.r_[np.zeros(D-1),-1.] if limit<-.0005 else np.r_[np.resize([.013,-.005,.008,.002,.005],D-14),np.zeros(10),0.005,0,0,-.05]
  res=linprog(obj,A_ub=mat,b_ub=bs,bounds=([(-2,2)]*4+[(0,10)])*n+[(-.45,.45)]*10+[(0,15),(-8,0),(-8,8),(limit,8)],method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-8,'dual_feasibility_tolerance':1e-8})
  if not res.success:
   print(res.message,'iter',it,'limit',limit,flush=True)
   if limit>0:limit=-1;continue
   return
  zz=res.x
  if it>=7 and limit<-.0005 and zz[-1]<-.00005:break
  if it%5==0:print('iter',it,'margin',round(zz[-1],7),'viol',round(mx,7),'elapsed',round(time.time()-start,1),flush=True)
 ms=np.array([mx])
 print('result',v,ml,mh,npb,nsb,'margin',zz[-1],'worst',ms.max(),'time',time.time()-start,flush=True)
 if zz[-1]>0:
  file=Path(__file__).parent/('new_%s_%s_%s.json'%(v,ml,mh))
  file.write_text(json.dumps(dict(v=v,ml=ml,mh=mh,P=P.tolist(),S=S.tolist(),nodes=nodes,params=(origin+zz[-14:-4]).tolist(),coefs=np.r_[zz[:-14],zz[-3:]].tolist(),polar=float(zz[-4]))))
if __name__=='__main__':fit(*[float(z) for z in sys.argv[1:4]],*[int(z) for z in sys.argv[4:]])
