# (c) 2026 Vlad-Andrei Pomirleanu
"""Landmark projection, rigid-body motion, and four sparse ribbon charts."""

import ctypes as ct
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from omega.ops import norm, cross
from omega.pairs import _vjp1
from .partition import inside, CORRIDOR
from .ribbon import decompose
from .teichmuller import junctions, weld
from .priors import screw, polarity
from .fast_prep import large
from .ensemble import modes, transport
from .origami import phase_energy, woodbury
from .plaquette_v2 import sparse, binding, relief

_CELLS = ct.CDLL(str(Path(__file__).resolve().parents[2] / "native/cells.dylib"))
_addr = ct.c_void_p
_int = ct.c_int
_cells = _CELLS.exclude_v2
_cells.argtypes = [_int,_int,_addr,ct.c_float,ct.c_float,_addr,_addr,_addr,_addr]
_cells.restype = _int
_landmark = CORRIDOR.landmark_v2
_landmark.argtypes = [_int,_addr,_addr,_int,_addr,_int,_addr]
_landmark.restype = _int


_project = _CELLS.project_v2
_project.argtypes = [_int,_int,_int,_addr,_addr,_addr,_addr,_addr,_int,ct.c_float]
_project.restype = _int


def project_contacts(o,x,body,rounds=40,radius=3.80):
    owner = np.ascontiguousarray(o.numpy(body[0]),np.int32)
    count = np.ascontiguousarray(o.numpy(body[3]),np.float32)
    def apply(value,seed=None):
        data = np.ascontiguousarray(o.numpy(value),np.float32)
        g = None if seed is None else np.ascontiguousarray(o.numpy(seed),np.float32)
        if data.shape[1:] != (len(owner),3) or (g is not None and g.shape != data.shape):
            raise ValueError("Invalid spatial operand")
        out = np.empty_like(data)
        status = _project(len(owner),len(data),len(count),owner.ctypes.data,count.ctypes.data,
                          data.ctypes.data,None if g is None else g.ctypes.data,
                          out.ctypes.data,rounds,radius)
        if status:
            raise ArithmeticError("Invalid spatial projection")
        return o.array(out)
    return _vjp1(o,x,apply,lambda g:apply(x,g))


def exclusions(points,radius=3.6,strength=.45,seed=None):
    x = np.require(points,np.float32,["C","A"])
    if x.ndim != 3 or x.shape[-1] != 3 or not 1<=len(x)<=4:
        raise ValueError("Invalid spatial field")
    grad = np.require(seed,np.float32,["C","A"]) if seed is not None else None
    if grad is not None and grad.shape != x.shape:
        raise ValueError("Invalid spatial adjoint")
    y = np.empty_like(x)
    energy = np.empty(len(x),"f")
    stats = np.empty((len(x),2),np.int32)
    status = _cells(x.shape[1],len(x),x.ctypes.data,radius,strength,
                    None if grad is None else grad.ctypes.data,y.ctypes.data,
                    energy.ctypes.data,stats.ctypes.data)
    if status:
        raise ArithmeticError("Invalid cell occupancy or coordinates")
    return y, energy, stats


def cell_force(o, x):
    def call(y):
        return o.array(exclusions(o.numpy(y))[0])
    def adjoint(seed):
        return o.array(exclusions(o.numpy(x),seed=o.numpy(seed))[0])
    return _vjp1(o,x,call,adjoint)


def landmarks(part,links):
    n = len(part.mates)
    idx = np.linspace(0,n-1,32,dtype=np.int32)
    links = np.ascontiguousarray(links,dtype=np.int32).reshape(-1,2)
    d = np.empty((32,n),"f")
    if _landmark(n,part.mates.ctypes.data,links.ctypes.data,len(links),idx.ctypes.data,len(idx),d.ctypes.data):
        raise ValueError("Invalid ribbon metric graph")
    return idx,d


