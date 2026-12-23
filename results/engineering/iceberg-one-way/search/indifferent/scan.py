"""W=V1' must be orthogonal to 1, F1, F2 (translations) and G (rotation).  For every pair (t1,t2) look for a function a+b.F+cG with the sign pattern of W: it excludes W.  No such function -> two critical points possible."""
import numpy as np,sys
from scipy.optimize import linprog
import wegner as w0
def left(a,p,rho,cls):
    n,Q,_=w0.coker(a,p,rho,cls); Q=Q.real; keep=np.ones(len(n),bool)
    if cls==0: # odd parity block: sin(k p t), k>=1
        h=len(n)//2; m=n[h+1:]; O=Q[h+1:,h+1:]-Q[h+1:,:h][:,::-1]; W=np.diag((m+1.)**2)@O; u,s,v=np.linalg.svd(W); return m,u[:,-1]*(m+1.)**2,s
    W=np.diag((abs(n)+1.)**2)@Q; u,s,v=np.linalg.svd(W); return n,u[:,-1]*(abs(n)+1.)**2,s
def functions(p,al,fr,th,J=8):
    rho=(al-np.sin(al)*np.cos(al))/np.pi; z=np.r_[np.zeros(J-1),rho]
    for f in np.linspace(min(.1,fr),fr,8): z,R=w0.newton(z,f/(p*p-1),p,J)
    a=np.r_[fr/(p*p-1),z[:J-1]]; rho=z[J-1]; n,c,s=left(a,p,rho,1); c=c/c[len(n)//2]; F=np.exp(-1j*np.outer(th,n))@(c/(-1j*n)); m,d,s0=left(a,p,rho,0); d=d/d[0]; G=np.cos(np.outer(th,m))@(-d/m)*p
    return a,rho,F,G,d,s0,s
if __name__=='__main__':
    p=int(sys.argv[1]); which=int(sys.argv[2]); fr=float(sys.argv[3]); M=360; th=(np.arange(M)+.5)*2*np.pi/M; al=w0.al0(p)[which]
    a,rho,F,G,d,s0,s=functions(p,al,fr,th); print('p',p,'rho %.5f'%rho,'sv0',s0[-2:],'sv1',s[-2:],'d',np.round(d[:3],4)); D=np.c_[np.ones(M),F.real,F.imag,G]; res=[]
    for i in range(0,M//p+1,3):            # t1 over one period
        for w in list(range(2,60,4))+list(range(60,181,15)):
            sg=-np.ones(M); idx=(i+np.arange(w))%M; sg[idx]=1; t1,t2=i*2*np.pi/M,(i+w)*2*np.pi/M; P=abs(np.sin((th-t1)/2)*np.sin((th-t2)/2))
            z=linprog([0,0,0,0,-1.],np.c_[-(sg/P)[:,None]*D,np.ones(M)],np.zeros(M),bounds=[(-50,50)]*4+[(None,1)],method='highs'); res.append((-z.fun if z.status==0 else np.nan,t1,w*360/M))
    res=np.array(res); k=np.argsort(res[:,0])[:4]; print('  smallest obstruction margins (0 = no obstruction)',[(round(res[j,0],5),round(res[j,1],3),res[j,2]) for j in k],'share with 0: %.3f'%(res[:,0]<1e-9).mean(),flush=True)
