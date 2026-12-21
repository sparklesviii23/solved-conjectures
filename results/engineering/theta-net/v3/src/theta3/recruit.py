# (c) 2026 Vlad-Andrei Pomirleanu
"""Training-group contact calibration and discrete, robust, three-centre selection."""
from pathlib import Path
from functools import lru_cache
import json
import numpy as np
from scipy.special import expit
from scipy.spatial.distance import cdist

def feasibility(d,piv,eta=.22,d0=5.9):
    idx=np.unique(piv)
    if not len(idx) or eta<=0 or d0<=0: raise ValueError("Triangle parameters")
    ans=np.zeros_like(d,dtype=float)
    for k in idx:
        ans+=expit((d[:,k,None]+d[k,None,:]-d)/(eta*(d+d0)))
    return np.ascontiguousarray(ans/len(idx),'f')

def attributes(v,i,j):
    """Tertiary predictors measured before use of any fitted coordinate field."""
    n=len(v.symbols)
    sym=v.symbols
    a,b=sym[i],sym[j]
    gap=j-i
    body=v.graph.body
    f=v.graph.face
    access=v.part.open
    cols=[np.ones(len(i)),np.log(gap/12.),gap/n,1./gap*12,
          np.sqrt(v.separation[i,j]),v.shifted[i,j],v.raw[i,j]*.1,v.prior[i,j],v.motif[i,j],
          v.mass[i,j] if v.mass.shape==(n,n) else v.part.entries(i,j),
          (f[i]==f[j]),(body[i]<0),(body[j]<0),access[i],access[j],
          (i<4),(n-1-j<4),np.minimum(i,n-1-j)/n]
    for k in range(1,5): cols.append(v.kind[i,j]==k)
    for k in range(16): cols.append(4*a+b==k)
    for offset in (-3,-2,-1,1,2,3):
        left,right=i+offset,j-offset
        good=(left>=0)&(right<n)
        s=sym[left.clip(0,n-1)]+sym[right.clip(0,n-1)]
        cols.extend((good&(s==3),good&(s==5)))
    return np.column_stack(cols).astype('f')

@lru_cache(None)
def rule(family):
    p=Path(__file__).resolve().parents[2]/"protocol/contacts.json"
    if not p.exists(): return None
    return json.loads(p.read_text())["tasks"][family]

def precompute(v,prior,piv,active,family):
    enabled=np.triu(active,1)
    i,j=np.where(enabled)
    c=np.zeros_like(prior,'f')
    calibration=rule(family)
    strength=.24
    reward=19. if len(c)<=85 else 31.
    if calibration and len(i):
        z=attributes(v,i,j)@np.asarray(calibration["coefficients"],'f')
        med=np.median(z)
        z=np.clip((z-med)/(np.median(abs(z-med))+.12),-6.,6.)
        c[i,j]=c[j,i]=z
        strength=calibration["strength"]
        reward=calibration["reward"]*(.78 if len(c)<=85 else 1.)
    ids=piv if len(piv)<=8 else np.linspace(0,len(prior)-1,8,dtype=int)
    return dict(feasible=feasibility(prior,ids),population=int(len(i)),cross_fit=c,
                intensity_weight=float(strength),binding=float(reward))

def normalize(o,h,b):
    # The median is taken over eligible unordered edges. Its variation stops at recruitment.
    z=o.stop(h)
    n=len(z)
    i=o.ids(n)
    allowed=b["active"]&(i[:,None]<i[None])
    count=b["population"]
    if count==0: return z*0.
    def midpoint(v):
        a=o.xp.where(allowed,v,1.e20).reshape(-1)
        values=o.xp.sort(a)
        if o.is_torch: values=values.values
        return .5*(values[(count-1)//2]+values[count//2])
    center=midpoint(z)
    spread=midpoint(o.xp.abs(z-center))
    score=(z-center)/(spread+1.e-5)
    score=o.clip(score,-12.,12.)+b["intensity_weight"]*b["cross_fit"]
    return o.stop(b["feasible"]*score)

def select(o,h,b):
    from .plaquette import smooth
    xp=o.xp
    n=len(h)
    ids=o.ids(n)
    i,j=ids[:,None],ids[None,:]
    field=normalize(o,h,b)
    active=b["active"] & (i<j)
    if not b["cavity"]: active=active&(i>j)
    p,q,_,_=b["plaque"]
    score=smooth(o,field,active,p,q)
    order=o.zeros((n,n))
    allowed=active
    coordinates=[]
    for k in range(3):
        at=xp.argmax(xp.where(allowed,score,-1.e8).reshape(-1))
        a,c=at//n,at%n
        coordinates.append(o.stack((a,c)))
        di,dj=xp.abs(i-a),xp.abs(j-c)
        near=(di<=1)&(dj<=1)
        choice=active&near&allowed.reshape(-1)[at]
        # Exclude a radius-two band at either endpoint, including crossed contacts.
        overlap=(di<=2)|(dj<=2)|(xp.abs(i-c)<=2)|(xp.abs(j-a)<=2)
        allowed=allowed&(~overlap)
        order=order+(k+1)*o.float(choice|choice.T)
    return o.stop(order),o.stop(o.stack(coordinates,0)),field