def nystrom(part,links):
    """Classical centering uses the landmark centroid. Only the 32 by 32 block is diagonalized."""
    idx,d = landmarks(part,links)
    q = d*d
    w = q[:,idx]
    block = -.5*(w-w.mean(0)-w.mean(1,keepdims=True)+w.mean())
    lam,r = np.linalg.eigh(block)
    basis = polarity(r[:,-3:][:,::-1])/np.sqrt(np.maximum(lam[-3:][::-1],1.e-4))
    gram = -.5*(q-q.mean(0)-w.mean(1,keepdims=True)+w.mean())
    y = 5.9*(gram.T @ basis)
    # Resolve exact geodesic ties on short unobserved side branches.
    phase = np.arange(len(y),dtype="f")
    y += 1.75*np.column_stack((np.sin(phase*1.17),np.cos(phase*1.17),np.sin(.73*phase)))
    # Add a smooth contour detail for cells whose landmark coordinates coincide.
    omega = np.array([.039,.028,.018],np.float32)
    y += np.sin(phase[:,None]*omega)*(2.4/omega)[None]
    return (y-y.mean(0)).astype("f")


def controls(n,cylinders):
    """Compact body membership. A free site is an independent singleton."""
    groups = len(cylinders)
    owner = np.full(n,-1,np.int32)
    template = np.zeros((n,3),"f")
    if groups:
        lengths = np.asarray(list(map(len,cylinders)),np.int32)
        order = np.concatenate(cylinders).ravel()
        owner[order] = np.repeat(np.arange(groups),2*lengths)
        rung = np.arange(len(order))//2 - np.repeat(np.cumsum(lengths)-lengths,2*lengths)
        template[order] = screw(int(lengths.max()))[rung,np.arange(len(order))%2]
    fixed = owner>=0
    owner[~fixed] = np.arange((~fixed).sum()) + groups
    key = np.argsort(owner,kind="stable").astype(np.int32)
    counts = np.bincount(owner).astype(np.int32)
    ends = np.cumsum(counts,dtype=np.int32)
    if np.any(counts<=0) or ends[-1]!=n:
        raise ValueError("Nonpartitioning body assignment")
    return (owner,key,ends,counts.astype("f"),fixed),template,groups


def project_bodies(x,body,template,groups):
    """A positive determinant rotation acts on each screw template."""
    if not groups:
        return x
    owner,order,ends,counts,fixed = body
    start = np.r_[0,ends[:groups-1]]
    ids = order[:ends[groups-1]]
    def center(v):
        return np.add.reduceat(v[ids],start,axis=0)/counts[:groups,None]
    source = template[ids]-center(template)[owner[ids]]
    target = center(x)
    cov = np.add.reduceat(source[:,:,None]*(x[ids]-target[owner[ids]])[:,None,:],start,axis=0)
    u,_,v = np.linalg.svd(cov)
    u[:,:,-1] *= np.where(np.linalg.det(u@v)[:,None]<0,-1.,1.)
    rot = u@v
    y = x.copy()
    y[ids] = (source[:,None,:] @ rot[owner[ids]])[:,0,:] + target[owner[ids]]
    return y


def project_band(b,body,template,groups,steps=6):
    from scipy.linalg import solveh_banded
    _,z,c,diag,off=b["wood"]
    band = np.stack((diag,np.r_[off,np.float32(0)]))
    x = b["initial"]
    col = b["col"]
    d0 = b["prior"]
    weight = (.25*b["local"]+.006)*b["keep"]
    for _ in range(steps):
        delta = x[:,None]-x[col]
        dist = np.sqrt((delta*delta).sum(-1)+.16)
        force = (delta*(weight*(d0/dist-1.))[...,None]).sum(1)
        chain = np.diff(x,axis=0)
        stress = .34*(5.9/np.sqrt((chain*chain).sum(-1)+.16)-1.)
        force[:-1] -= stress[:,None]*chain
        force[1:] += stress[:,None]*chain
        force += exclusions(x[None],strength=.7)[0][0]
        u = solveh_banded(band,force,lower=True,check_finite=False) - z@(c@force)
        x = project_bodies(x+u,body,template,groups)
    return np.ascontiguousarray(x-x.mean(0),"f")


