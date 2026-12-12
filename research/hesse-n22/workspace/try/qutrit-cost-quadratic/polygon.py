"""Enumerate all intersections of nonparallel pairs of the seven bounding lines."""
import numpy as np
def polygon(g):
    x=g.x;u=1-x
    s,t=g.s[g.i,None],g.s[g.j,None]
    a=g.al
    K=(1-2*a)*s-a*t;J=(1-2*a)*t-a*s
    D=np.sqrt(np.maximum(0,u*u*(K-J)**2+4*u*K*J))
    A=np.minimum(u*s,(u*(K-J)+D)/2)
    B=np.minimum(u*t,(u*(J-K)+D)/2)
    low=u*(s-t-K);high=u*(s-t+J);tot=g.v*np.sqrt(u)*(s+t)
    L=[(-1,0,0*x),(1,0,A),(0,-1,0*x),(0,1,B),(1,-1,high),(-1,1,-low),(1,1,tot)]
    Y=[];Z=[];V=[]
    for j,(a,b,c) in enumerate(L):
        for d,e,f in L[:j]:
            k=a*e-d*b
            if not k:continue
            y=(c*e-b*f)/k;z=(a*f-c*d)/k
            valid=(y>=-1e-10)&(z>=-1e-10)&(y<=A+1e-10)&(z<=B+1e-10)&(y+z<=tot+1e-10)&(y-z>=low-1e-10)&(y-z<=high+1e-10)
            if np.any(valid):Y.append(y/s);Z.append(z/t);V.append(valid)
    Y=np.array(Y);Z=np.array(Z);V=np.array(V)
    r=V.argmax(0),np.arange(len(s))[:,None],np.arange(x.shape[-1])[None]
    g.y=Y=np.where(V,Y,np.where(V.any(axis=0),Y[r],0))
    g.z=Z=np.where(V,Z,np.where(V.any(axis=0),Z[r],0))
    k=(s-t)/(s+t);d=1-np.sqrt(1-k*k)
    g.Q=(1-np.sqrt(u))*.5*(s*Y+t*Z)-x*.5*(k*(s*Y-t*Z)-d*np.sqrt(u)*(s*Y+t*Z))
    g.valid=V.any(axis=0)
    return g
