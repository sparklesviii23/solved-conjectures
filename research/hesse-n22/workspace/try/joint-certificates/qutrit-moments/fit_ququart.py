"""Numerical proposal only, including centered two-edge trees."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, minimize
from scipy.stats import qmc
import json,sys
from fit import matrix
root=Path(__file__).resolve().parent
def enhanced(t,r,s,w):
    t,r,s,w=np.broadcast_arrays(t,r,s,w)
    c=2*w-1; phase=c+2j*np.sqrt(w*(1-w))
    raw=matrix(t,r,s,c).astype(complex)
    raw[...,0,:,:]+=np.eye(3)/4;raw[...,1,:,:]+=(1/9-1/16)*np.eye(3)
    var=(matrix(t,r,s,1)-matrix(t,r,s,-1))[..., :,0,1]/2
    raw[..., :,0,1]+=var*(phase-c)[...,None]
    raw[..., :,1,0]=raw[..., :,0,1].conj()
    p=np.stack((r,(1-r)*s,(1-r)*(1-s)),axis=-1)
    rt=np.sqrt(p); X=rt[...,None,:]*rt[..., :,None]
    T=np.stack((1+t,1-t,0*t),axis=-1)
    G=(p*T).sum(-1)/2-1/4
    f=G*G-(1-t*t)*p[...,0]*p[...,1]*w
    u=G*(t*t-1/4)
    I=np.eye(3); TT=I*T[...,None,:]
    g=f+2*u
    C=f[...,None,None]*X-.5*u[...,None,None]*TT
    L=2*u[...,None,None]*X-f[...,None,None]*TT
    C=C.astype(complex)
    off=-.25*(t*t-1/4)*(1-t*t)*np.sqrt(p[...,0]*p[...,1])*(1+phase)
    C[...,0,1]+=off;C[...,1,0]+=off.conj()
    for mat in (C,L):mat-=I*(mat.trace(axis1=-2,axis2=-1)/3)[...,None,None]
    return np.concatenate((raw,np.stack((g[...,None,None]*I,C,L),axis=-3)),axis=-3)
def data():
    core=qmc.Sobol(4,scramble=True,seed=31).random_base2(12)
    zz=[core]
    for ax in range(4):
        for b in (0,1):
            part=core[:512].copy();part[:,ax]=b;zz.append(part)
            for bx in range(ax+1,4):
                for b2 in (0,1):
                    p=part[:100].copy();p[:,bx]=b2;zz.append(p)
    grid=np.concatenate(zz)
    return grid,enhanced(*grid.T)
def main(v,iteration=70):
    grid,poly=data()
    x=np.linspace(0,1,601);singleton=enhanced(1,x,0,1)
    hs=np.stack((2*x+1/4,x-1/16,0*x,0*x,0*x,0*x,0*x,(x-1/4)**2+3*(x-1/4)/2,0*x,0*x),axis=-1)
    rep=3*hs[...,None,None]*np.eye(3)-singleton
    w=np.array([0,0,1/2,-1/4,1/8,0,3/8,0,0,0]); h=np.array([9/4,15/16,0,0,0,0,0,27/16,0,0])
    R=4/(1-v)-3
    rows=[];rhs=[]
    for ss in (1,R):
        for p in np.linspace(0,1/4,301):
            a=np.zeros(16);a[:10]=w*p+3*v*p**3*h
            a[10:13]=v*np.array([3*(p*p-p**3),3*p*p/4-3*p**3,3*p/16-3*p**3])
            a[13]=p*3/32;a*=ss;a[14:]=[1/16-p,-1];rows.append(a);rhs.append(ss*v*(p-p**3))
    z=np.zeros(16)
    z[:7]=[-.323,.545,1.566,.831,-.616,-.286,.024];z[10:]=[.0166,.076,.00012,.52,0,0]

    def spare(grid):
        t,r,s,w=grid.T;p1=(1-r)*s;p2=(1-r)*(1-s)
        dot=(1+t)*r+(1-t)*p1
        y=(dot+t*t-.75)
        ph=((t+t*t)*r+(-t+t*t)*p1)/2-1/16
        m=(dot/2-1/4);fx=m**2-(1-t*t)*r*p1*w
        av=m*(t*t-1/4)
        return np.stack([y,ph,0*t,2*(dot-2*t*t)/9,(dot-2*t*t)/9,0*t,(2*t*t-dot)/3, fx+2*av,(-fx+av)/3,2*(fx-av)/3,0*t,0*t,0*t,-(1-t*t)*p2,0*t,0*t],axis=1)
    rates=spare(grid)
    for g in rates:
        rows.append(g);rhs.append(-1/3+6e-5)

    def cut(mat,vec,category,xx):
        coeff=np.einsum('i,kij,j->k',vec.conj(),mat,vec).real
        row=np.zeros(16);row[:10]=coeff
        if category==1:row[12]=-1
        if category==2:row[10:12]=[-1,-xx]
        rows.append(row);rhs.append(-(2/3 if category==2 else 1/3)+6e-5)
    def loc(starts,z):
        low=[]
        for pt in starts:
            def fun(coords):
                a=enhanced(*coords)
                return np.linalg.eigvalsh(np.einsum('k,kij->ij',z[:10],a))[0]+1/3
            opt=minimize(fun,pt,method='Nelder-Mead',bounds=[(0,1)]*4,options={'maxiter':170,'xatol':1e-6,'fatol':1e-10})
            mat=enhanced(*opt.x)
            spec,vec=np.linalg.eigh(np.einsum('k,kij->ij',z[:10],mat))
            if spec[0]+1/3<5.98e-5:cut(mat,vec[:,0],0,0);low.append(spec[0]+1/3)
        return low
    for i in range(iteration):
        low=[];starts=[]
        for family,mat in enumerate((poly,singleton,rep)):
            M=np.einsum('k,nkij->nij',z[:10],mat)+(2/3 if family==2 else 1/3)*np.eye(3)
            if family==1:M-=z[12]*np.eye(3)
            if family==2:M-=(z[10]+z[11]*x)[:,None,None]*np.eye(3)
            ev,vec=np.linalg.eigh(M);vals=ev[:,0];best=np.argsort(vals)[:30]
            for ii in best:
                if i==0 or vals[ii]<5.999e-5:cut(mat[ii],vec[ii,:,0],family,x[ii] if family else 0)
                if not family and len(starts)<5 and all(np.linalg.norm(grid[ii]-j)>.10 for j in starts):starts.append(grid[ii])
            low.append(vals.min())
        if i>0 and i%3==0 and min(low)>5e-5: low+=loc(starts+[[.5,.1,.5,1],[.9,.4,.5,.5],[0,.4,.6,0],[1,.14,.4,1],[.3,.7,.2,0],[.5,.7,0,0],[.6,.5,1,0]],z)
        sol=linprog(np.r_[np.zeros(15),-1],A_ub=-np.array(rows),b_ub=-np.array(rhs),bounds=[(-5,5)]*10+[(0,2),(-2,2),(0,2),(0,2),(-2,2),(-2,2)],method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if not sol.success:raise RuntimeError(sol.message)
        old=z;z=sol.x
        if i%4==0: print(i, 'margin',z[-1], 'least pd',min(low),'extra',z[7:10],flush=True)
        if i%3==0 and i>=15 and min(low)>5.95e-5 and np.max(np.abs(z-old))<4e-5:break
    (root/('ququart_'+str(v)+'.json')).write_text(json.dumps(dict(v=v,params=z.tolist())))
if __name__=='__main__':main(float(sys.argv[1]))
