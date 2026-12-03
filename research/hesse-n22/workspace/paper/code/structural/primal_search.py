"""Propose volume-polar responses with an independently optimized binary repair."""
import numpy as np, cvxpy as cp, itertools, json
from pathlib import Path
from fractions import Fraction as F
out=Path(__file__).resolve().parent
def make(d,seed):
    n=d+2;rng=np.random.default_rng(seed)
    G=[[F(i==j) for j in range(d)] for i in range(n)]
    for _ in range(27):
        i,j=rng.choice(n,2,replace=False)
        t=F(int(rng.choice([-5,-3,3,5])),11)
        c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
        G[i],G[j]=[c*x+s*y for x,y in zip(G[i],G[j])],[c*y-s*x for x,y in zip(G[i],G[j])]
    return G
def run(d,target):
    for seed in range(2384,2394):
        G=make(d,seed);f=np.array(G,float);n=len(f);I=np.eye(d)
        c=np.sum(f*f,axis=1)
        if min(c)<.04 or max(c)>.98:continue
        sets=[];masses=[];projs=[];Us=[]
        for S in itertools.combinations(range(n),d):
            T=f[list(S)].T;q=np.linalg.det(T)**2
            if q<1e-21:continue
            l,_,r=np.linalg.svd(T);U=l@r;Us.append(U);sets.append(S);masses.append(q)
            projs.extend([q*np.outer(row,row) for row in U.T])
        L=cp.Variable();h=cp.Variable();R=cp.Variable((len(projs),n),nonneg=True)
        cs=[L>=0,L<=1,cp.sum(R,axis=1)==L];work=[0]*n;default=int(np.argmax(c));val=cp.Variable()
        caps=cp.Variable(n,nonneg=True)
        for i in range(n):
            if i==default:continue
            base=cp.reshape(np.reshape(projs,(len(projs),d*d)).T@R[:,i],(d,d),order='C')
            E=np.outer(f[i],f[i]);D=c[i]*I/d+val*(E-c[i]*I/d)
            B=D-base;cs.extend([B-h*c[i]*I>>0,caps[i]*I-B>>0])
        cs += [cp.sum(caps)<=1-L-h]
        pr=cp.Problem(cp.Maximize(val),cs+[h==0]);v=pr.solve(solver='CLARABEL')
        if v is None or v<target+.006:continue
        pr=cp.Problem(cp.Maximize(h),cs+[val==target]);pr.solve(solver='CLARABEL')
        if h.value<.0001:continue
        print(d,seed,v,h.value,L.value,flush=True)
        scale=10**10
        data=dict(G=[[str(x) for x in row] for row in G],sets=sets,lam=str(F(round(float(L.value)*scale),scale)),default=default,
                  caps=[int(np.ceil(x*scale)) for x in caps.value],scale=scale,v=str(target),U=[np.rint(x*scale).astype('int64').tolist() for x in Us],
                  response=np.maximum(0,np.rint(R.value*scale)).astype('int64').tolist(),diagnostic=v)
        (out/f'primal{d}.json').write_text(json.dumps(data));return
    raise ValueError('no certificate')
run(3,.76);run(4,.65)
