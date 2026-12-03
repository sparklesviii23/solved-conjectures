"""Search a symmetric two-type Gram relaxation, using the same signed strategy scores."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import differential_evolution
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'qutrit-075/verify_qutrit_075.pyz'))
from pairs import polynomials
v=.715;alpha=(1-v)/3;beta=(1-.81649)/2
raw,h,bx,by,U,V=polynomials(F('.715'));raw=float(raw);h=float(h)
bx,by,U,V=[np.array(t,float) for t in (bx,by,U,V)]
def fx(g,x):return (g[2]*x+g[1])*x+g[0]
def score(y,k,details=False,full=True):
    m,u,x,l,r=y
    n=(k,9-k);w=(u,(1-k*u)/(9-k));s=(m,(1-k*u*m)/(1-k*u))
    def diag(off,t,b):return ((1/3-(w[t] if b else 0))-n[1-t]*w[1-t]*off)/((n[t]-1)*w[t])
    X=(diag(x,0,1),x,diag(x,1,1));p=(diag(l,0,0),l,r,diag(r,1,0))
    constraints=[w[1],1/3-w[1],.715*m*(2-3*u)-(1-v), (3/(1-v)-2)*m-s[1]]
    for i,q in enumerate(p):
        z=X[(0,1,1,2)[i]]
        constraints.extend((q,1-z-q,z,1-z,(1-3*w[i//2])*(1-3*w[i%2])-9*w[i//2]*w[i%2]*z))
    violations=lambda: sum(np.maximum(-a,0) for a in constraints)
    # Mean Gram of the two class barycenters and its inverse on their span.
    aa=(1+(n[0]-1)*X[0])/n[0];bb=(1+(n[1]-1)*X[2])/n[1]
    det=aa*bb-x*x;constraints.append(det)
    det=np.maximum(det,1e-6)
    ca=(1-1/n[0])*p[0];cb=(1-1/n[1])*p[3]
    iz=(0,1,1,2)
    Z0=(bb*ca*ca-2*x*ca*l+aa*l*l)/det
    Z1=(bb*ca*r-x*(ca*cb+l*r)+aa*l*cb)/det
    Z2=(bb*r*r-2*x*r*cb+aa*cb*cb)/det
    va=p[0]**2/np.maximum(1-X[0],.0001);vb=p[3]**2/np.maximum(1-X[2],.0001)
    d=((1-Z0-(1-1/n[0])*va)/2,(1-Z2-(1-1/n[1])*vb)/2)
    Z=(Z0-va/n[0],Z1,Z2-vb/n[1])
    if full:
        constraints.extend([d[0],.25-d[0],d[1],.25-d[1]])
    star=raw-v;cp=[];pl=[];un=2*alpha-v*m/3
    for i in range(2):
        star+=3*v*h*n[i]*w[i]**3*s[i];ci=alpha*s[i];pi=ci
        default=(alpha-.5)*s[i]
        for j in range(2):
            t=i+j;z=X[t];g=p[2*i+j];f=p[2*j+i];W=(n[j]-int(i==j))*w[j]
            a,b=s[i]*g,s[j]*f;t1=s[i];t2=s[j];diff=(1-z)*(a+b)**2+z*(a-b)**2
            c=(a+b-np.sqrt(np.maximum(diff,0)))/2
            ci=ci+1.5*W*(alpha*(1-z)*t2-c)
            un-=1.5*n[i]*w[i]*W*c
            default=np.maximum(default,(alpha-.5)*s[j]+b/2)
            switch=(alpha-beta)*(1-z)*(t1-t2)-.81649*a+((1-beta)*z-beta)*b
            pi=pi+3*W*((alpha-beta)*(1-z)*t2+(beta-(1-beta)*z)*b+np.maximum(switch,0))
            star+=3*n[i]*w[i]*s[i]*W*(w[j]*fx(U,z)+w[i]*fx(V,z)+(w[j]*fx(by,z)-w[i]*fx(bx,z))*g)
            K=t1-alpha*(2*t1+t2)
            constraints.extend((K-g*t1, (K+t2-t1)*(1-z)+a-b,
                                K*K*(1-z)+K*(b-a)-a*b))
            if full:
                constraints.extend([g*(1-z-g)-d[i]*(1-z)**2,
                                    f*(1-z-f)-d[j]*(1-z)**2,Z[t]])
                mid=t1*t1*d[i]+t2*t2*d[j]-t1*t2*(1-Z[t])
                constraints.extend([3*K*K+2*K*(t2-t1)+mid,
                                    K**3+K*K*(t2-t1)+K*mid+t1*t1*d[i]*b-t2*t2*d[j]*a])
        cp.append(ci+default);pl.append(pi)
    vals=(star,*cp,*pl,un)
    return (vals,violations()) if details else np.maximum.reduce(vals)+20*violations()
if __name__=='__main__':
    for full in (False,True):
        for k in (2,3,4,5,6,7):
            res=differential_evolution(lambda y:score(y,k,full=full),[(.321,.659),(.02,min(.33,.96/k)),(.01,.75),(.005,.95),(.005,.95)],seed=515+k,maxiter=350,popsize=12,vectorized=True,updating='deferred',polish=True,tol=2e-5)
            print(full,k,res.fun,list(res.x),score(res.x,k,True,full),flush=True)
