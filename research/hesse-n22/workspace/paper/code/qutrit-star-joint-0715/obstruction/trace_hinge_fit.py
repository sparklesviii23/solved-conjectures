"""Proposal LP combining collision mass and conditional-pair trace-hinge bounds."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

def fit(m,M,l,h):
    v=.715;alpha=(1-v)/3;B=.13268;C=.0169
    p=np.linspace(0,1/3,161);data=[];rights=[]
    for role in range(3):
        bot=np.maximum(m,(1-v)/(v*(2-3*p)))
        top=np.minimum.reduce([p*0+h,(1+2*v)/(1-v+3*v*p),m+(1-m)/np.maximum(p,1.e-9)])
        if role==0:top=np.minimum(top,M)
        if role==1:bot=np.maximum(bot,l)
        ok=bot<=top+1e-12
        if not ok.any():return None
        wp=np.tile(p[ok],3)
        s=np.concatenate([bot[ok],top[ok],np.clip((alpha+2/27)*l/(1-2*alpha-2/27),bot[ok],top[ok])])
        U=3*B*wp**2*s
        P=1.5*wp*np.maximum(0,(alpha+2/27)*l-(1-2*alpha-2/27)*s)
        if role==1:P+=2*l*wp/9
        data.append(np.c_[wp,wp*s,*[(wp*0)+(j==role) for j in range(3)],P-U]);rights.append(P)
    vals=np.vstack(data);rhs=np.hstack(rights)
    K=2*alpha-v*M/3-B-C;L=(alpha-1/9)*h+(2*alpha-.5)*M-1/9
    sol=linprog(-np.array([1,1,1,1,7,K-L]),A_ub=csr_matrix(vals),b_ub=rhs,bounds=[(None,None)]*5+[(0,1)],options={'threads':1})
    return None if not sol.success else (-sol.fun+L,sol.x)
if __name__=='__main__':
 for t in np.arange(1,2.73,.05):
    r=fit(.32,.321,t,t+.05)
    if r:print(round(t,2),r[0],r[1][-1])
