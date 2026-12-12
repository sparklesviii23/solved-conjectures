from fit import *
from scipy.optimize import linprog
import numpy as np
DMIN=np.sqrt((1-2*kappa)/3)
def setup(n=4):
    # polynomials in z,zu; simplify using meridional parity
    T=[(j,k) for j in range(1,n+1) for k in range(j+1) if j%2==k%2]
    B=[(j,k) for j in range(2,n+1) for k in range(j+1) if j%2!=k%2]
    G=[(j,k) for j in range(2,n+1) for k in range(j-2+1)]
    return T,B,G
def matrices(R,n=4,L=.25,channels='FCBGH'):
    T,B,G=setup(n)
    c,D,x,y,u,w=params(R)
    def row(x,u,w):
        no=np.ones(len(x))
        den=(1+L*x*x)**(n//2)
        b0=-beta*x/den
        H0=.75*c-c*b0*u+w*b0+.25*(c-2/3)
        pieces=[H0[:,None]];f=[.75*no[:,None]];t=[.25*no[:,None]]
        for k,r,h in [('F',T,c),('C',T,c-2/3),('B',B,w-c*u),('G',G,rho*(1-c)*(1-u*u)-D),('H',G,w*w-c*u*u-kappa*(1-c))]:
            if k not in channels:continue
            if k in 'GH':
                P=np.stack([x**j*(1-u)**l*(1+u)**(j-2-l)/den for j,l in r],axis=1)
            else:P=np.stack([x**j*u**l/den for j,l in r],axis=1)
            pieces.append(h[:,None]*P)
            f.append(P if k=='F' else np.zeros_like(P))
            t.append(P if k=='C' else np.zeros_like(P))
        return [np.hstack(k) for k in (pieces,f,t)]
    A,f,t=row(x,u,w);B,g,h=row(y,w,u)
    return (A+B)/2,f/2,h/6,g/2,t/6
def dstar(a,b):
    # minimize a*d+b/d on [DMIN,kappa]
    interior=np.clip(np.sqrt(np.maximum(0,b)/np.maximum(1e-20,a)),DMIN,kappa)
    mn=np.where(a*DMIN+b/DMIN<a*kappa+b/kappa,DMIN,kappa)
    return np.where((a>0)&(b>0),interior,mn)
def face(M,z):
    A,f,h,g,t=M
    d=dstar(f@z,h@z)
    e=dstar(g@z,t@z)
    return A+f*d[:,None]+h/d[:,None]+g*e[:,None]+t/e[:,None]
def lpfit(R,n,L,channels,its=80):
    opts=n,L,channels
    M=matrices(R,*opts)
    h=M[0].shape[1]
    sc=scale(R)
    r=np.zeros(h);r[0]=1
    r[1]=.9
    l=len(setup(n)[2])*sum(k in channels for k in 'GH')
    bounds=[(-5,5)]*(h-l-1)+[(0,5)]*l+[(-1,1)]
    active=[(face(M,r)/sc[:,None])[::40]]
    for it in range(its):
        Q=np.vstack(active)
        b=Q[:,0]
        if len(active)>5 and len(Q)>500:
            v=Q@r
            keep=np.unique(np.r_[np.argpartition(v,299)[:300],np.arange(len(Q)-70,len(Q))])
            Q=Q[keep];b=Q[:,0]
            active=[Q]
        a=linprog(np.r_[np.zeros(h-1),-1],A_ub=np.c_[-Q[:,1:],np.ones(len(Q))],b_ub=b,bounds=bounds,method='highs')
        if not a.success:
            print(a.message);break
        r=np.r_[1,a.x[:-1]]
        P=face(M,r)/sc[:,None]
        v=P@r
        if it%10==0 or it==its-1 or v.min()>a.x[-1]-2e-6:
            print(it,'upper',a.x[-1],'min',v.min(),R[v.argmin()],flush=True)
        if v.min()>a.x[-1]-2e-6:break
        active.append(P[np.argpartition(v,64)[:64]])
    print('coeff',r[1:],flush=True)
    return r
if __name__=='__main__':
    n,L,md=sys.argv[1:4];opt=int(n),float(L),md
    R=samples(int(os.getenv('NUM',10000)),100)
    z=lpfit(R,*opt)
    path=os.getenv("SAVE","try")
    np.savez(path+'.npz',coef=z,n=int(n),L=float(L),md=md)
    for i in [3,20,50]:
        U=samples(25000,i)
        P=face(matrices(U,*opt),z)/scale(U)[:,None]
        v=P@z
        print('hold',i,v.min(),U[v.argmin()],flush=True)
