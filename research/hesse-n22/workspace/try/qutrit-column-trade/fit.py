"""Finite samples and an exchange fit for amplitude certificates."""
import numpy as np
from itertools import product
import cvxpy as cp
import os,sys
env=os.getenv
def sample(v,n,seed,width=48):
    q=np.sqrt((1+2*v)/3);alpha=(1-v)/3
    rng=np.random.default_rng(seed)
    xx=[]
    for z in [.4,1,.65]:
        x=rng.random((n,3))*z
        xx.extend([x,x**2])
    s=rng.uniform(size=n)
    xx.append(np.stack([s,s,s],axis=1))
    for h in [0,.15,.2,.25,1-v,4*(1-q*q)*q*q]:
        x=rng.random((n,3));x[:,0]=h;xx.append(x)
        x=rng.random((n,3));x[:,0]=x[:,1];x[:,2]=h;xx.append(x)
    X=np.sort(np.vstack(xx),axis=1)
    x,y,z=X.T
    sel=(1-x-y-z+2*np.sqrt(x*y*z)>=0)
    X=X[sel];x,y,z=X.T
    hi=1-x-y-z+2*np.sqrt(x*y*z);lo=np.maximum(0,1-x-y-z-2*np.sqrt(x*y*z))
    # Sample the boundary on the simplex of weights in [0,1/2].
    a,b,c=np.array([(i,j,width-i-j) for i in range(1,width//3+1) for j in range(i,(width-i)//2+1)
              if width-i-j<=width//2]).T/width
    M=np.array([alpha**2-2*alpha*(a*b+b*c+c*a)+2*a*b*c,a*a*b*b,a*a*c*c,b*b*c*c])/(2*q*a*b*c)
    U=np.concatenate([np.max(np.column_stack((np.ones(len(B)),B))@M,axis=1)
                      for B in np.array_split(X,len(X)//1024+1)])
    end=np.where(z>=4*(1-q*q)*q*q-1.e-12,hi,np.minimum(hi,U**2))
    inc=(end>=lo)&((z>=4*(1-q*q)*q*q-1.e-12)|(U>=0))
    S=[]
    for y0 in (lo,end,(lo+end)/2):
        S.append(np.column_stack((X[inc],y0[inc],np.zeros(inc.sum()))))
    # Add geometric faces and joint caps on the local weight simplex.
    x=np.linspace(0,1,1+max(100,n//5))
    S.append(np.column_stack([x,x,np.ones_like(x),np.zeros_like(x),np.full(len(x),1/3)]))
    S.append(np.array([[1.,1.,1.,0.,1.]]))
    return np.vstack(S)
def features(P):
    x=P[:,:3];d=P[:,3:4];S=x.sum(axis=1,keepdims=True)
    y=np.roll(x,1,axis=1);z=np.roll(x,2,axis=1)
    m=P[:,4:5]
    flag=np.zeros_like(x);flag[m[:,0]==1/3]=[0,0,1];flag[m[:,0]==1]=1
    j=np.roll(flag,1,axis=1);k=np.roll(flag,2,axis=1)
    V=[S/3-1/3]
    for h in range(4):
        V.append(((x-.25)**h*(d-(1-x)/3)).mean(axis=1,keepdims=True))
        if h:V.append(((x-.25)**h*(S-x-2/3)).mean(axis=1,keepdims=True))
    V.append(m*(S/3-5/9))
    V.append((x*x).mean(axis=1,keepdims=True)-1/6)
    V.append(m)
    T=(d+S-1)/2-y*z;u=(1-y)*(1-z)-d
    K=[x*0+1,T,u-d,2*T*T-y*z*u,T*(u-2*d),u*u-4*u*d+d*d]
    def radial(a,j,h):
        if h==0:return [j,a*a,a*a*a]+([a*0+1] if env('OFFSET') else [])
        if h<3:return [a,a*a]
        return [a*0+1,a,a*a]
    G=[]
    for h,t in enumerate(K):
        fy=radial(y,j,h);fz=radial(z,k,h)
        W=np.stack([(a*b*t).mean(axis=1) for a,b in product(fy,fz)],axis=1)
        G.append((len(fy),W))
    return np.hstack(V),G
def optimize(P,it=30):
    V,G=features(P)
    active=set(np.random.default_rng(763).choice(len(P),min(450,len(P)),False).tolist())
    active.add(len(P)-1)
    beta=cp.Variable(10);theta=cp.Variable()
    Z=[cp.Variable((k,k),PSD=True) for k,B in G]
    y=cp.hstack([beta,1])
    lam=float(env('LAM','1e-8'))
    reg=cp.norm1(beta)+sum(cp.trace(T) for T in Z)
    plus=int(env("ADD",36))
    level=int(env('LEVEL',6))
    for step in range(it):
        i=sorted(active)
        x=V[i]@y-theta
        for (k,B),t in zip(G[:level],Z):x=x+B[i]@cp.reshape(t,(k*k,),order='C')
        constraints=[x<=0,beta[9]>=0,reg<=float(env('BUD','2000'))]
        obj=cp.Minimize(theta+lam*reg)
        prob=cp.Problem(obj,constraints)
        prob.solve(solver='CLARABEL',tol_gap_abs=1.e-9,tol_gap_rel=1.e-9,tol_feas=1.e-9)
        D={'z':y.value,'theta':theta.value}
        Y=V@y.value
        for j,((k,B),t) in enumerate(zip(G,Z)):
            H=t.value if j<level else np.zeros((k,k))
            r,v=np.linalg.eigh(H);M=v*np.sqrt(np.maximum(r,0))
            D['M'+str(j)]=M
            Y+=B@(M@M.T).ravel()
        print('fit',step,len(i),prob.status,'bound',theta.value,'max',Y.max(),'reg',reg.value,'at',np.round(P[Y.argmax()],5),flush=True)
        cand=np.where(Y>theta.value+1.e-8)[0]
        if not len(cand):break
        before=len(active)
        active.update(cand[np.argsort(-Y[cand])[:plus]].tolist())
        if before==len(active):break
    return D
if __name__=='__main__':
    v=float(sys.argv[1])
    n=int(env('N','2500'))
    P=sample(v,n,315,60)
    print(P.shape)
    ans=optimize(P,int(env('IT','30')))
    for seed in range(2):
        X=sample(v,n//2,182+seed,96)
        V,G=features(X)
        R=V@ans['z']
        for j,(_,B) in enumerate(G):
            M=ans['M'+str(j)]
            R+=B@(M@M.T).ravel()
        print('test',seed,'max',R.max(),'at',X[R.argmax()],flush=True)
    np.savez(env('SAVE','fit'),v=v,**ans)
