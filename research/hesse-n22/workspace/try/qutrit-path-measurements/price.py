from actions import *
from scipy.optimize import linprog
def orthoseeds(n):
    v=np.random.default_rng(128).normal(size=(n,3,3))
    return np.concatenate([np.eye(3)[None],np.linalg.qr(v)[0]]).astype(complex)
def align(M,V,sweeps):
    for _ in range(sweeps):
        for i,j in [(0,1),(1,2),(0,2)]:
            W=V[:,:,[i,j]]
            D=M[:,i]-M[:,j]
            k=W.conj().transpose(0,2,1)@D@W
            r=np.linalg.eigh(k)[1]
            V[:,:,[i,j]]=W@r[:,:,::-1]
    return V
def exactprob(x,d):
    y=np.maximum(0,np.rint(x*d)).astype(np.int64)
    y[np.argmax(y)]+=d-y.sum()
    return y
def tri(p,q):
    h=[int(i)*int(j) for i,j in zip(p,q)]
    return sum(h)**2>=2*sum(i*i for i in h)
def convert(g,h,W,d=10**7):
    G=np.sum(abs(W[:,:g])**2,axis=1)
    H=np.sum(abs(W[:,g:g+h])**2,axis=1)
    p=q=np.zeros(3,dtype=np.int64)
    if g+h==3:
        if g==1:
            p=exactprob(G,d)
            q=d-p
        else:
            q=exactprob(H,d)
            p=d-q
    elif g==2:p=d-exactprob(1-G,d)
    elif h==2:q=d-exactprob(1-H,d)
    elif g*h:
        for t in (0,1.e-7,1.e-6,1.e-5,1.e-4,1.e-3,.01,.1,1):
            p=exactprob((1-t)*G+t/3,d)
            q=exactprob((1-t)*H+t/3,d)
            if np.all(p+q<=d) and tri(p,q):break
        else:raise ArithmeticError()
    elif g:p=exactprob(G,d)
    elif h:q=exactprob(H,d)
    def cross(k,P):
        if k==0:return 0.
        x=P[None,:]/d
        if k==1:return single(x)[0]
        if k==2:return double(1-x)[0]
    return [g,h,d,*map(int,p),*map(int,q)],np.r_[1,p/d,q/d,cross(g,p),cross(h,q[::-1])]
def best(y,sweeps=12,seeds=3):
    K=[(1,0),(0,1),(2,0),(0,2),(1,1),(2,1),(1,2)]
    Mats=np.zeros((len(K),3,3,3),complex)
    for k,(g,h) in enumerate(K):
        for a,b,j,s,i in [(g,0,1,y[7],0),(h,g,4,y[8],1)]:
            for t in range(a):
                A=np.diag(y[j:j+3]).astype(complex)
                A[i,i+1]=s*np.exp(2j*np.pi*t/3)/2
                A[i+1,i]=np.conj(A[i,i+1])
                Mats[k,b+t]=A
    M=np.repeat(Mats,seeds+1,axis=0)
    W=align(M,np.tile(orthoseeds(seeds),(len(K),1,1)),sweeps)
    val=np.einsum('akij,aik,ajk->a',M,W.conj(),W,optimize=True).real
    for k,(g,h) in enumerate(K):
        j=val.reshape(len(K),-1)[k].argmax()+k*(seeds+1)
        item,z=convert(g,h,W[j])
        if y@z>1.e-7:yield item,z
def rhs(par):
    b,t,u,d,c,e=par
    z=target(b,t,u,d,0,c,e)
    return z,z-target(b,t,u,d,1,c,e)
class Fit:
    def __init__(self,grids):
        R,M=library(grids)
        self.rules=R.tolist()
        self.W=M[:,:-2].copy()
    def solve(self,par,goal=0,steps=0,trace=False):
        z,d=rhs(par)
        for i in range(steps+1):
            M=np.c_[self.W,-np.eye(9)[:,-2:],d]
            ans=linprog(np.r_[np.zeros(M.shape[1]-1),-1],A_eq=M,b_eq=z,method="highs-ds",options={"presolve":False,"primal_feasibility_tolerance":1.e-9,"dual_feasibility_tolerance":1.e-9})
            if not ans.success:raise ArithmeticError(ans.message)
            y=ans.eqlin.marginals
            v=-ans.fun
            if trace:print(i,v,len(self.rules),np.round(y,3),flush=True)
            if v>=goal or i==steps:break
            extra=list(best(y))
            if not extra:break
            self.W=np.column_stack([self.W]+[w for p,w in extra])
            self.rules.extend(p for p,w in extra)
        keep=[(self.rules[j] if j<len(self.rules) else int(j)-len(self.rules)-3) for j in np.flatnonzero(ans.x>1.e-10)]
        return v,keep
def point(name,x,y):
    b,t,u,d=support(name,x,y)
    return b,t,u,d,(b*t)**.5,(u*d)**.5
if __name__=="__main__":
    fit=Fit([6,8])
    print("base",len(fit.rules))
    for name in ['end','mid']:
        for x,y in [(0,.5),(.002,.5),(.02,.5),(.05,.5),(.1,.5),(.5,.5),(.4,.4),(.45,.45),(.3,.3),(.25,.50),(.75,.25),(.66,.34),(0,.3),(.333333,.333333),(.3,.65),(.1,.3),(.5,.3),(.5,.1)]:
            if name=='mid' and x+y>1:continue
            v,items=fit.solve(point(name,x,y),.800,25,trace=False)
            print(name,x,y,round(v,8),len(fit.rules),flush=True)
