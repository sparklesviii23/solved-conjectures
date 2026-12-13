from base import *
from scipy.optimize import linprog
def library(h,ds):
    # ab=c*h²/(1-h²) and a+b+c=1. Use a as the free variable.
    A=[]
    for d in ds:
        a=np.arange(1,d)/d
        b=(1-a)*h*h/(a*(1-h*h)+h*h)
        c=1-b-a
        A.append(np.column_stack([a,b,c]))
    return np.concatenate(A)
def rules(h,L,ds):
    P=library(h,ds)
    zero=np.zeros_like(P)
    S=np.sqrt(P[:,0]*P[:,1]+P[:,2])*L
    for g in (0,1):
        for k in (0,1):
            t=np.sqrt(P[:,1]*P[:,2])*k
            n=len(P)
            W=np.column_stack([np.ones(n),1-P,k*P,S,t])
            if g:W=W[:,[0,6,5,4,3,2,1,8,7]]
            yield W
def run(hs,a,fine=False):
    R,M=scan.library([6,8])
    inc=(R[:,0]<2)&(R[:,1]<2)
    for i in [0,1]:
        P=(R[:,3:6] if i==0 else R[:,:5:-1])[:,::1 if i==0 else -1]
        if i==1:P=R[:,:5:-1]
        inc|=(R[:,i]==2)&np.any(P==R[:,2,None],axis=1)
    W=M[:,:-2][:,inc].T
    W=np.vstack([W]+[x for h in hs for x in rules(h,np.sqrt(.75*(1-h*h))+.5*h-a*h*h,[64])])
    print('shape',W.shape)
    W=np.vstack([W,-np.eye(9)[-2:]]).T
    seq=scan.coarse if not fine else additional()
    for case in ['end','mid']:
        V=scan.vertices(case,seq)
        low=[]
        for i,(x,y) in enumerate(V):
            p=scan.envelope(case,seq,x,y)
            z,d=scan.rhs(list(map(float,p)))
            l=linprog(np.r_[np.zeros(W.shape[1]),-1],A_eq=np.column_stack([W,d]),b_eq=z,method="highs-ds",options={"presolve":False})
            low.append((round(-l.fun,7),round(float(x),8),round(float(y),8)))
        print('finished',hs,a,case,len(V),sorted(low)[:3],flush=True)
if __name__=="__main__":
    for hs in [[.072],[.072,.125],[.072,.1,.15],[.06,.08,.10,.12,.17,.22]]:
        for a in [0,.45]:
            run(hs,a)
