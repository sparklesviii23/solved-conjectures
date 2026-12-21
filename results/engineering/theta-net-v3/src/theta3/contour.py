# (c) 2026 Vlad-Andrei Pomirleanu
"""Projected finite-span stress on flexible arcs and translations of screw cylinders."""

import numpy as np
from scipy.linalg import solve
from omega.ops import norm


def factors(v,cfg):
    n = len(v.graph.body)
    groups = v.geometry.cylinders
    owner = np.full(n,-1,np.int32)
    for k,row in enumerate(groups):
        owner[row.ravel()] = k
    live = owner<0
    owner[live] = len(groups)+np.arange(int(live.sum()))
    z = np.eye(int(owner.max())+1)[owner]
    z /= np.sqrt(z.sum(0))[None]
    i,j = np.ogrid[:n,:n]
    gap = np.abs(i-j)
    rates = np.array([0.,1.,.52,.23,.09,0.])
    short = n<=85
    extension = cfg.short_extension if short else cfg.medium_extension
    chords = np.array([0.,cfg.contour_bond,11.38*extension,15.78*extension,19.5*extension,0.])
    active = owner[:,None]!=owner[None,:]
    w = rates[np.minimum(gap,5)]*active
    d = chords[np.minimum(gap,5)]
    # The admissible subspace has one translation per body and one per free vertex.
    laplace = z.T @ (np.diag(w.sum(1))-w) @ z
    lam = cfg.contour_ridge
    inv = z @ solve(laplace+lam*np.eye(len(laplace)),z.T,assume_a="pos")
    scale = cfg.short_contraction if short else cfg.medium_contraction
    return (*(np.ascontiguousarray(t,"f") for t in (w,d,z@z.T,inv)),lam,scale,
            cfg.contour_steps,cfg.contour_drive if short else cfg.medium_drive)


def translated(x,project,scale,strength):
    """Apply the trace-free part of a normalized second moment to body centers."""
    zero=x-x.mean(1,keepdims=True)
    center=project@zero
    target=x+(scale-1.)*center
    if strength:
        gram=zero.swapaxes(1,2)@zero/((zero*zero).sum(-1).sum(-1)[:,None,None]+1.e-6)
        target=target+strength*(center@gram-center/3.)
    return target


def action(o,b,x,dipoles):
    from .origami import distances,laplace_action
    weight,chords,project,inv,ridge,scale,steps,drive = b["contour"]
    target = translated(x,project,scale,b.get("anisotropy",0.))
    if "body_shift" in b:
        target = target+b["body_shift"][None]
    x = target
    eta = b.get("closure",0.) if dipoles is not None else 0.
    repel = b.get("clearance_rate",0.)
    if repel:
        k = o.ids(len(weight))
        allowed = o.float(o.xp.abs(k[:,None]-k[None,:])>1)
    for it in range(steps):
        d = distances(o,x,1.e-3)
        f = laplace_action(weight*(chords/d-1.),x)
        if repel:
            v = repel*allowed*o.clip(b["clearance_radius"]/d-1.,0.,3.)
            row = v.sum(-1,keepdims=True)
            f = f+laplace_action(v/(1.+.5*(row+row.swapaxes(-1,-2))),x)
        if dipoles is not None and drive>0. and eta==0.:
            poles = dipoles.columns
            lever = poles.swapaxes(1,2) @ x
            stress = (dipoles.lengths[None]/norm(o,lever,.16)-1.)[...,None]*lever
            f = f+drive*(poles@stress)
        x = x+.83*(inv@(f+ridge*(target-x)))
        if eta:
            # One stored right inverse supplies all radial steps.
            lever = dipoles.columns.swapaxes(1,2) @ x
            ratio = o.xp.sqrt(dipoles.lengths[None]**2+.16)/norm(o,lever,.16)
            x = x+eta*(dipoles.extension@((ratio-1.)[...,None]*lever))
    return x-x.mean(1,keepdims=True)

