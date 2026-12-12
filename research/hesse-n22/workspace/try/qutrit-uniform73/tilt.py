"""Numerical tilt with endpoint covariance charge."""
import numpy as np
def angle(s,t,K):
    k=np.clip((s-t)/(s+t)*K,-.98,.98)
    d=np.ceil(10**9*(1-np.sqrt(1-k*k)))/10**9
    return k,d
def cost(xx,uc,s,t,sl,sh,tl,th,K):
    def one(a,b,low,high):
        k,d=angle(a,b,K)
        kp,dp=angle(high,b,K)
        km,dm=angle(low,b,K)
        r=np.maximum((high-a)*(kp-k+np.maximum(0,d-dp)),(a-low)*(k-km+np.maximum(0,dm-d)))/4
        return xx*.5*((k-uc*d)*a-r)
    return one(s,t,sl,sh),one(t,s,tl,th)
