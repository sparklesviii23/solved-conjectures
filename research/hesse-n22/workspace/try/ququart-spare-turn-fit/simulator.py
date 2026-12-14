"""Floating search for a different ternary rule. Positivity requires a separate exact check."""
import sys
import numpy as np
from scipy.optimize import linprog, minimize
from itertools import product
from fractions import Fraction as F
import inspect
import star_reference as sr
import verify4 as V
exec(inspect.getsource(sr.minors).replace('F(', 'ratio('),globals()|{'ratio':lambda a,b=1:a/b,'combinations':__import__('itertools').combinations},namespace:={})
minor=namespace['minors']
def shapes(z, P):
    t,r,s,w=P.T
    par=[*z[:10],0,0,0,0,z[10]]
    _,_,_,diag,off,_,spare=minor(par,t,r,s,w,4)
    d=np.zeros((len(P),3,3),complex)
    for i,c in enumerate(diag): d[:,i,i]=c
    p=r,(1-r)*s,(1-r)*(1-s)
    for j,(i,k) in enumerate([(0,1),(0,2),(1,2)]):
        a,b=off[j]
        d[:,i,k]=(a+b*((2*w-1)+2j*np.sqrt(w*(1-w))))*np.sqrt(p[i]*p[k])
        d[:,k,i]=d[:,i,k].conj()
    return d,np.broadcast_to(spare,(len(P),))
def test(P,z):
    d,s=shapes(z,P)
    u,v=np.linalg.eigh(d)
    m=np.minimum(s,u[:,0])
    return m, v[:,:,0], s<u[:,0]
def cuts(P,z):
    m,u,spare=test(P,z)
    rows=[]
    for a in list(np.eye(11))+[np.zeros(11)]:
        M,s=shapes(a,P)
        d=np.einsum('bi,bij,bj->b',u.conj(),M,u).real
        rows.append(np.where(spare,s,d))
    C=np.array(rows).T
    C[:,:11]-=C[:,11,None]
    return C
def find(z,seed=1,eps=1.e-6,starts=40):
    rng=np.random.default_rng(seed)
    P=np.concatenate([np.array(list(product(np.linspace(0,1,7),repeat=4))),rng.beta(.55,.55,(8000,4)),rng.random((4000,4)).round(1)])
    m=test(P,z)[0]
    idx=np.argsort(m)
    worst=P[idx[0]]
    mask=np.min([np.searchsorted(np.sort(m),eps),128])
    Q=P[idx[:max(5,mask)]]
    ps=[]
    if starts:
        for i in np.r_[idx[:10],rng.choice(idx[:400],starts,False)]:
            sol=minimize(lambda x:test(x[None,:],z)[0][0],P[i],method='L-BFGS-B',bounds=[(0.,1.)]*4,tol=1.e-12)
            if sol.fun<eps and all(np.linalg.norm(sol.x-y)>1.e-4 for y in ps):ps.append(sol.x)
        if ps:Q=np.vstack([Q,np.array(ps)])
    err=test(Q,z)[0]
    return err.min(),cuts(Q,z)
def rows(v,z):
    par=[*map(F,z[:10]),0,0,0,0,F(z[10])]
    V.ADAPTIVE=par
    w,same,gain,poly=V.poly4(F(str(v)))
    return np.array([w,same,gain,*[x for p in poly for x in p]],float)
def mapz(v):
    c=rows(v,np.zeros(11))
    return np.vstack([rows(v,z)-c for z in np.eye(11)]+[c])
def uniform(v,m,adaptive=0):
    # Uniform p,s moment relaxation. Conditional pair iid, x in [0,1], y=a/s
    # E[1]=15/16, E[x]=3/16, E[y]=1/4, E[4xy] >= 1-v/K
    R=mapz(v); p=1/16
    w,same,gain=R[:,:3].T; U,VV,Y,X=R[:,3:].reshape((12,4,4)).transpose(1,0,2)
    G=w+3*v*same*p**2+gain*(v*(1-m)/4 if not adaptive else -1/12)
    G[-1]-=v
    G2=(U+VV)*3*p; G3=(Y+X)*3*p
    if adaptive:G3[:,1]+=gain*16/9
    A=[]
    for x in np.linspace(0,1,301):
        b=np.array([1,x,x*x,x**3])
        for y in (0.,min(v*(1-x)**.5,1-x)):
            d=G2@b+y*(G3@b)
            A.append(np.r_[-d[:-1],1,x,y,4*x*y,-d[-1]])
    rot=.14
    floor=(1-v/.842-3.07*rot**2/v*(1-4*p))/(1-2*rot/v)
    c=np.r_[G[:-1],1-p,.25-p,.25,floor]
    return np.vstack(A),c,G[-1]
def main(v=.61,m=.8,adaptive=0,eps=1.e-5):
    A,c,g=uniform(v,m,adaptive)
    z0=np.array(sr.parameters(sr.QUQUART),float)[list(range(10))+[14]]
    bounds=[(-5.,5.)]*10+[(0.,5.)]+[(-5.,5.)]*3+[(0.,5.)]
    z=z0
    rng=np.random.default_rng(42)
    for it in range(120):
        err,C=find(z,it,eps*.99,starts=36 if it>=3 else 0)
        if it>0:
            print(it,'margin',val,'w same gain',rows(v,z)[:3],'worst',err,'z',z if it%10==0 else '')
            if it>=3 and err>=0:break
        else:
            print('old',rows(v,z)[:3],err,flush=True)
            M=np.vstack([np.asarray(list(product(np.linspace(0,1,5),repeat=4))),rng.random((500,4))])
            C=np.vstack([C,cuts(M,z),*[cuts(M[:500],rng.normal(0,1,11)) for _ in range(3)]])
        A=np.vstack([A,np.c_[-C[:,:11],np.zeros((len(C),4)),eps-C[:,11]]])
        sol=linprog(-c,A_ub=A[:,:-1],b_ub=-A[:,-1],bounds=bounds,method='highs')
        assert sol.success,sol.message
        z=sol.x[:11]
        val=-sol.fun+g
    print('final',v,m,adaptive,val,err,repr(z.tolist()),flush=True)
if __name__=='__main__':main(float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]))
