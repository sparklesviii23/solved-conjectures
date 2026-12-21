# (c) 2026 Vlad-Andrei Pomirleanu
"""Proper fits of both global gauges and signed tetrahedra at two resolutions."""

import numpy as np
from omega.geometry import volume
from .priors import proper, screw, metric_seed, project_metric


def strain(y,stacks,shape=()):
    total = 0.0
    count = 0
    for row in stacks:
        ids = row.ravel()
        ideal = screw(len(row),shape).reshape(-1, 3)
        fit = proper(ideal, y[ids])
        total += np.sum((fit - y[ids]) ** 2)
        count += len(ids)
    return total / max(1, count)


def gauge(y,stacks,shape=()):
    """Select a global sign before imposing any local rigid coordinates."""
    a, b = strain(y,stacks,shape),strain(-y,stacks,shape)
    return (-y if a > b else y), float(abs(a - b) / (a + b + 1.0e-10))


def step_chi(x,rows):
    """Signed determinant of each adjacent rung. No factor of one sixth."""
    r=np.asarray(rows,dtype=int).reshape(-1,2)
    if len(r)<2: return np.zeros(0)
    u,v=r[:-1].T
    a,b=r[1:].T
    keep=(a==u+1)&(b==v-1)
    return np.einsum("ij,ij->i",np.cross(x[a]-x[u],x[v]-x[u]),x[b]-x[v])[keep]


def invariants(x,stacks):
    """Three alternating forms on an oriented Euclidean frame."""
    x=np.asarray(x,float)
    rods=[np.asarray(z) for z in stacks if len(z)>=2]
    local=sum(float(step_chi(x,s).sum()) for s in rods)
    cross=torsion=0.
    if len(rods)==2:
        c,d=[x[s].mean(1) for s in rods]
        a=c[-1]-c[0]
        b=d[-1]-d[0]
        cross=float(np.dot(d.mean(0)-c.mean(0),np.cross(a,b)))
    if not rods and len(x)>=4:
        j=np.rint(np.linspace(0,len(x)-1,4)).astype(int)
        torsion=float(np.linalg.det(np.diff(x[j],axis=0)))
    return np.array([local,cross,torsion])


def handedness(x,stacks,shape=()):
    form=invariants(x,stacks)
    ideal=screw(2,shape)
    ref=np.linalg.det(np.stack([ideal[1,0]-ideal[0,0],ideal[0,1]-ideal[0,0],ideal[1,1]-ideal[0,1]]))
    return float(np.sign(ref)*np.tanh(form[0]/218.)+.08*np.tanh(form[1]/600.)+.06*np.tanh(form[2]/3000.))


