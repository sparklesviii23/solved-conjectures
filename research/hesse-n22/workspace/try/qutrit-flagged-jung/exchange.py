from fit2 import *
from scipy.optimize import minimize
import time,os
VARY=os.getenv('DEN','0')
NITER=int(os.getenv("IT","45"))
def seeds(n=20000):
    M=samples(n,100)
    z=np.exp(np.linspace(-4,np.log(12),28));e=np.linspace(-.82,.82,14)
    th=np.linspace(0,2*np.pi,27)[:-1];r=[0.,.65,1.]
    z,e,th,r=(x.flatten() for x in np.meshgrid(z,e,th,r))
    return np.vstack([M,boundary(z,e*np.minimum(1,z),np.cos(th)*r,np.sin(th)*r)])
def assemble(R,n=4,L=.4,md='FBGH',r0=None):
    M=matrices(R,n,L,md)
    if r0 is None:
        r0=np.zeros(M[0].shape[1]);r0[0]=1;r0[1]=.75
    return M,r0
def searchlp(R,n=4,L=.4,md='FBGH',r0=None,its=150,maxrows=1500):
    M,r=assemble(R,n,L,md,r0)
    h=M[0].shape[1];sc=scale(R)
    bmax=float(os.getenv('BMAX','3.'))
    l=len(setup(n)[2])*sum(k in md for k in 'GH')
    bounds=[(-bmax,bmax)]*(h-l-1)+[(0,bmax)]*l+[(-1,1)]
    active=[(face(M,r)/sc[:,None])[::max(1,len(R)//500)]]
    for it in range(its):
        Q=np.vstack(active)
        b=Q[:,0]
        if len(active)>5 and len(Q)>maxrows:
            v=Q@r
            keep=np.unique(np.r_[np.argpartition(v,499)[:500],np.arange(len(Q)-130,len(Q))])
            Q=Q[keep];b=Q[:,0]
            active=[Q]
        a=linprog(np.r_[np.zeros(h-1),-1],A_ub=np.c_[-Q[:,1:],np.ones(len(Q))],b_ub=b,bounds=bounds,method='highs',
                  options={'primal_feasibility_tolerance':3e-9,'dual_feasibility_tolerance':3e-9})
        if not a.success:
            print(a.message);break
        r=np.r_[1,a.x[:-1]]
        P=face(M,r)/sc[:,None]
        v=P@r
        if it%15==0 or it==its-1 or v.min()>a.x[-1]-5e-7:
            print('lp',it,'upper',a.x[-1],'min',v.min(),R[v.argmin()].round(4),flush=True)
        if v.min()>a.x[-1]-5e-7:break
        active.append(P[np.argpartition(v,90)[:90]])
    L=np.argsort(v)
    return r,v,L
def pick(R,v,m=70):
    Q=R.copy()
    Q[:,0]*=6;Q[:,1]=np.log(Q[:,1]);Q[:,2]*=4
    Q[Q[:,4]<0,2]*=-1;Q[:,4]=abs(Q[:,4])
    ids=[]
    for i in np.argsort(v)[:m*20]:
        if not ids or np.min(np.sum((Q[ids]-Q[i])**2,axis=1))>.04:
            ids.append(i)
            if len(ids)>=m:break
    return np.array(ids)
def quick(U,r,n,L,md):
    s,z,e,a,b=U
    d=(1-s*s)**.5;c=2*s*s-1
    D=4*s*s*d*d*(1-a*a-b*b)
    u,w=s*a+d*b,s*a-d*b
    x,y=z*(1+e),z*(1-e)
    def row(x,u,w):
        T,B,G=setup(n)
        den=(1+L*x*x)**(n//2)
        b0=-beta*x
        t=1
        f=.75
        C=.25
        out=c-b0*0
        for k,rng,h in [('F',T,c),('C',T,c-2/3),('B',B,w-c*u),('G',G,rho*(1-c)*(1-u*u)-D),('H',G,w*w-c*u*u-kappa*(1-c))]:
            if k not in md:continue
            val=0.
            for j,l in rng:
                val+=r[t]*x**j*((1-u)**l*(1+u)**(j-2-l) if k in 'GH' else u**l)
                t+=1
            if k=='F':f+=val/den
            elif k=='C':C+=val/den
            elif k=='B':b0+=val
            else:out+=val*h/den
        return out+(f-.75)*c+(C-.25)*(c-2/3)+b0*(w-c*u)/den,f,C
    A,f,t=row(x,u,w);B,g,h=row(y,w,u)
    def dm(f,h):
        if f<=0 or h<=0:return min(f*DMIN+h/(3*DMIN),f*kappa+h/(3*kappa))
        a=min(kappa,max(DMIN,(h/(3*f))**.5))
        return f*a+h/(3*a)
    return ((A+B+dm(f,h)+dm(g,t))/2-1/6)/min(3,z*z+e*e+max(0,abs(s-t0)-.5*z))
def tighten(R,r,opt):
    new=[]
    def pack(U):
        s,z,e,v,th=U
        return [s,z,e,v*np.cos(th),v*np.sin(th)]
    def f(U):
        return quick(pack(U),r,*opt)
    for t in R:
        s,z,e,a,b=t;v0=np.sqrt(a*a+b*b);th=np.arctan2(b,a)
        X=[s,z,e,v0,th];sc=min(1.,.04+z*z+e*e)
        ans=minimize(f,X,method='SLSQP',bounds=[(smin,smax),(.015,12.9),(-.831,.831),(0.,1.),(-5,5)],
                     constraints=[dict(type='ineq',fun=lambda x:-defect(*pack(x))/sc)],
                     options={'maxiter':50,'ftol':1.e-10})
        if defect(*pack(ans.x))<2.e-10 and f(ans.x)<f(X)+2.e-7:new.append(pack(ans.x))
        else:new.append(t)
    return np.array(new)
def iterate(opt,R=None):
    if R is None:R=seeds(int(os.getenv('NUM',6000)))
    r=None
    for it in range(NITER):
        st=time.time()
        r,val,I=searchlp(R,*opt,r,its=100 if it<3 else 40)
        path=os.getenv("SAVE","try")
        np.savez(path+'.npz',coef=r,n=opt[0],L=opt[1],md=opt[2],pts=R[I[:100]])
        ii=pick(R,val,int(os.getenv("NLOC","44")))
        if it==0:assert abs(quick(R[ii[0]],r,*opt)-val[ii[0]])<1e-8
        T=tighten(R[ii],r,opt)
        Q=face(matrices(T,*opt),r)@r/scale(T)
        m=Q.argmin()
        print('round',it,len(R),'sec %.2f'%(time.time()-st),'min',Q[m],T[m].round(5),flush=True)
        if Q[m]>val.min()-2e-6 and it>2:break
        if it==0:R=R[I[:min(3500,len(R))]]
        if it%5==1:R=np.vstack([R,samples(1100,it+22)])
        R=np.vstack([R,T])
    print('coef',r[1:],flush=True)
if __name__=='__main__':
    n,L,md=sys.argv[1:4];opt=int(n),float(L),md
    iterate(opt)
