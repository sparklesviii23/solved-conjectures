# (c) 2026 Vlad-Andrei Pomirleanu
"""Finite features of the stack distribution and flanking symbols."""

import numpy as np


def blocks(v,initial,alternate,i,j):
    n=len(initial)
    if n>512:
        raise ValueError("This basis requires the small-order metric")
    x=v.symbols
    g=v.graph
    a,b=np.ogrid[:n,:n]
    p=v.part.entries(a,b)
    # Both orientations enter the offset field. An out-of-range pair contributes zero.
    pad=np.pad(p,10)
    r=np.arange(n)
    turns=[np.sqrt(pad[i+10+u,j+10+z]) for u in range(-4,5) for z in range(-6,7)]
    for off in (-10,-9,-8,-7,7,8,9,10):
        turns.extend([pad[i+10+off,j+10],pad[i+10,j+10+off]])
    open_prob=v.part.open
    ent=-(p*np.log(np.maximum(p,1.e-12))).sum(1)
    ent-=open_prob*np.log(np.maximum(open_prob,1.e-12))
    direct=p*(a<b)
    pos=direct.sum(1)
    neg=direct.sum(0)
    radial=(p*np.sqrt(abs(a-b)/n)).sum(1)
    at_risk=(p*(abs(a-b)>=12)).sum(1)
    for u in (i,j):
        turns.extend([ent[u]*.25,pos[u],neg[u],radial[u],at_risk[u]])
        for t in (2,4,8):
            smooth=np.convolve(open_prob,np.full(2*t+1,1./(2*t+1)),mode="same")
            turns.append(smooth[u])
    fields={"partition":np.column_stack(turns).astype("f")}
    # Count centered triplets in the two ordered sequence neighborhoods.
    same=4*x[i]+x[j]
    triple=[]
    for site in (i-1,i+1,j-1,j+1):
        right=np.where((site>=0)&(site<n),x[np.clip(site,0,n-1)],-4)
        label=4*same+right
        triple.extend((label==t)&(right>=0) for t in range(64))
    fields["triplet"]=np.column_stack(triple).astype("f")*.8
    # Compress face depth, local strand direction, and the distance between helix termini.
    desc=[]
    handed=np.where(g.body>=0,np.where(v.part.mates>r,1,2),0)
    kind=3*handed[i]+handed[j]
    entry=np.flatnonzero((g.body!=np.roll(g.body,1)) | (r==0))
    arc = np.searchsorted(entry,r,side="right")-1
    ends=np.r_[entry[1:]-1,n-1]
    lo=r-entry[arc]
    hi=ends[arc]-r
    for q in (i,j):
        for d in (lo[q],hi[q],lo[q]+hi[q]):
            desc.extend(d<=t for t in (0,1,2,4,8))
    relation=np.select([g.face[i]==g.face[j],g.parent[g.face[i]]==g.face[j],
                         g.parent[g.face[j]]==g.face[i]],(0,1,2),3)
    for key in range(9):
        ok=kind==key
        desc.extend((ok,ok*(j-i<22),ok*(j-i>n*.65)))
        for y in (initial,alternate):
            d=np.linalg.norm(y[i]-y[j],axis=1)
            desc.extend(ok&(d<cut) for cut in (8,13,22))
        desc.extend(ok&(q==relation) for q in range(4))
    for k in (0,1):
        for z in (0,1):
            a=(lo if k==0 else hi)[i]
            b=(lo if z==0 else hi)[j]
            desc.extend([(a<=u)&(b<=w) for u in (0,1,3) for w in (0,1,3)])
    fields["surface"]=np.column_stack(desc).astype("f")
    return fields
