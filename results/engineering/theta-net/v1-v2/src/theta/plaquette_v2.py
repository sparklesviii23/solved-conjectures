# (c) 2026 Vlad-Andrei Pomirleanu
"""Rank-one patch incidence, three-dimensional Schur solves and hinge relief."""

from dataclasses import dataclass
from omega.ops import cross, norm


@dataclass
class Dipoles:
    columns: object
    extension: object
    lengths: object
    evidence: object
    enabled: object
    support: object
    hessian: object
    posterior: object


def inverse(o, h):
    """Three cofactor vectors give the adjugate of each positive Gram shift."""
    if h.shape[-2:] != (3, 3):
        raise ValueError("Expected three dipoles")
    a,b,c = h[...,0,:], h[...,1,:], h[...,2,:]
    u,v,w = cross(o,b,c), cross(o,c,a), cross(o,a,b)
    adj = o.stack((u,v,w),-1)
    det = (a*u).sum(-1)
    return adj / det[...,None,None]


def posterior(o, field, selected, beta):
    """One stable posterior and one untempered log likelihood per nonempty patch."""
    xp = o.xp
    valid = o.float(selected)
    high = o.max(xp.where(selected,field[None],-1.e8).reshape(3,-1),-1)
    active = valid.sum(-1).sum(-1) > 0
    high = xp.where(active, high, 0.)
    h = xp.where(selected,field[None]-high[:,None,None],-80.)
    mass = xp.exp(beta*h)*valid
    z = mass.sum(-1).sum(-1)
    logz = high + xp.log(o.clip((xp.exp(h)*valid).sum(-1).sum(-1),1.,1.e8))
    return mass / o.clip(z,1.,1.e8)[:,None,None], logz, active


def assemble(o,b,coeff,ell,evidence,active,support,weights):
    from .origami import woodbury
    if b["compliance"] <= 0:
        raise ValueError("A positive compliance is required")
    # Apply the inverse once to the three columns. Mask its result by sheet.
    projected = b.get("closure",0.)>0. and "contour" in b
    z = b["contour"][3]@coeff if projected else woodbury(o,b["wood"],coeff[None])[0]
    on = o.float((o.ids(4)[:,None] > o.ids(3)[None]) & active[None])
    cols = coeff[None] * on[:,None,:]
    basis = z[None] * on[:,None,:]
    gram = cols.swapaxes(1,2) @ basis
    ridge = b["closure_ridge"] if projected else b["compliance"]
    if ridge<=0.:
        raise ValueError("Nonpositive Schur ridge")
    h = .5*(gram+gram.swapaxes(1,2)) + ridge*o.eye(3)
    lift = basis @ inverse(o,h)
    return Dipoles(cols,lift,ell,evidence,on,support,h,weights)


def dense(o,b,order,short,field):
    n = len(order)
    idx = o.ids(n)
    upper = idx[:,None] < idx[None,:]
    selected = (order[None] == (o.ids(3)+1)[:,None,None]) & upper[None]
    weights, evidence, active = posterior(o,field,selected,b.get("beta",2.0))
    coeff = (weights.sum(-1)-weights.sum(1)).T
    length = (weights * short[None]).sum(-1).sum(-1)
    member = o.float(selected)
    support = (member.sum(-1) + member.sum(1)) > 0
    return assemble(o,b,coeff,length,evidence,active,support,weights)


def relief(o,b,dipoles):
    """Support in the closed three-site corridor, separately on each active sheet."""
    x = o.float(dipoles.support)
    n = x.shape[1]
    radius = b.get("relief_width",3)
    if radius < 0:
        raise ValueError("Invalid flank width")
    if radius:
        pad = o.zeros((3,radius))
        ext = o.cat((pad,x,pad),1)
        x = sum(ext[:,j:j+n] for j in range(2*radius+1))
    return o.float((dipoles.enabled @ x) > 0.)


def binding(o,b,x,dipoles):
    lever = dipoles.columns.swapaxes(1,2) @ x
    length = norm(o,lever,1.e-6)
    bayes = b.get("collective",1.25)*dipoles.evidence + b["binding"]
    return (dipoles.enabled * (.62*(length-dipoles.lengths[None])**2-bayes[None])).sum(1)


def destination(o, weights, cols, a, c):
    """Integer column sums of three patches with known centers and radius one."""
    from omega.dyadic import exponent,encode,decode
    from omega.pairs import _vjp1
    n,m = cols.shape
    if tuple(weights.shape)!=(3,n,m):
        raise ValueError("Invalid patch dimensions")
    delta = o.ids(3)-1
    rows = a[:,None]+delta
    valid = (rows>=0)&(rows<n)
    rows = o.clip(rows,0,n-1)
    target = c[:,None]+delta
    hits = (cols[rows][:,:,:,None]==target[:,None,None,:])&valid[:,:,None,None]
    assign = o.ids(n)[:,None,None]==target[None]
    def apply(x):
        # At most nine source rows can carry mass. Padding contributes zero.
        u = x[o.ids(3)[:,None],rows]
        e = exponent(o,u)
        q = encode(o,u,e)
        r = (q[...,None]*o.cast(hits,o.i64)).sum(2).sum(1)
        v = decode(o,r,e)
        return (o.float(assign)*v[None]).sum(2)
    # This is the restriction of the full incidence transpose to the live mask.
    return _vjp1(o,weights,apply,lambda g:g[cols].moveaxis(-1,0))


def sparse(o,b,field,short):
    """Select each seed on the live quotient. Sample only the nine neighboring sites."""
    xp = o.xp
    n,m = field.shape
    cols = b["col"]
    idx = o.ids(n)
    live = b["active"] & (idx[:,None] < cols)
    tau,sep = b["plaque"][2:]
    score = o.stop(field)
    allowed = live & (score > tau)
    if not b["cavity"]:
        allowed = live & (idx[:,None]<0)
    order = o.zeros((n,m))
    points, origins, targets = [], [], []
    for k in range(3):
        at = xp.argmax(xp.where(allowed,score,-1.e8).reshape(-1))
        a,c = at//m, cols.reshape(-1)[at]
        di,dj = xp.abs(idx[:,None]-a), xp.abs(cols-c)
        mask = allowed & (di<=1) & (dj<=1) & allowed.reshape(-1)[at]
        order = order+(k+1)*o.float(mask)
        allowed = allowed & ((di>=sep)|(dj>=sep))
        points.append(mask)
        origins.append(a)
        targets.append(c)
    selected = o.stack(points,0)
    weights,evidence,active = posterior(o,field,selected,b.get("beta",2.0))
    ell = (weights*short[None]).sum(-1).sum(-1)
    sink = destination(o,weights,cols,o.stack(origins),o.stack(targets))
    coeff = weights.sum(-1).T-sink
    support = xp.abs(o.stop(coeff.T)) > 0.
    return order, assemble(o,b,coeff,ell,evidence,active,support,weights)
