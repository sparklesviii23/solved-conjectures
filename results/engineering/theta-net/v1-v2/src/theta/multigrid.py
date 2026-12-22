# (c) 2026 Vlad-Andrei Pomirleanu
"""Two-level factors, leaf-restricted products and a symmetric residual graph."""

from dataclasses import dataclass
import numpy as np
from omega import pairs
from omega.linalg import cross_inverse as reference_inverse
from omega.dyadic import gather


def cross_inverse(o, m, cfg, large=True):
    if o.device == "metal" and cfg.ridge >= .125:
        from .metal_small import ridge_inverse
        u=ridge_inverse(m, cfg.ridge)
    else:
        u=reference_inverse(o,m,cfg)
    degree=cfg.local_refinement if m.shape[-1]==4 else cfg.refinement
    if not large or not degree:
        return u
    p=m.shape[-1]
    eps=cfg.ridge*((m*m).mean(-1,keepdims=True).sum(-2,keepdims=True)+1.e-4)
    error=m.swapaxes(-1,-2)@(o.eye(p)-m@u)-eps*u
    u=u+(o.eye(p)-u@m)@(error/eps)
    return refine(o,m,u,degree,cfg.detail_gate if m.shape[-1]==4 else cfg.global_gate)


def refine(o,m,u,degree,gate=.25):
    """Use a finite residual polynomial only for numerically complete crosses."""
    if degree not in (4,8,16,32,64,128) or not 0.<gate<=.25:
        raise ValueError("Invalid cross polynomial")
    v=u
    r=o.eye(m.shape[-1])-m@u
    steps=degree.bit_length()-1
    for j in range(steps):
        v=v+v@r
        # Square the last two residuals to avoid cancellation near zero.
        r=r@r if j>=steps-2 else o.eye(m.shape[-1])-m@v
    norm=(r*r).sum(-1,keepdims=True).sum(-2,keepdims=True)
    t=o.xp.clip((gate-norm)/(.75*gate),0.,1.)
    t=t*t*(3.-2.*t)
    return u+t*(v-u)