def coarse(graph, reference=None):
    """Use only rigid stem centroids for the far vote. Each free query has unit mass."""
    n = len(graph.body)
    group = graph.body
    w = np.eye(n, dtype="f")
    ids = np.unique(group[group >= 0])
    stars = np.zeros((n, 3), np.int32)
    ok = np.zeros(n, bool)
    if len(ids) < 3:
        # Extend a two-rung sign to its free neighbours without collapsing the endpoints.
        for stem in graph.stacks:
            for (u,v),(a,c) in zip(stem,stem[1:]):
                if a==u+1 and c==v-1:
                    stars[u]=a,v,c
                    stars[v]=c,u,a
                    ok[u]=ok[v]=True
        if n>=4:
            for i in np.flatnonzero(~ok):
                if len(ids)==0:
                    stars[i]=[(i+k)%n for k in (n//3,2*n//3,n-1)]
                else:
                    endpoints=[int(x) for r in graph.stacks for x in r[[0,-1]].ravel()]
                    candidates=list(dict.fromkeys([j for j in endpoints if i!=j]+[(i+k)%n for k in (1,2,3)]))
                    stars[i]=candidates[:3]
                ok[i]=len(set(stars[i]))==3
        return w, stars, ok
    leaders = []
    for stem in ids:
        sites = np.flatnonzero(group == stem)
        leaders.append(int(sites[0]))
        w[sites] = 0
        w[np.ix_(sites, sites)] = 1. / len(sites)
    centers = None if reference is None else w @ reference
    for i in range(n):
        choices = [j for j in leaders if group[j] != group[i]]
        choices.sort(key=lambda j: (abs(j-i), j))
        if len(choices) < 3:
            continue
        a, b = choices[:2]
        for c in choices[2:]:
            if centers is not None:
                x, y = centers[b]-centers[a], centers[c]-centers[a]
                if np.linalg.norm(np.cross(x,y)) <= 1.e-5 * max(1.,np.linalg.norm(x)*np.linalg.norm(y)):
                    continue
            stars[i] = a,b,c
            ok[i] = True
            break
    return w, stars, ok


def reference_shape(cfg,n):
    """Continue the pitch and twist from the reference to the fitted screw."""
    from .priors import RADIUS,TWIST,PHASE,HEIGHT,PITCH
    ref = RADIUS,TWIST,PHASE,HEIGHT,PITCH
    shape = cfg.short_shape if n<=85 else cfg.medium_shape
    fraction = cfg.short_mix if n<=85 else cfg.medium_mix
    if not 0.<=fraction<=1.:
        raise ValueError("Screw continuation")
    if fraction==1. or not shape:
        return shape
    if fraction==0.:
        return ref
    return tuple(x+fraction*(y-x) for x,y in zip(ref,shape))


def scaffolds(prior, bond, local, geometry, cfg):
    """Both global alternatives use only positive-determinant stack fits."""
    raw = metric_seed(prior)
    stacks = geometry.cylinders
    shape = reference_shape(cfg,len(raw))
    y, confidence = gauge(raw,stacks,shape) if cfg.orient else (raw, 0.0)
    if cfg.orient and len(stacks)<3:
        sign=handedness(y,stacks,shape)
        if sign < 0: y=-y
        confidence=abs(sign)

    def fit(z):
        return project_metric(prior, bond, local, stacks, rounds=cfg.anchor_steps,seed=z,shape=shape)

    x = fit(y)
    alt = fit(-y) if cfg.orient else x
    return x, alt, y, confidence


def signed(o, x, info):
    centroid, stars, valid = info
    return o.xp.tanh(volume(o, (centroid @ x) / 11.0, stars)) * o.float(valid)


def cost_difference(first, second, prediction, valid):
    """Factor two squared errors at each site before reducing the signed margin."""
    return ((second - first) * (second + first - 2.0 * prediction) * valid).mean()


def votes(o, b, local, global_value):
    """Compare local stars and centroid tetrahedra on both right-handed fits."""
    xp = o.xp
    coarse = b["coarse"]
    first = b.get("vote_initial",b["initial"])
    second = b.get("vote_other",b["other"])

    def near(x):
        return xp.tanh(volume(o, x / 5.9, b["stars"]))

    near_cost = cost_difference(near(first), near(second), local, o.float(b["star_valid"]))
    far_cost = cost_difference(
        signed(o, first, coarse), signed(o, second, coarse), global_value, o.float(coarse[2])
    )
    # The unprojected scaffold provides an odd signed-volume tie statistic.
    y = b["scaffold"]
    raw = xp.tanh(volume(o, y / 5.9, b["stars"]))
    correlation = (o.float(b["star_valid"]) * raw * local).mean()
    return near_cost, far_cost, correlation


def orient(o, b, local, global_value):
    xp = o.xp
    near, far, correlation = votes(o, b, local, global_value)
    score = (
        near
        + b["angle_weight"] * far
        + b["raw_weight"] * correlation
        + b["hand_weight"] * b["hand_score"]
        + b.get("tetra_vote",0.)
    )
    first, second = b["initial"], b["other"]
    use_first = o.stop(score >= 0.0)
    return xp.where(use_first, first, second), score
