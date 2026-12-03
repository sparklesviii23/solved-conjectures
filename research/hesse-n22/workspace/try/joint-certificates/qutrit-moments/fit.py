"""Generate candidate coefficients; only the independent exact checker proves them."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog, minimize
from scipy.stats import qmc
import json, sys
dir=Path(__file__).resolve().parent

def matrix(t,r,s,sg):
    t,r,s,sg=np.broadcast_arrays(t,r,s,sg)
    shape=t.shape
    p=np.stack((r,(1-r)*s,(1-r)*(1-s)),axis=-1)
    T=np.stack((1+t,1-t,0*t),axis=-1);V=T*T-T
    dot=np.sum(T*p,axis=-1)
    hA=dot+t*t-1;hB=np.sum(V*p,axis=-1)/2-1/9
    out=np.zeros(shape+(7,3,3))
    for i in range(3):
        y,z,v=p[...,i],T[...,i],V[...,i]
        out[...,0,i,i]=hA; out[...,1,i,i]=hB
        out[...,2,i,i]=(2*y-z)/3
        out[...,3,i,i]=(2*v-2*y*z-(4*t*t-2*dot)/3)/3
        out[...,4,i,i]=(2*t*t*y-dot*z/2-(2*t*t-dot)/3)/3
        out[...,5,i,i]=(z*z*y-((1-t*t)*p[...,1-i] if i<2 else 0)-2*v*y)/3
        out[...,6,i,i]=dot*y-t*t*z-(dot-2*t*t)/3
        for j in range(i+1,3):
            factor=np.sqrt(p[...,i]*p[...,j])
            extra=(1-t*t) if (i,j)==(0,1) else 0*t
            out[...,2,i,j]=2*factor/3
            out[...,3,i,j]=-(T[...,i]+T[...,j])*factor/3
            out[...,4,i,j]=(2*t*t+extra*(1+sg)/2)*factor/3
            out[...,5,i,j]=(T[...,i]*T[...,j]-V[...,i]-V[...,j]-sg*extra)*factor/3
            out[...,6,i,j]=dot*factor
            out[..., :,j,i]=out[..., :,i,j]
    return out

def make_all():
    # parameter slots: a,b,c,e,f,g,L,m,j,u,centre slope, common margin
    core=qmc.Sobol(3,scramble=True,seed=430).random_base2(11)
    zz=[core]
    for ax in range(3):
        for endpoint in (0,1):
            batch=core[:512].copy();batch[:,ax]=endpoint;zz.append(batch)
            for bx in range(ax+1,3):
                for end2 in (0,1):
                    sub=batch[:96].copy();sub[:,bx]=end2;zz.append(sub)
    grid=np.concatenate(zz); t,r,s=grid.T
    arr=[]
    for sign in (-1,1):
        arr.append(matrix(t,r,s,sign))
    poly=np.concatenate(arr)
    x=np.linspace(0,1,1001)
    singleton=matrix(1,x,0,1)
    hh=np.stack((2*x,x-1/9,0*x,0*x,0*x,0*x,0*x),axis=-1)
    repeat=3*hh[...,None,None]*np.eye(3)-singleton
    return poly,x,singleton,repeat

def run(v):
    poly,x,singleton,repeated=make_all()
    w=np.array([0,0,2/3,-4/9,2/9,0,2/3])
    hs=np.array([2,8/9,0,0,0,0,0])
    R=3/(1-v)-2
    p=np.linspace(0,1/3,301)
    rows=[];rhs=[]
    for scale in (1,R):
        for pp in p:
            row=np.zeros(12)
            row[:7]=pp*w+v*3*pp**3*hs
            row[7]=v*3*(pp**2-pp**3);row[8]=v*(pp**2-3*pp**3)
            row[9]=v*(pp/3-3*pp**3)
            row*=scale;row[10]=1/9-pp;row[11]=-1
            rows.append(row);rhs.append(scale*v*(pp-pp**3))
    def cut(spec,ii,vec,family,fixed=None):
        coeff=np.einsum('i,kij,j->k',vec,spec[ii] if fixed is None else fixed,vec)
        a=np.zeros(12);a[:7]=coeff
        if family==1:a[9]=-1
        if family==2:a[7:9]=[-1,-x[ii]]
        rows.append(a);rhs.append(-(2/3 if family==2 else 1/3)+2e-5)
    def local(g,pars):
        def get(z,sg):
            return np.linalg.eigvalsh(np.eye(3)/3+np.einsum('k,kij->ij',pars,matrix(*z,sg)))[0]
        for sg in (1,-1):
            for starts in [(0.18,0,1),(.95,0,0),(1,.7,.6),(0,.3,.7),(.34,.6,0),(.4,.5,0),(1,.2,.5),(.7,.2,.8),(.99,.99,.01),(.26,.5,1)]:
                opt=minimize(lambda z:get(z,sg),starts,method='Nelder-Mead',bounds=[(0,1)]*3,options={'xatol':1e-8,'fatol':2e-11,'maxiter':300})
                mat=matrix(*opt.x,sg)
                val,vec=np.linalg.eigh(np.eye(3)/3+np.einsum('k,kij->ij',pars,mat))
                if val[0]<1.95e-5: cut(None,0,vec[:,0],0,mat);g.append(val[0])
    z=np.array([-.409,.702,1.896,1.011,-.781,-.365,.031,.02,.09,.0004,0,0])
    for i in range(75):
        low=[]
        for family,mat in enumerate((poly,singleton,repeated)):
            M=np.einsum('k,nkij->nij',z[:7],mat)+(2/3 if family==2 else 1/3)*np.eye(3)
            if family==1:M-=z[9]*np.eye(3)
            if family==2:M-=(z[7]+z[8]*x)[:,None,None]*np.eye(3)
            ev,vec=np.linalg.eigh(M); vals=ev[:,0];best=np.argsort(vals)[:17]
            for ii in best:
                if i==0 or vals[ii]<1.999e-5: cut(mat,ii,vec[ii,:,0],family)
            low.append(vals.min())
        if i and min(low)>1.95e-5 and i%2==0: local(low,z[:7])
        sol=linprog(np.r_[np.zeros(11),-1],A_ub=-np.array(rows),b_ub=-np.array(rhs),bounds=[(-4,4)]*7+[(0,2),(-2,2),(0,2),(-10,10),(-1,1)],method='highs',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
        if not sol.success:raise RuntimeError(sol.message)
        old=z;z=sol.x
        if i%5==0: print(i,z[-1],min(low),z[:10],flush=True)
        if i>=10 and min(low)>1.94e-5 and np.max(np.abs(z-old))<3e-5:
            more=[];local(more,z[:7])
            if not more:break
    (dir/'fit_result.json').write_text(json.dumps(dict(v=v,params=list(z))))
if __name__=='__main__':run(float(sys.argv[1]))
