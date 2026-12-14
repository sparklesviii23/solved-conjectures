import numpy as np
from itertools import combinations
from scipy.optimize import minimize
v=(1+4*np.cos(np.pi/9))/6;a=(1-v)/3;q=v+a
def upper(y):
    y=np.array(y)
    ii,jj=np.triu_indices(3,k=1)
    def cons(t):
        delta=t**2
        b=q*y+delta
        g=(b[:,None]-a*y).clip(0)**.5
        return t[ii]*g[jj,ii]+t[jj]*g[ii,jj]-np.sqrt(a*q)*abs(y[ii]-y[jj])
    lo=np.sqrt((a*y.max()-q*y).clip(0))
    fit=minimize(lambda t:sum(t**2),lo+.21,constraints=[dict(type='ineq',fun=cons)],bounds=[(f,None)for f in lo],method='SLSQP',options={'ftol':1.e-13})
    assert min(cons(fit.x))>=-1.e-7
    return q*y+fit.x**2
def eig(d,t):
    return 1+np.cos(t+np.arange(3)*2*np.pi/3)*np.sqrt(2/3)*d
def raw(y,b,mu):
    d=np.linalg.norm(y-1)
    R=sum(b)
    D=np.prod(y)
    adj=np.roll(y,1)*np.roll(y,2)
    tau=sum(adj**2)
    E=(R*y-y*y)/2
    EB=sum(E)**2+.25*sum((E-E.mean())**2)
    return (3*tau/4+2*D*np.sqrt(3*R)*mu-EB)/d**2
def geo(z,n=9):
    t=.582; c=(1+t/2)/(1+t)**2
    return 1.5*t+c*(z-2*t*t)+(c*t**4-t**3/2)*4.5*(1-1/n)*(1-2/n)
if __name__=='__main__':
    print(geo(.375))
    for theta in [0,np.pi/6,np.pi/3]:
        print('angle',theta)
        for d in [.1,.2,.3,.4,.5,.65,.85,1.,1.1,1.22,1.4,1.6,1.75,2.,2.2,2.4]:
            y=eig(d,theta)
            if min(y)<0:break
            b=upper(y)
            print(d,np.round(b-q*y,4),'g',round(sum(b-q*y)/d**2,4),'SIC,9,8',np.round([raw(y,b,m) for m in [.6123724357,geo(.375),.6093]],4))
