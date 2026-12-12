from math import sqrt
import numpy as np
from scipy.optimize import minimize
def losses(y):
    d,h,x=y
    r=sqrt(x*(1-x))
    s=d+h
    u=(1+d-sqrt((1+d)**2-4*d*(1-x)))/2
    P=(1-d*(1-2*x))
    lm=(1+2*h-d-sqrt(P*P+(d*r)**2))/2
    g=d*sqrt(3)*r/2
    m=d+(lm+g*g/lm if lm< -g else -2*g)
    return np.array([1/3,u/(2+s),min(d,u+h)/(1+2*s),(h+d*(1-2*r))/(3*s),m/(1+2*s)])
def run(x=None):
    data=[.98,.1,2/3 if x is None else x,.05]
    p=minimize(lambda v:-v[-1],data,method='SLSQP',bounds=[(.1,10),(0,3),(.50,.90) if x is None else (x,x),(.01,.1)],
       constraints=[{'type':'ineq','fun':lambda v:losses(v[:3])-v[-1]}],options={'ftol':1.e-14,'maxiter':300})
    print(p.success,'x',*(float(i) for i in p.x),'thresholds',losses(p.x[:3]),'V',1-3*min(losses(p.x[:3])))
    return p.x
if __name__=="__main__":
    for x in [None,2/3,21/32,1/1.524,1/1.6]:run(x)
