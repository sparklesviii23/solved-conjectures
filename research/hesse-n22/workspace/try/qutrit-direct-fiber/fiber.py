"""Necessary constraints from the plane difference and the mean normal direction."""
import os
import numpy as np
def clip(x,s,t,L):
    # Clip rectangles [0,s]x[0,t]. Shapes are (pair,overlap). Return vertices and mask.
    y0=s+0*x;z0=t+0*x;a0=0*x
    Y=np.stack([a0,y0,y0,a0],axis=-1).reshape(-1,4)
    Z=np.stack([a0,a0,z0,z0],axis=-1).reshape(-1,4)
    cnt=np.full(len(Y),4)
    def col(v):return (v+0*x).reshape(-1,1)
    for p,q,b in L:
        w=col(p)*Y+col(q)*Z-col(b)
        w=np.where(abs(w)<1e-12,0,w)
        j=np.arange(Y.shape[1])[None];prev=np.where(j>0,j-1,(cnt-1)[:,None])
        mask=j<cnt[:,None]
        h=(w<=0)&mask;wp=np.take_along_axis(w,prev,axis=1)
        cross=((wp>0)!=(w>0))&mask
        new=np.cumsum(h.astype(int)+cross,axis=1)
        cnt=new[:,-1];dim=max(1,cnt.max())
        a=np.zeros((len(cnt),dim));c=np.zeros_like(a)
        i,j=np.nonzero(cross)
        k=prev[i,j];l=new[i,j]-1-h[i,j]
        r=w[i,j]/(w[i,j]-wp[i,j])
        a[i,l]=Y[i,j]+r*(Y[i,k]-Y[i,j]);c[i,l]=Z[i,j]+r*(Z[i,k]-Z[i,j])
        i,j=np.nonzero(h)
        a[i,new[i,j]-1]=Y[i,j];c[i,new[i,j]-1]=Z[i,j]
        Y,Z=a,c
    for j in range(Y.shape[1]):
        Y[:,j]=np.where(j<cnt,Y[:,j],Y[:,0]);Z[:,j]=np.where(j<cnt,Z[:,j],Z[:,0])
    Y=Y.T.reshape(-1,*x.shape);Z=Z.T.reshape(-1,*x.shape)
    return Y,Z,cnt.reshape(x.shape)
def qcost(x,A,B):
    return .5*(A+B-np.sqrt((1-x)*(A+B)**2+x*(A-B)**2))
def tangent(x,r):
    u=1-x
    t=np.sqrt(u+x*r*r)
    l=.5*(1-(u+x*r)/np.maximum(1e-16,t));h=.5*(1-(u-x*r)/np.maximum(1e-16,t))
    return l,h
def poly(g,levels=7):
    x=g.x;u=1-x
    p,q=g.p[g.i,None],g.p[g.j,None]
    s,t=g.s[g.i,None],g.s[g.j,None]
    al=g.al;v=g.v
    K=(1-2*al)*s-al*t;J=(1-2*al)*t-al*s
    D=np.sqrt(np.maximum(0,u*u*(K-J)**2+4*u*K*J))
    A=np.minimum(u*s,(u*(K-J)+D)/2)
    B=np.minimum(u*t,(u*(J-K)+D)/2)
    low=u*(s-t-K);high=u*(s-t+J);tot=v*np.sqrt(u)*(s+t)
    L=[(1,0,A),(0,1,B),(1,-1,high),(-1,1,-low),(1,1,tot)]
    # det(KI-A+B)>=0 iff a<=K-K^2*x/(K+b). Tangent parametrized by k=K/(K+b).
    if not os.getenv('NODET'):
        for r in np.linspace(0,1,levels+1)[1:]:
            w=1-x*(2*r-r*r)
            L.extend([(1,-r*r*x,w*K),(-r*r*x,1,w*J)])
    if not os.getenv('NONORMAL'):
        w=1-p-q;U=1-p*s-q*t
        a=(1-al)*w-1/3
        bound=np.where(a>=0,a*U/(w*w),a*g.lo/w)
        target=u*(al*(s+t)-bound)
        for r in np.linspace(-1,1,2*levels+1):
            l,h=tangent(x,r)
            L.append((-l,-h,-target))
    Y,Z,cnt=clip(x,u*s,u*t,L)
    # The polygon is stored counterclockwise, padded with the first vertex.
    g.y=Y/s;g.z=Z/t
    g.valid=cnt>0;g.cnt=cnt
    g.Q=qcost(x,Y,Z)
    g.ty,g.tz=Y,Z
    return g
def maximum(g,a,b,c,w):
    # maximize a+b*y+c*z+w*Q over polygon edges.
    x=g.x;s,t=g.s[g.i,None],g.s[g.j,None]
    Y,Z=g.ty,g.tz
    b=b/s;c=c/t
    U=Y+Z;V=Y-Z
    dx=np.roll(Y,-1,0)-Y;dy=np.roll(Z,-1,0)-Z
    du,dv=dx+dy,dx-dy
    v=a+b*Y+c*Z+w*g.Q
    if not os.getenv('VERTICES'):
        # Q=(U-sqrt((1-x)*U^2+x*V^2))/2
        # along each chord the only interior candidate solves slope=(f*t+e)/sqrt(f*t^2+2*e*t+d).
        slope=du+2*(b*dx+c*dy)/np.maximum(1e-14,w)
        f=(1-x)*du*du+x*dv*dv;e=(1-x)*U*du+x*V*dv
        determinant=x*(1-x)*(U*dv-V*du)**2
        root=-e+slope*np.sqrt(determinant/np.maximum(1.e-28,f-slope*slope))
        u=np.where((f>slope*slope)&(w>1e-12)&(root>=0)&(root<f),root/np.maximum(1e-25,f),0.)
        H=Y+u*dx;J=Z+u*dy
        val=a+b*H+c*J+w*qcost(x,H,J)
        mask=val>v
        Y=np.where(mask,H,Y);Z=np.where(mask,J,Z)
        v=np.maximum(val,v)
    h=v.argmax(0);ind=h,np.arange(x.shape[0])[:,None],np.arange(x.shape[1])[None]
    return np.where(g.valid,v[ind],-1e9),Y[ind]/s,Z[ind]/t,qcost(x,Y[ind],Z[ind])
