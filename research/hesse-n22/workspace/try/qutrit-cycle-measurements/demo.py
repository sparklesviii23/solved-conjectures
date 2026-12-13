from actions import distributions,double
import numpy as np
from scipy.optimize import linprog
from itertools import permutations,product
V=(1+4*np.cos(np.pi/9))/6
K=(4/9)*np.cos(np.pi/9)
def extract(D,L):
    return np.column_stack([np.ones(len(D)),D[:,:2].reshape(-1,6),L])
def ordered(g,h,p):
    # g = double, h = single
    k=(g+1)%3
    r=(g+2)%3
    D=np.zeros((len(p),3,3))
    D[:,g]=1-p
    D[:,h]=p
    L=np.zeros((len(p),3))
    L[:,g]=double(p[:,[g,k,r]])
    L[:,h]=np.sqrt(p[:,h]*p[:,(h+1)%3])
    return extract(D,L)
def library(d,add=True):
    C=[]
    for g in range(3):
        D=np.zeros((1,3,3));D[0,g]=1
        L=np.zeros((1,3));L[0,g]=1
        C.append(extract(D,L))
    for g,h in permutations(range(3),2):
        p=distributions(d)/d
        C.append(ordered(g,h,p))
        if add:
            a,b,c=.00345458,.15780851,.83873691
            p=[a,b,c] if h==(g+1)%3 else [b,a,c]
            C.append(ordered(g,h,np.roll([p],g,axis=1)))
    D=np.stack([np.roll([4,4,1],i) for i in range(3)])[None,:,:]/9
    C.append(extract(D,np.ones((1,3))*K))
    return np.vstack(C)
def target(x,v):
    D=np.zeros((1,3,3))
    for i in range(3):
        D[0,i,i]=x[i];D[0,i,(i+1)%3]=1-x[(i+1)%3]
    return extract(v*D+(1-v)*D.mean(2)[:,:,None],v*np.sqrt(x*(1-np.roll(x,-1)))[None,:])[0]
def solve(C,x,verbose=False):
    x=np.array(x)
    a=target(x,0);d=a-target(x,1)
    A=np.vstack([C,-np.eye(10)[7:],d]).T
    l=linprog(np.r_[np.zeros(A.shape[1]-1),-1],A_eq=A,b_eq=a,method='highs-ds',options={'presolve':False,'dual_feasibility_tolerance':1.e-10,'primal_feasibility_tolerance':1.e-10})
    if not l.success:raise ArithmeticError(l.message)
    w=l.x[len(C)-1]
    if verbose:print('dual',np.round(l.eqlin.marginals,6),'center',w,'umin',min(-l.fun*(-d[7:]))/K)
    return -l.fun,l.eqlin.marginals,w
if __name__=="__main__":
    C=library(12)
    print(V)
    for x in [[.5]*3,[.5,.5,.49],[.49]*3,[.4]*3,[.3]*3,[.4,.4,.6],[.4,.5,.6],[.2,.3,.7],[.2,.2,.9],[.1,.9,.5],[.5,.5,0],[.5,.25,0],[0,0,.7],[1,1,0]]:
        print(x,solve(C,x,True)[0])
    D=C[np.r_[np.arange(3+91,len(C)-1,92),len(C)-1]]
    T=np.array([target(np.array([.5]*3)+e*1.e-6,V)-target(np.array([.5]*3),V) for e in np.eye(3)])*1.e6
    print(np.linalg.svd(D)[1],np.linalg.svd(T-T@np.linalg.pinv(D)@D)[1])
