"""Numerical support-function test of the two stages with extra zero sums."""
import os
os.environ['EXACT']='1'
os.environ['BOX']='1'
import affine,nested
from nested import *
def layout2(D,H,degree,M=False):
    d,h,l=affine.simple_layout(D,H,degree,M)
    ex=int(os.getenv("EX",2)) if M else 0
    return d,h,l+ex+18*(H+1)+int(M)*(H+2)
def extended(r,b,F,f,i,j,k,p,q,a,D,H,degree,M=0,mode='weight'):
    d,h,l=layout2(D,H,degree,bool(M));m=9*(H+1)
    T=np.eye(12)[::4];z=T[k]
    X=affine.simple_form(r,b,F,f,i,j,k,p,q,a,D,H,degree,M,mode)
    W=np.zeros((l+1,12));W[:len(X)-1]=X[:-1];W[-1]=X[-1]
    ex=int(os.getenv("EX",2)) if M else 0
    for ii,jj,u,v in [(i,j,p,q),(j,i,q,p)]:
        offset=len(X)-1
        for ell in range(2,2+ex):
            W[offset]-=81*u*v*(2*abs(r[ii].conj()@r[jj])**2-1)**ell*(M*z-u*T[ii]-v*T[jj])
            offset+=1
        for x,y,g,t in [(ii,k,u,a),(k,ii,a,u)]:
            fs=f[occ(x,y)]
            g0=direct(r,b,x,y,g,t,H)
            term=9*u*(9*v*fs-9*g0/7)
            W[offset:offset+m]+=term[:m]
            offset+=m
        angle=abs(r[ii].conj()@r[k])**2
        if M:
            V=9*v*T[jj]-9/7*(M*z-u*T[ii])
            W[offset:offset+H+2]+=np.stack([9*u*(2*angle-1)**l0*V for l0 in range(H+2)])
    return W
nested.form=extended
nested.layout=layout2
original=nested.make_pool
def newpool(a,G,N,D,H,degree,M,v,mode,seed=42):
    P=original(a,G,N,D,H,degree,M,v,mode,seed)
    if M:
        d=affine.simple_layout(D,H,degree,True)[-1];E=int(os.getenv("EX",2))
        rs=list(grid(np.random.default_rng(seed),int(os.getenv('RAND',0))))
        for so,W,ix,labels,data in P:
            if labels==[-1]:
                r=rs[ix]
                for i,j,k in perms:
                    x=abs(r[i].conj()@r[j])**2
                    W[0,d:d+E,4*k]+=(2*x-1)**np.arange(2,2+E)
    return P
nested.make_pool=newpool
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:8]),*map(float,sys.argv[8:10]),*sys.argv[10:])
