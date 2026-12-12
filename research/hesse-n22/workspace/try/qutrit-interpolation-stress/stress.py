"""Stress the actual mark-0 ternary blocks averaged over both remaining orders."""
import contextlib,io
import numpy as np
from itertools import permutations
with contextlib.redirect_stdout(io.StringIO()):
    import numerics as n
from data import rows,triples,frame,W,ZONES
alpha=(1-n.t)/3
R=1/alpha-2
I=np.eye(3)
def P(x):
    return x[...,None]*x[...,None,:].conj()
def tr(x):
    return x.trace(axis1=-2,axis2=-1).real
def norm(x):
    return np.linalg.norm(x,axis=(-2,-1))
def trans(x):
    return x.swapaxes(-1,-2)
def generators(V):
    G=trans(V).conj()@V
    D=np.linalg.det(G).real
    E=V@(G@G-3*G+(9-tr(G@G))[...,None,None]/2*I)
    J=D[...,None,None]*V
    B=trans(n.a*E+n.b*J+n.c*J@G).copy()
    M=np.zeros((*B.shape,3),complex)
    xx={u:abs(G[...,u[0],u[1]])**2-.25 for u in n.pairs}
    S=sum(xx.values())
    for i,j in n.pairs:
        k=3-i-j
        t=(3*xx[i,j]-1.8*S)[...,None]
        def vec(c,h):
            return t*(c[0]*J[...,h]+c[1]*E[...,h])
        r,s,f=n.rule[0,1]
        for l,h in [(0,i),(0,j),(2,k)]:
            B[...,h,:]-=vec(r[l],h)
            M[...,h,:,:]+=P(vec(f[l],k))
            M[...,h,:,:]+=P(vec(s[l],h)) if l==0 else .5*(P(vec(s[l],i))+P(vec(s[l],j)))
    return M+P(B)
def check():
    rng=np.random.default_rng(763)
    V=rng.standard_normal((12,3,3))+1j*rng.standard_normal((12,3,3))
    V/=np.linalg.norm(V,axis=1,keepdims=True)
    M=generators(V)
    T=np.zeros_like(M)
    for p in permutations(range(3)):
        for j,g in enumerate(V):
            T[j,p[0]]+=n.generators(g[:,p])[0]/2
    print('ordered control',np.max(abs(M-T)))
    assert np.max(abs(M-T))<1.e-12
def stress(r,w):
    tri=triples(r.shape[1])
    g=r[:,tri]
    M=generators(trans(g))
    mu=w[:,tri].prod(axis=2)
    L=tr(M)
    avg=L.mean(axis=-1)
    bal=norm(M.sum(axis=2)-avg[...,None,None]*I)
    off=np.max(abs(L-avg[...,None]),axis=-1)
    err=np.maximum(off,bal).max(axis=-1)
    def agg(A):
        out=np.zeros((*r.shape,3),complex)
        for h in range(3):
            np.add.at(transpose(out),tri[:,h],transpose(A[:,:,h]*mu[...,None,None]))
        return out
    def transpose(a):return a.swapaxes(0,1)
    T=agg(M)
    mass=tr(T).sum(axis=1)/3
    T/=mass[:,None,None,None]
    Q=I-P(r)
    leaks=np.linalg.eigvalsh(Q@T@Q)[...,-1]
    t=tr(T)
    excess=leaks-alpha*t
    worst=excess.sum(1)
    biased=np.where(excess>0,R,1.)*excess
    return np.stack([err,norm(T.sum(1)-I),np.max(leaks/np.maximum(t,1e-14),axis=1),worst,biased.sum(1)],axis=1)
def special():
    for x in [.2,1/3]:
        r=np.array([[np.sqrt(x),np.sqrt(1-x)*W**j if h==1 else 0,
            np.sqrt(1-x)*W**j if h==2 else 0] for h in (1,2) for j in range(3)])
        w=np.ones(6)/(3*(1-x))
        if x<1/3:
            r=np.vstack([r,I[0]])
            w=np.r_[w,1-2*x/(1-x)]
        yield 'two-trine-'+str(x),r,w
    for h in [0,.1,.25,.5,.75]:
        r=np.array([[1,0,0]]+[[0,np.sqrt((1+h)/2),W**j*np.sqrt((1-h)/2)] for j in range(3)])
        w=np.r_[1,np.ones(3)*2/(3*(1+h))]
        if h>0:
            r=np.vstack([r,I[2]])
            w=np.r_[w,2*h/(1+h)]
        yield 'completed-R-'+str(h),r,w
    g=(1+np.sqrt(5))/2
    r=np.array([np.roll([0,1,e*g],j) for e in [-1,1] for j in range(3)])
    yield 'icosahedron',r/np.sqrt(1+g*g),np.ones(6)/2
    yield 'flagged',n.F.T,np.r_[np.ones(4)/2,1]
if __name__=='__main__':
    check()
    print('local balance | frame balance | worst leakage | trace-one loss | ratio loss')
    for i,r,w in special():
        assert norm((r.T*w)@r.conj()-I)<1.e-11
        print(i,stress(r[None],w[None])[0])
    out={}
    for b in range(4,11):
        ids=[i for i in rows if int(rows[i]['n'])==b]
        for k in range(0,len(ids),80):
            sub=ids[k:k+80]
            r,w=map(np.stack,zip(*(frame(i) for i in sub)))
            z=stress(r,w)
            out.update(zip(sub,z))
    for label,ids in [('all',list(out)),('base',[i for i in out if not i.startswith('X')])]+[
            (zone,[i for i in out if i.startswith('X%02d-'%k)]) for k,zone in enumerate(ZONES)]:
        z=np.array([out[i] for i in ids])
        print(label,len(ids),'fail counts >1e-8',np.sum(z>[1.e-8,1.e-8,alpha+1.e-8,1.e-8,1.e-8],axis=0),
              'max',z.max(0))
        for i in sorted(ids,key=lambda i:float(rows[i]['v_true'] or 2))[:2]:
            print(i,rows[i]['v_true'],out[i])
    assert len(out)==len(rows)
    with open('scores.csv','w') as f:
        print('id,local_balance,frame_balance,peak_leak,trace1_loss,ratio_loss',file=f)
        for i in rows:print(i,*out[i],sep=',',file=f)
