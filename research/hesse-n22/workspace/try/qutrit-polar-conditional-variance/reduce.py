from mean import *
def co(U,w,lam=1):
 d=U*w*w
 s=2*U*w-U*(U-6)/4
 r=.25+s/3
 g=(U-3)/2
 den=(g-w)**2
 L=2-2*r
 t=d-1+5*r-4*r*r
 A=(d+L*w+w*w)/den; A1=w/den
 b=(2*d*r+w*t)/den
 a=a0;c=a0/4-b0
 p=d-w*w*(g+L+U*w)**2/den;p1=-2*w*w*(g+L+U*w)/den;p2=-w*w/den
 f=A*t-b*L-a*(d-.25+s-2*r*r)-c*L;f1=((d+w*w)*(4*r-1)+d*(L-2*r))/den-2*a*r-c;f2=p2+2*a
 l=p-d*(1-T/9)
 q=A*t-b*L;q1=f1+2*a*r+c
 const=p*p-q*q+f*f+4*d*((a*a-2*a*A)*r*r-c*c-2*c*(b-A*r))+lam*l*l
 var=p1*p1-q1*q1+2*p2*(p-q)+f1*f1+2*f*(f2-3*a)+4*d*(-.5*(a*a-2*a*A)+2*a*A1*r+c*A1)+lam*(p1*p1+2*l*p2)
 skew=2*p2*(p1-q1)+2*f1*f2-8*d*a*A1+2*lam*p1*p2
 sq=1.5*f2*f2-6*a*f2+9*a*a+lam*1.5*p2*p2
 return const,var,skew,sq
def test():
 t=np.vstack(list(data(6000)))
 v=t[:,2];U,w=t[:,5:7].T
 h=np.prod(t[:,7:]-t[:,7:].mean(1)[:,None],axis=1)
 f,b,c,d=co(U,w)
 print('error',abs(f+v*b+h*c+d*v*v-t[:,0]-t[:,1]).max())
if __name__=='__main__':
 test()
 rng=np.random.default_rng(42)
 U=rng.uniform(3.01,9,80000)
 w=rng.uniform(0,(U-3)**2/(12*U))
 D,s,_,*_,rem=pars(U,w,.25);r=.25+s/3
 ok=((D-.25+s)**2<=4*r**3)&(r<=1)
 print(ok.sum())
 U,w,D,s,r,rem=[a[ok] for a in (U,w,D,s,r,rem)]
 f,b,c,d=co(U,w)
 # V<= 2r^2, 2(1-r)^2; skew/V in [-r/2,(1-r)/2]
 cap=np.minimum(2*r*r,2*(1-r)**2)
 for typ in range(3):
    if typ==1:cap=np.minimum(cap,2*r**2-(D-.25+s)**2/(2*r))
    if typ==2:cap=np.minimum(cap,2*r**2-2*((D-.25+s)**2/4)**(2/3))
    hi=f+cap*(b+d*cap+np.maximum(-c*np.minimum(r/2,np.sqrt(cap/2)),c*np.minimum((1-r)/2,np.sqrt(cap/2))))
    X=np.block([[0*s,cap],[rem,rem],[s*s,s*s]]).T
    y=np.r_[f,hi]
    z=X.sum(1)
    for k in [.1,.25]:
        p=linprog([1/3,k,1],-X/z[:,None],-y/z,bounds=(0,None),method='highs')
        print(typ,k,p.x,p.fun)
        idx=np.where(p.ineqlin.marginals<0)[0]%len(U)
        print(np.stack([U,w,r,cap,c],axis=1)[idx])
 print('Hesse',co(T,w0))
