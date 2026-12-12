import numpy as np
from scipy.optimize import brentq
n=1500
c0=np.linspace(0,1/3,n+1)
a0=np.linspace(1/3,2/3,n+1)
a,c=np.meshgrid(a0,c0)
b=1-a-c
t=a*a+b*b+c*c
m=(t<=.5+1e-10)&(a>=b-1e-10)&(b>=c-1e-10)
a,b,c,t=[u[m] for u in (a,b,c,t)]
det=a*b*c
for U in [.94280904158,.942,.94,.938,.936,.934,.93,.925,.92,.915,.91,.905,.9]:
    K=2.25*U*U
    w=(12*(1-U))**.5
    k=w/brentq(lambda z:z*z+2-K+w*z-2*(1-(K-w*z)/3)**1.5,0,1)
    t2=1-U*U/2
    ell=.1
    L=(.5**.5+(.5-ell)**.5+ell**.5)**2/3
    r=(ell/(1-ell))**2
    th=min((t2-r)/(1-r),1-.5*(1-(1-U)*L)**2)
    B=.5-((th-.5)/2)**.5
    B4=.5-np.sqrt(max(0,2-K)/8)
    worst=np.minimum(b,a-(b-c)*c/np.maximum(a-b,1e-10))
    fail=(worst<B)&(b<B4)
    print('U',U,'k',round(k,5),'B',round(B,6),'4',round(B4,5),'active',sum(fail))
    for j in [5,6,7,8]:
        gap=3*(1-t)*j/(j-1)+6*k*det*j*j/((j-1)*(j-2))-K
        i=np.argmin(np.where(fail,gap,9))
        if gap[i]<0 and fail[i]:
            print(' failed',j,round(gap[i],7),round(a[i],7),round(b[i],7),round(c[i],7),round(t[i],7),round(det[i],7))
