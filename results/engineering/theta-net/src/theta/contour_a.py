# (c) 2026 Vlad-Andrei Pomirleanu
"""Screened metric corrections on observed short spans and chords."""

import numpy as np
from scipy.linalg import solve


def factors(x,edges,ridge,depth=4,link=.30):
    n = len(x)
    if n>512 or ridge<=0 or not 1<=depth<=4:
        raise ValueError("Invalid contour correction")
    same = x[:,13]>.5
    label = np.cumsum(np.r_[0,np.diff(same)!=0])
    i,j = np.ogrid[:n,:n]
    gap = abs(i-j)
    within = (label[:,None]==label[None,:]) & same[:,None]
    target = np.array([0.,1.495,2.32,2.77,3.47,0.])[np.minimum(gap,5)]
    weight = np.array([0.,1.,.51,.35,.27,0.])[np.minimum(gap,5)]
    weight *= (within | (gap==1)) & (gap<=depth)
    target[(~within)&(gap==1)] = 1.50
    for u,v in edges:
        weight[u,v] = weight[v,u] = link
        target[u,v] = target[v,u] = 3.04
    lhs = np.diag(weight.sum(1)+ridge)-weight
    inverse = solve(lhs,np.eye(n),assume_a="pos")
    return tuple(np.ascontiguousarray(t,"f") for t in (weight,target,inverse))


def apply(o,x,block,ridge,steps,softening):
    from omega.ops import norm
    weight,target,base = block
    start = x
    sigma = softening**2
    target = o.xp.sqrt(target*target+sigma)
    for _ in range(steps):
        delta = x[:,None]-x[None]
        factor = weight*(target/norm(o,delta,sigma)-1.)
        force = (factor[...,None]*delta).sum(1)
        x = x+.92*(base@(force+ridge*(start-x)))
    return x



def radial_field(o,b,x,delta,r,mass,fields,rule):
    """Regress the change of a softened length on a symmetric pair design."""
    from omega.ops import norm
    import math
    if len(rule)!=29:
        raise ValueError("Radial coefficient count")
    n = len(x)
    xp = o.xp
    i = o.ids(n)
    gap = xp.abs(i[:,None]-i[None])
    loc = b["local"]
    bond = o.float(b["bond"])
    bridge = o.float(loc>.6)*(1.-bond)
    link = o.float((loc>.2)&(loc<.6)&(gap>4))
    short = o.float((loc>.2)&(loc<.6)&(gap<=4))
    loose = o.float((gap<=4)&(loc<.2))
    d = xp.sqrt(fields["d0"]**2+.64)
    prior = xp.sqrt(b["prior"]**2+.64)
    z = b["initial"]
    ref = norm(o,z[:,None]-z[None],.64)
    shifted = x+delta
    correction = norm(o,shifted[:,None]-shifted[None],.64)
    dens = xp.tanh((mass-24.)/20.)
    t = r*.2
    rel = xp.tanh((d-r)*.4)
    close = xp.tanh((r-5.)*.50)
    prob = fields["P"]
    k = rule
    return (k[0]+k[1]*t+(k[2]+k[3]*t)*close+k[4]*rel+
            (k[5]+k[19]*rel)*bond+(k[6]+k[20]*rel)*bridge+(k[7]+k[21]*rel)*link+
            (k[8]+k[22]*rel)*short+(k[9]+k[23]*rel)*loose+
            k[10]*xp.tanh((prior-r)*.45)+k[11]*xp.tanh((ref-r)*.35)+k[12]*prob+
            k[13]*(fields["confidence"]-1.)+k[14]*(fields["elastic"]-.5)+
            k[15]*xp.tanh((correction-r)*.5)+k[16]*(dens[:,None]+dens[None,:])+
            k[17]*xp.exp(-.1*o.float(gap))+k[18]*xp.tanh((t-1.6)*2.)+
            k[24]*rel*close+k[25]*(prior-r)/(prior+r)+k[26]*(d-r)/(d+r)+
            k[27]*t*math.log(n/128.)+k[28]*prob*rel)



def filter_axes(o,b,x,cfg,fields=None):
    """Equivariant low-frequency response with a screened short-distance constraint."""
    from omega.ops import norm
    xp = o.xp
    z = b["initial"]
    z = z-z.mean(0)
    x = x-x.mean(0)
    a,b0,c,d,e,f = cfg.axis_rule
    cov = (x.T@x)/(xp.sum(x*x)+1.e-6)
    u = x@cov
    terms = (z.T@x)/((z*z).sum(0)[:,None]+1.e-8)
    radial = z@terms
    delta = (a*x + b0*u + c*(u@cov) + d*radial
             +e*z[:,0:1]*terms[0]+f*z[:,1:2]*terms[1])
    y = x+cfg.axis_strength*delta
    target = norm(o,x[:,None]-x[None],.64)
    bond = o.float(b["bond"])
    score = xp.exp(-(target/cfg.axis_length)**2)+4.*bond
    mass = score.sum(1)
    w = .87*score/(xp.maximum(mass[:,None],mass[None,:])+1.e-6)
    r = target
    if cfg.axis_expansion:
        target = target*(1.+cfg.axis_expansion*(1.-bond))
    if cfg.radial_strength:
        z = radial_field(o,b,x,delta,r,mass,fields,cfg.radial_rule)
        target = target + xp.maximum(-.33*r,xp.minimum(.4*r,cfg.radial_strength*z))
    for _ in range(cfg.axis_steps):
        vec = y[:,None]-y[None]
        factor = w*(target/norm(o,vec,.64)-1.)
        y = y+(factor[...,None]*vec).sum(1)
    return y

