import sys,numpy as np
from sym import *
from scipy.optimize import linprog
Z,P=grid(190,110); S=np.sin(np.arccos(Z))
def E_of(c,nm): _,T,Q=funcs(Z,P,nm); a,b=T@c,Q@c; n=np.hypot(a,b); return (a/n,b/n)
def lp(E,nm):
    _,T,Q=funcs(Z,P,nm); A=E[0][:,None]*T+E[1][:,None]*Q
    r=linprog(np.r_[np.zeros(len(nm)),-1],A_ub=np.c_[-A,S],b_ub=np.zeros(len(Z)),bounds=[(-1,1)]*len(nm)+[(None,None)],method='highs'); c=r.x[:-1]; 
    n=np.hypot(T@c,Q@c); return c,r.x[-1],(n/S).min()
def imp(E,nm,it=30):
    c,m,mm=lp(E,nm)
    if m<1e-7: return None
    for k in range(it):
        E=E_of(c,nm); c2,m2,mm2=lp(E,nm)
        if m2<m*1.003: break
        c,m,mm=c2,m2,mm2
    return c,m,mm,E_of(c,nm)
# start from Gomboc direction
h=1e-5; c0=.27823892925; th=np.arccos(Z); g1=(gom(np.cos(th+h),P,c0)-gom(np.cos(th-h),P,c0))/(2*h); g2=(gom(Z,P+h,c0)-gom(Z,P-h,c0))/(2*h)/S; ng=np.hypot(g1,g2); E=(g1/ng,g2/ng)
