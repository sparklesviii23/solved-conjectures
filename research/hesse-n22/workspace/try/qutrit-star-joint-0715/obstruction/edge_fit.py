"""Search for finite two-type obstructions to relaxations that average compatible edges."""
import numpy as np
from scipy.optimize import linprog
from pathlib import Path
from itertools import product
from two_type_scout import v,alpha,beta,raw,h,bx,by,U,V,fx
import json,sys
here=Path(__file__).resolve().parent

def fit(k,u,m,cutAA,cutAB,e=None,den=10,mixture=False,five_cut=False):
    counts=[k,9-k];w=[u,(1-k*u)/(9-k)];s=[m,(1-k*u*m)/(1-k*u)]
    if max(w)>1/3 or min(w)<=0 or s[1]>(3/(1-v)-2)*m:return
    axis=np.arange(den+1)/den
    xxx,YY,ZZ=np.array(np.meshgrid(axis[:-1],axis,axis,indexing='ij')).reshape(3,-1)
    Eqs=[];Scores=[];Tags=[]
    for i,j in [(0,0),(0,1),(1,1)]:
        g=1-xxx;x=xxx;y=g*YY;z=g*ZZ
        mask=(9*w[i]*w[j]*x<=(1-3*w[i])*(1-3*w[j])+1e-9)
        if i==j:mask&=(YY<=ZZ)
        if i==0:mask&=(y<=([cutAA,cutAB][j])+1e-8)
        if j==0:mask&=(z<=cutAA+1e-8)
        for pivot,report,entry in ((i,j,z),(j,i,y)):
            cap=(cutAA,cutAB)[pivot]
            mask &= ((alpha-.5)*s[report]+s[report]*entry/2<=(alpha-.5)*m+m*cap/2+1e-9)
        for si,sj,a,b in ((s[i],s[j],s[i]*y,s[j]*z),(s[j],s[i],s[j]*z,s[i]*y)):
            K=si-alpha*(2*si+sj)
            mask&=(K*g+b-a>=-1e-10)&((K+sj-si)*g+a-b>=-1e-10)&(K*K*g+K*(b-a)-a*b>=-1e-10)
        if e is not None:
            d1,d2=e[i]*(1-e[i]),e[j]*(1-e[j])
            aa=YY*(1-YY)-d1;bb=ZZ*(1-ZZ)-d2
            mask&=(aa>=-1e-12)&(bb>=-1e-12)
            uu=x*YY*ZZ+(1-YY)*(1-ZZ)+2*np.sqrt(np.maximum(0,x*aa*bb))
            for si,sj,a,b,d,f in ((s[i],s[j],s[i]*y,s[j]*z,d1,d2),(s[j],s[i],s[j]*z,s[i]*y,d2,d1)):
                K=si-alpha*(2*si+sj);D=si**2*d;L=sj**2*f
                mid=D+L-si*sj*(1-uu)
                mask&=(3*K*K+2*K*(sj-si)+mid>=-1e-10)&(K**3+K*K*(sj-si)+K*mid+D*b-L*a>=-1e-10)
        if not np.any(mask):return
        x,y,z=x[mask],y[mask],z[mask]
        N=len(x);eq=np.zeros((7,N));sc=np.zeros((6,N));eq[i+j]=1
        for ii,jj,yy,zz in ((i,j,y,z),(j,i,z,y)):
            weight=w[jj]*(counts[jj]-int(i==j))/(1+int(i==j))
            a,b=s[ii]*yy,s[jj]*zz
            plane=(a+b-np.sqrt((1-x)*(a+b)**2+x*(a-b)**2))/2
            eq[3+ii]+=weight*x
            eq[5+ii]+=weight*yy
            sc[0]+=3*counts[ii]*w[ii]*s[ii]*weight*(w[jj]*fx(U,x)+w[ii]*fx(V,x)+(w[jj]*fx(by,x)-w[ii]*fx(bx,x))*yy)
            sc[1+ii]+=1.5*weight*(alpha*s[jj]*(1-x)-plane)
            switch=(alpha-beta)*(1-x)*(s[ii]-s[jj])-.81649*a+((1-beta)*x-beta)*b
            sc[3+ii]+=3*weight*((alpha-beta)*(1-x)*s[jj]+(beta-(1-beta)*x)*b+np.maximum(switch,0))
            sc[5]-=1.5*counts[ii]*w[ii]*weight*plane
        Tags.extend(zip([i]*N,[j]*N,x,YY[mask],ZZ[mask]))
        Eqs.append(eq);Scores.append(sc)
    # Use generous universal upper limits on incoming costs of high-trace default.
    # Choosing a default is a pivot-level maximum (not a maximum over average rows).
    default=[((alpha-.5)*s[0]+s[0]*cap/2) for cap in (cutAA,cutAB)]
    constants=np.array([raw-v+3*v*h*sum(n*p**3*t for n,p,t in zip(counts,w,s)),
                        *[alpha*t+q for t,q in zip(s,default)],alpha*s[0],alpha*s[1],2*alpha-v*m/3])
    eq=np.concatenate(Eqs,axis=1);sc=np.concatenate(Scores,axis=1);N=eq.shape[1]
    sol=linprog([0]*N+[1],A_eq=np.c_[eq,np.zeros(7)],b_eq=[1,1,1,1/3-w[0],1/3-w[1],1/3,1/3],
                A_ub=np.c_[sc,-np.ones(6)],b_ub=-constants,bounds=[(0,None)]*N+[(None,None)],options={'threads':1})
    if mixture:
        cuts=np.column_stack([sc[1:5],[-1,-1,0,0],[0,0,-1,-1]])
        rhs=-constants[1:5]
        if five_cut:
            assert counts[1]==5
            # E[sum_{j in B} p_ij] = 5 E_AB[(1-x)Y] per low pivot.
            gram=np.array([20*(1-x)*Y if (i,j)==(0,1) else 40*(x-5/8)**2 if i==j==1 else 0
                           for i,j,x,Y,Z in Tags])
            cuts=np.vstack([cuts,np.r_[-gram,0,0]])
            rhs=np.r_[rhs,-.25]
        sol=linprog(np.r_[.96*sc[0]+.005*sc[5],.03,.005],A_eq=np.c_[eq,np.zeros((7,2))],
                    b_eq=[1,1,1,1/3-w[0],1/3-w[1],1/3,1/3],
                    A_ub=cuts,b_ub=rhs,
                    bounds=[(0,None)]*N+[(None,None)]*2,options={'threads':1})
        if sol.success:
            sol.fun+=.96*constants[0]+.005*constants[5]
            sol.x=sol.x[:-1]
    if not sol.success:return
    supp=np.where(sol.x[:-1]>1e-7)[0]
    return sol.fun,dict(k=k,u=u,m=m,cap=[cutAA,cutAB],e=e,score=(sc@sol.x[:-1]+constants).tolist(),
                        support=[[int(i),int(j),int(round(x*den)),int(round(Y*den)),int(round(Z*den)),float(sol.x[a])] for a in supp for i,j,x,Y,Z in [Tags[a]]],den=den)

if __name__=='__main__':
    rng=np.random.default_rng(315);best=10
    for it in range(1600):
        k=int(rng.choice([2,3,4,5,6,7]))
        u=round(rng.uniform(1/9,min(.29,.95/k)),3)
        m=round(rng.uniform(.34,.625),3)
        ca=round(rng.uniform(.45,.85),2);cb=round(rng.uniform(.25,.67),2)
        res=fit(k,u,m,ca,cb)
        if res and res[0]<best:
            best,d=res
            print(it,best,k,u,m,ca,cb,flush=True)
            (here/'virtual_proposal.json').write_text(json.dumps(d))