def fields(x,part,graph,welds):
    """Recover both directional band marginals, their escort law and cut fields."""
    n = len(x)
    base = np.eye(4,dtype="f")[x]
    free = part.open[:,None]
    opposite = np.zeros_like(base)
    cold = np.zeros_like(base)
    for k in range(1,part.p.shape[1]):
        p = part.p[:-k,k,None]
        opposite[:-k] += p*base[k:]
        opposite[k:] += p*base[:-k]
        cold[:-k] += (p*p)*base[k:]
        cold[k:] += (p*p)*base[:-k]
    if part.mass is not None:
        mu = part.mass[:,None]
        opposite += mu*base[part.far]
        cold += mu*mu*base[part.far]
    norm2 = cold.sum(1,keepdims=True)+free*free+1.e-12
    cold /= norm2
    degree = graph.degree[graph.face]
    state = np.column_stack((base,np.roll(base,-1,0),np.roll(base,1,0),opposite,free,
                             graph.body>=0,np.log1p(degree)*.5,np.minimum(graph.corner,8)*.125))
    state[0,8:12]=0
    state[-1,4:8]=0
    factors = transport(x,part.open,True)
    depth = np.cumsum(np.where(part.mates<0,0,np.sign(part.mates-np.arange(n))))
    cut = np.column_stack((np.tanh(depth/8),np.tanh(degree/3),
                           np.tanh(graph.corner/3),graph.body>=0)).astype("f")
    v = SimpleNamespace(symbols=x,part=part,factors=factors,geometry=SimpleNamespace(edges=welds))
    wave = modes(v,opposite,sparse=(cold,free*free/norm2,cut))
    return np.ascontiguousarray(state,"f"),wave,cut


def prepare_ribbon(feats,cfg):
    x = np.asarray(feats[:,:4],np.float32)
    n = len(x)
    word = x.argmax(1).astype(np.int32)
    if not np.array_equal(x,np.eye(4)[word]):
        raise ValueError("A one-hot alphabet is required")
    part = inside(word)
    g = decompose(part.mates)
    if g.genus:
        raise ValueError("Nonplanar backbone")
    choices = junctions(g,cfg.medium_bridge,cfg.short_stack,cfg.long_stack,cfg.medium_bulges) if cfg.coaxial else ()
    seams,cylinders = weld(g.stacks, choices)
    welded = tuple(item.opposite for item in seams)
    body,template,groups = controls(n,cylinders)
    initial = project_bodies(nystrom(part,welded),body,template,groups)
    state,wave,cut = fields(word,part,g,welded)
    b = large(state,wave,part.pairs,cfg,True,initial,welded,True,cut)
    b["initial"] = project_band(b,body,template,groups)
    kind = b.pop("kind")
    b.pop("run")
    b.pop("paths")
    col = b["col"]
    gap = np.abs(np.arange(n)[:,None]-col)
    bond = b["bond"]
    junction = kind==2
    eligible = (gap>=12)&b["keep"]&~junction&(kind!=1)
    eligible &= (g.body[:,None]<0)|(g.body[:,None]!=g.body[col])
    exposure = part.open[:,None]*part.open[col]
    prior = (.70*exposure+.42*cut[col,1]-.5).astype("f")
    b.update(sparse_ribbon=True,body=body, mates=part.mates,
             weld=junction, seams=np.asarray(welded,np.int32).reshape(-1,2),
             eligible=eligible, active=eligible, center=(kind==1)&~bond,
             log_prior=prior, exposure=exposure, compliance=cfg.compliance,
             plaque=(cfg.parallel,cfg.square,cfg.threshold_patch,cfg.separation),
             binding=cfg.binding, collective=cfg.collective,beta=cfg.beta,
             flank=cfg.flank,relief_width=cfg.relief_width,genus=g.genus,
             stats=part.statistics,stem_count=len(g.stacks))
    return b