@dataclass
class Support(pairs.Support):
    lp: object = None
    lv: object = None
    free: object = None

    def columns(self, o):
        if not self.layout.local:
            return super().columns(o)
        n = self.layout.n
        return o.cat(
            (
                o.xp.broadcast_to(self.piv[None], (n, self.layout.p)),
                self.lp[o.ids(n) // 64],
                self.nbr,
            )
        )

    def mask(self, o):
        if not self.layout.local:
            return super().mask(o)
        n = self.layout.n
        ids = o.ids(n)
        leaf = ids // 64
        return o.cat(
            (
                self.piv[None] != ids[:, None],
                (self.lp[leaf] != ids[:, None]) & self.lv[leaf],
                self.valid,
            )
        )


def graph(layout, piv, lp, lv, nbr):
    """Emit the stored row and column arrays, including their transposed crosses."""
    n = layout.n
    ids = np.arange(n, dtype=np.int32)
    g = np.broadcast_to(piv[None], (n, len(piv)))
    local = lp[ids // 64]
    cross = np.column_stack((g, local))
    r = np.broadcast_to(ids[:, None], cross.shape)
    valid = np.column_stack((g != ids[:, None], (local != ids[:, None]) & lv[ids // 64]))
    rows = np.column_stack((r, cross, np.broadcast_to(ids[:, None], nbr.shape)))
    cols = np.column_stack((cross, r, np.maximum(nbr, 0)))
    return rows, cols, np.column_stack((valid, valid, nbr >= 0))


def small_plan(node, layout, piv, required, chosen):
    """Diagonal leaf pivots and a symmetric complement with bounded degree."""
    from .observations import schur

    n, l, k = layout.n, layout.local, layout.k
    leaf_count = (n + 63) // 64
    free = np.ones(n, bool)
    free[piv] = False
    lp = np.zeros((leaf_count, l), np.int32)
    lv = np.zeros_like(lp, bool)
    for h in range(leaf_count):
        idx = np.arange(h * 64, min(n, (h + 1) * 64), dtype=np.int32)
        idx = idx[free[idx]]
        r = min(len(idx), l)
        if r:
            lp[h, :r] = idx[schur(node[idx], r)]
            lv[h, :r] = True
        lp[h, r:] = h * 64
    blocked = ~free
    blocked[lp[lv]] = True
    neighbors = [set() for _ in range(n)]
    external = [set() for _ in range(n)]

    def insert(i, j):
        if i == j or blocked[i] or blocked[j] or max(len(neighbors[i]), len(neighbors[j])) >= k:
            return
        if l and i // 64 != j // 64:
            if j // 64 in external[i] or i // 64 in external[j]:
                return
            external[i].add(j // 64)
            external[j].add(i // 64)
        neighbors[i].add(j)
        neighbors[j].add(i)

    for target in (required, chosen):
        for i, j in sorted(target):
            insert(int(i), int(j))
    for jump in (2, 3, 4, 12, 24, 48, 8, 16, 32, 64, 96, 5, 6, 7, 9):
        for i in range(n - jump):
            insert(i, i + jump)
    nbr = np.full((n, k), -1, np.int32)
    for i, adj in enumerate(neighbors):
        nbr[i, : len(adj)] = sorted(adj)
    i, j, valid = graph(layout, piv, lp, lv, nbr)
    return dict(lp=lp, lv=lv, free=free), i, j, nbr, valid


def plan(o, b):
    shape = b["layout"]
    if shape.dense:
        return Support(shape, b["piv"], None, None, None, None)
    if o.device == "metal":
        from .metal import incidence

        mask = b["nbr"] >= 0
        nbr = o.xp.where(mask, b["nbr"], 0)
        rev, tri = incidence(nbr, mask)
    else:
        s = pairs.support(o, dict(layout=shape, piv=b["piv"], static=b["nbr"]))
        nbr, mask, rev, tri = s.nbr, s.valid, s.reverse, s.tri
    return Support(
        shape, b["piv"], nbr, mask, rev.reshape(-1), tri, b.get("lp"), b.get("lv"), b.get("free")
    )


def transpose(o, h, s):
    if s.layout.dense:
        return h.swapaxes(0, 1)
    a = s.layout.a
    return o.cat((h[:, a : 2 * a], h[:, :a], pairs.reverse_edges(o, h[:, 2 * a :], s)), 1)


def leaf_view(o, x):
    n, d, p = x.shape
    if n % 64:
        x = o.cat((x, o.zeros((64 - n % 64, d, p))), 0)
    return x.reshape(-1, 64, d, p).swapaxes(1, 2)


def flatten(x, n):
    return x.swapaxes(1, 2).reshape(-1, x.shape[1], x.shape[-1])[:n]


def points(o,x,idx):
    if o.device=="metal" and len(x)>512:
        from .metal_v2 import pivot_rows
        return pivot_rows(o,x,idx,idx.ndim==2)
    return gather(o,x,idx.reshape(-1))


def local_rows(o, x, s):
    count, l = s.lp.shape
    pts = points(o,x,s.lp)
    return pts.reshape(count, l, x.shape[1], x.shape[-1]).swapaxes(1, 2)


def cross(o, x, y, s, local):
    """Batched inner products for global or block-local pivot columns."""
    if local:
        return flatten(leaf_view(o, x) @ local_rows(o, y, s).swapaxes(-1, -2), len(x))
    return (x.swapaxes(0, 1) @ points(o,y,s.piv).moveaxis(0, -1)).swapaxes(0, 1)


def action(o, u, v, x):
    """Apply a direct sum of leaf operators to several fields."""
    a, b, c = (leaf_view(o, z) for z in (u, v, x))
    return flatten(a @ (b.swapaxes(-1, -2) @ c), len(x))


def field_ratio(o,numerator,divisor):
    """Preserve a quotient and its differential under a power-of-two change of units."""
    scale=o.xp.where(divisor<2.**-12,2.**32,1.)
    return (numerator*scale)/(divisor*scale)


def equalize(o,t,cfg):
    """Raise weak singular directions without adding a column to the leaf."""
    x=leaf_view(o,t)
    g=x.swapaxes(-1,-2)@x
    trace=(x*x).sum(-1,keepdims=True).sum(-2,keepdims=True)
    b=o.eye(x.shape[-1])-cfg.leaf_gain*g/(trace+cfg.leaf_trace)
    for _ in range(cfg.leaf_squares):
        b=b@b
    return flatten(x+cfg.leaf_boost*(x@b),len(t))


def orthogonal_leaf(o, u, v, x, y, free):
    """Project the first local factor onto the kernel of X -> <UV',XY'> per leaf."""
    r = leaf_view(o, action(o, u, v, y) * o.float(free)[:, None, None])
    q = leaf_view(o, x)
    den = (r * r).sum(-1).sum(-1)
    live = den>1.e-24
    divisor = o.xp.where(live,den,1.)
    coeff = o.xp.where(live,field_ratio(o,(q * r).sum(-1).sum(-1),divisor),0.)
    return flatten(q - coeff[:, :, None, None] * r, len(x))


def fit_scales(o, g, l, data, valid):
    """Orthogonal projection onto the restricted two-column design for each channel."""
    m = o.float(valid)[..., None]
    def dot(a, b):
        return ((a * b) * m).sum(1).sum(0)
    gg = dot(g, g)
    norm = o.xp.where(gg>1.e-24,gg,1.)
    slope = field_ratio(o,dot(g,l),norm)
    perpendicular = l - slope * g
    den = dot(perpendicular, perpendicular)
    # Treat a detail below the relative FP32 resolution as rank deficient.
    # An unobserved chart retains its original prior amplitude.
    ll = dot(l,l)
    independent = (den>1.e-9*ll) & (den>2.**-32*gg) & (den>1.e-24)
    divisor = o.xp.where(independent,den,1.)
    beta = o.xp.where(independent,field_ratio(o,dot(perpendicular,data),divisor),
                      o.xp.where(ll==0.,1.,0.))
    alpha = o.xp.where(gg>1.e-24, field_ratio(o,dot(g,data-beta*l),norm), 1.)
    return alpha, beta, (data - (g * alpha + l * beta)) * m


def preserve(o,g,l,q,data,valid,original,radius):
    """Fit the residual through a second local direction at unit global amplitude."""
    xp=o.xp
    alpha,beta,rem=original
    mask=o.float(valid)[...,None]
    def dot(a,b):
        return ((a*b)*mask).sum(1).sum(0)
    gg=dot(g,g)
    ll=dot(l,l)
    qq=dot(q,q)
    c=dot(g,q)
    # Reject a direction with a small observed component along the global field.
    live=(c>1.e-12)&(c*c>.015625*gg*qq)&(ll>1.e-12)
    live=live&(xp.abs(alpha-1.)<=radius)&(beta>.25)&(beta<4.)
    d=(data-g)*mask
    scale=xp.where(live,c,1.)
    slope=xp.where(live,dot(g,l)/scale,0.)
    offset=xp.where(live,dot(g,d)/scale,0.)
    base=q*offset
    w=l-q*slope
    a=dot(w,w)
    b=dot(w,d-2.*base)
    h=dot(base,d-base)
    disc=b*b+4.*a*h
    ok=live&(a>.015625*ll)&(b>.125*a)&(disc>.015625*b*b)
    root=xp.sqrt(xp.where(ok,disc,1.))
    t=(b+root)/(2.*xp.where(ok,a,1.))
    z=offset-t*slope
    use=ok&(t>.25)&(t<4.)&(z*z*qq<=radius**2*ll*beta*beta)
    unit=xp.where(use,1.,alpha)
    gain=xp.where(use,t,beta)
    coefficient=xp.where(use,z,0.)
    error=xp.where(use,(d-t*l-z*q)*mask,rem)
    return unit,gain,coefficient,error


def decompose(o, z, s, cfg, edge):
    """Regularized Schur factors and a residual that interpolates every live edge."""
    p, a, n = s.layout.p, s.layout.a, s.layout.n
    c = z[:, :p].swapaxes(1, 2)
    v = z[:, a : a + p].swapaxes(1, 2)
    fields = (c,v,z[:,p:a].swapaxes(1,2),z[:,a+p:2*a].swapaxes(1,2),z[:,2*a:])
    return decompose_fields(o,fields,s,cfg,edge)


def decompose_fields(o,fields,s,cfg,edge):
    c,v,lc,lv,data = fields
    n = len(c)
    block = points(o,c,s.piv).swapaxes(0, 1)
    u = (c.swapaxes(0, 1) @ cross_inverse(o, block, cfg, n>512)).swapaxes(0, 1)
    g = edge(u, v)
    if not s.layout.local:
        alpha, _, r = fit_scales(o, g, g * 0., data, s.valid)
        return u * alpha[None,:,None], v, None, None, r, None
    # Residual leaf columns are observed after subtraction of the global field.
    ids = o.ids(n)
    valid = o.float(s.free[:, None] & s.lv[ids // 64])[:, None]
    col = (lc - cross(o, u, v, s, True)) * valid
    y = (lv - cross(o, v, u, s, True)) * valid
    block = local_rows(o, col, s) * o.float(s.lv)[:, None, :, None]
    x = flatten(leaf_view(o, col) @ cross_inverse(o, block, cfg, n>512), n)
    same = (s.nbr // 64 == ids[:, None] // 64) & s.valid
    if cfg.leaf_boost and n>512:
        x,y=equalize(o,x,cfg),equalize(o,y,cfg)
    x = orthogonal_leaf(o, u, v, x, y, s.free)
    local = edge(x, y) * o.float(same)[..., None]
    alpha, beta, r = fit_scales(o, g, local, data, s.valid)
    if n>512 and cfg.relief_radius:
        from .sheaf import contractions
        times=contractions(o,s,cfg)[1]
        qx=times(g*o.float(same)[...,None],y)
        qx=orthogonal_leaf(o,u,v,qx,y,s.free)
        q=edge(qx,y)*o.float(same)[...,None]
        alpha,beta,mix,r=preserve(o,g,local,q,data,s.valid,(alpha,beta,r),cfg.relief_radius)
        x=x*beta[None,:,None]+qx*mix[None,:,None]
    else:
        x=x*beta[None,:,None]
    return u * alpha[None, :, None], v, x, y, r, same


def restricted(o, a, b, s, cfg, kernels=None):
    """Compute AB^T on the slot set using global, leaf, and residual contractions."""
    if s.layout.dense:
        return (a.moveaxis(-1, 0) @ b.moveaxis(-1, 0).swapaxes(1, 2)).moveaxis(0, -1)
    if kernels is None:
        from .sheaf import contractions

        kernels = contractions(o, s, cfg)
    edge, times, common = kernels
    d = a.shape[-1]
    u, v, x, y, r, same = decompose(o, o.cat((a, b)), s, cfg, edge)

    return compose(o,s,kernels,d,(u,v,x,y,r,same))


def compose(o,s,kernels,d,factors):
    edge, times, common = kernels
    u, v, x, y, r, same = factors
    def flip(z):
        return o.cat((z[:, d:], z[:, :d]), 1)

    # Pack both residual actions into one multiplication.
    matched = flip(v)
    sv = times(r, matched)
    if same is not None:
        sv = sv + action(o, x, y, matched)
    ua, ub = u[:, :d], u[:, d:]
    middle = v[:, :d].moveaxis(0, -1) @ v[:, d:].swapaxes(0, 1)
    left = o.cat((sv[:, :d] + (ua.swapaxes(0, 1) @ middle).swapaxes(0, 1), ua))
    right = o.cat((ub, sv[:, d:]))
    fwd = cross(o, left, right, s, False)
    rev = cross(o, right, left, s, False)
    active = edge(left, right) + common(r[..., :d], r[..., d:])
    if same is not None:
        inside = o.float(same)[..., None]
        sr = times(r * inside, flip(y))
        xa, xb = x[:, :d], x[:, d:]
        la = o.cat((sr[:, :d] + action(o, xa, y[:, :d], y[:, d:]), xa))
        lb = o.cat((xb, sr[:, d:]))
        fwd = o.cat((fwd, cross(o, left, right, s, True) + cross(o, la, lb, s, True)))
        rev = o.cat((rev, cross(o, right, left, s, True) + cross(o, lb, la, s, True)))
        # Every row has at most one residual edge into a given foreign leaf.
        # Thus a mixed contraction on such an edge needs the two local diagonals.
        diag = (x * y).sum(-1)
        term = r[..., :d] * pairs.neighbors(o, diag[:, d:], s)
        term = term + diag[:, :d][:, None, :] * pairs.reverse_edges(o, r[..., d:], s)
        active = active + inside * edge(la, lb) + (1.0 - inside) * term
    return o.cat((fwd.swapaxes(1, 2), rev.swapaxes(1, 2), active), 1)
