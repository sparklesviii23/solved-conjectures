"""Finite floating-point joint-deletion scout. Run with the proof repo as cwd."""
import json, math, sys
from pathlib import Path
import numpy as np
root=Path.cwd()
sys.path[:0]=[str(root/'try/qutrit-five-interpolation'),str(root/'try/qutrit-disproof-hunt')]
from chart import rows
from full_sdp import FullSDP
N=96
rng=np.random.default_rng(585620)
S=FullSDP(4)
results=[]
for n in range(N):
    weight_case=('equal','vertex','interior')[n%3]
    if weight_case=='equal':
        c=np.full(5,.6)
    elif weight_case=='vertex':
        c=rng.permutation([.58,.58,.60,.62,.62])
    else:
        while True:
            d=rng.uniform(-.02,.02,4)
            if abs(d.sum())<.02:break
        c=.6+np.append(d,-d.sum())
    l=1-c
    geom=n//3%4
    ax=abs(l[0]-l[1]);bx=l[0]+l[1]
    miny=abs(l[3]-l[4]);maxy=l[3]+l[4]
    while True:
        t=rng.uniform(.05,.95) if geom in (0,1) else (.0001 if geom==2 else .9999)
        x=ax+t*(bx-ax)
        ay=max(miny,abs(l[2]-x));by=min(maxy,l[2]+x)
        if ay<by:break
    z=rng.uniform(.05,.95) if geom==0 else (.0001 if geom in (1,2) else .9999)
    y=ay+z*(by-ay)
    phi,psi=(rng.choice([0.,math.pi],2) if n//12%3==0 else rng.uniform(0,2*math.pi,2))
    basis=np.asarray(rows([*l[:4],x,y],math.sqrt))
    v=basis[:,0,:]+np.exp(1j*np.array([phi,phi,0,psi,psi]))[:,None]*basis[:,1,:]
    E=v[:,:,None]*v[:,None,:].conj()
    assert abs(E.trace(axis1=1,axis2=2)-c).max()<2e-10
    assert np.max(abs(sum(E)-np.eye(3)))<2e-10
    P=E/c[:,None,None]
    overlap=np.einsum('iab,jba->ij',P,P).real
    gs=1/np.sqrt(1-c)-1
    probs=c/gs
    probs/=sum(probs)
    white=np.zeros(5)
    bs=[]
    for i in range(5):
        incl=np.arange(5)!=i
        M=np.eye(3)+gs[i]*P[i]
        four=M@E[incl]@M
        b=S.solve(four)
        assert np.isfinite(b),(n,i)
        bs.append(float(b))
        t=overlap[i,incl]
        white[incl]+=probs[i]*((1/b-1)*(1+c[i]*t/(1-c[i]))+3*gs[i]**2*t)
    results.append(dict(id=n,category=weight_case,shape_class=geom,weights=c.tolist(),x=x,y=y,angles=[phi,psi],deletion_levels=bs,white=white.tolist(),visibility=float(1/(1+max(white)))))
out=Path(__file__).with_name('scout.json')
out.write_text(json.dumps({'seed':585620,'frames':results},indent=1))
worst=min(results,key=lambda f:f['visibility'])
print(len(results),sum(r['visibility']<=.75 for r in results),worst,flush=True)