def body_mean(o,body,field):
    """Fixed body permutation and integer prefix differences. This projector is self-adjoint."""
    from omega.dyadic import exponent, encode, decode
    owners,order,ends,count,_ = body
    xp = o.xp
    def apply(x):
        e = exponent(o,x)
        v = encode(o,x[:,order],e)
        run = xp.cumsum(v,dim=1) if o.is_torch else xp.cumsum(v,axis=1)
        tail = run[:,ends-1]
        q = tail - o.cat((tail[:,:1]*0,tail[:,:-1]),1)
        # Accumulated words may exceed 30 bits. Decode precedes the mean.
        avg = decode(o,q,e)/count[None,:,None]
        return avg[:,owners]
    return _vjp1(o,field,apply,apply)


def rigid_step(o,body,x,regular,drive):
    center = body_mean(o,body,x)
    v = x-center
    force = regular + drive
    torque = cross(o,v,force)
    inertia = (v*v).sum(-1,keepdims=True)
    data = body_mean(o,body,o.cat((force,torque,inertia)))
    w = .36 * data[...,3:6] / (data[...,6:] + .6)
    turn = 2*cross(o,w,v+cross(o,w,v))/(1.+(w*w).sum(-1,keepdims=True))
    return x + data[...,:3] + turn


def collapse(o,b,s,fields,prior,steps=9):
    from .model import channels
    xp = o.xp
    n,m = b["col"].shape
    order, dipoles = sparse(o,b,fields["log_ratio"],fields["d1"])
    flank = relief(o,b,dipoles)
    col = b["col"]
    relief_mask = xp.maximum(flank[:,:,None],flank[:,col])
    release = 1. - b["flank"]*relief_mask*o.float(b["eligible"])[None]
    x = xp.broadcast_to(b["initial"][None],(4,n,3))
    mask = o.float(b["keep"])
    strength = .048*fields["confidence"]/m
    base = (.46*o.float(b["bond"])+.23*b["local"])*mask
    atten = o.clip(.87*b["exposure"]+.95*o.float(b["active"]),0.,.99)
    d0 = fields["d0"]
    def displacement(z):
        u = channels(o,s,z.swapaxes(0,1).reshape(n,12))
        nodes = u.reshape(n,m,4,3).moveaxis(2,0)
        return z[:,:,None]-nodes
    for _ in range(steps):
        diff = displacement(x)
        length = norm(o,diff,.16)
        scale = (1.-atten*o.float((length<d0)&b["eligible"]))*release
        w = (base + strength*mask*scale)*(d0/length-1.)
        force = (w[...,None]*diff).sum(2)
        # A pivot cannot remove an observed backbone spring.
        delta = x[:,1:]-x[:,:-1]
        t = .19*(5.9/norm(o,delta,.16)-1.)
        edge = t[...,None]*delta
        pad = o.zeros((4,1,3))
        force = force + o.cat((pad,edge),1) - o.cat((edge,pad),1)
        regular = woodbury(o,b["wood"],force) + cell_force(o,x)
        lever = dipoles.columns.swapaxes(1,2) @ x
        demand = (xp.sqrt(dipoles.lengths[None]**2+.16)/norm(o,lever,.16)-1.)[...,None]*lever
        drive = dipoles.extension @ (.62*demand)
        x = rigid_step(o,b["body"],x,regular,drive)
        x = x-x.mean(1,keepdims=True)
    x = project_contacts(o,x,b["body"])
    d = norm(o,displacement(x),1.e-6)
    strain = (.35*base*(d-d0)**2).sum(-1).sum(-1)
    phase = phase_energy(o,d,fields["P"],fields["d1"],d0)
    far = (.1*phase*o.float(b["eligible"])).sum(-1).sum(-1)/m
    _,clash,stats = exclusions(o.numpy(o.stop(x)))
    energy = strain + far + binding(o,b,x,dipoles) + 1.6*o.array(clash)
    chosen = o.float(o.ids(4)==xp.argmin(o.stop(energy)))
    y = (chosen[:,None,None]*x).sum(0)
    return dict(X=y, E=energy, sheets=x, order=order,clashes=o.array(stats),**fields)

