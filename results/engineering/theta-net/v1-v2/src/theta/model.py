# (c) 2026 Vlad-Andrei Pomirleanu
"""Unified pair metric, observed stress, local handedness and force solves."""

from omega.geometry import torque, orient
from omega.ops import norm
from omega.pairs import _vjp1, neighbors
from .trunk import initialize, count, trunk
from .config import Config, LENGTH
from .capacity import total
from .observations import prepare, preprocess
from .origami import collapse, distances, woodbury, laplace_action


__all__ = ("initialize", "count", "prepare", "preprocess", "forward", "stress_projection")


def expand(o, b, raw):
    layout = b["layout"]
    if layout.dense or layout.folded:
        return raw
    p = layout.a
    if layout.n > 512:
        return o.cat((raw[:, :p], raw[:, 2 * p :]), 1)

    def take(x, ids):
        z = x.reshape(-1, x.shape[-1])
        return o.cat((z, z[:1] * 0), 0)[ids]

    z = _vjp1(o, raw, lambda x: take(x, b["lookup"]), lambda y: take(y, b["adjoint"]))
    return 0.5 * (z + z.swapaxes(0, 1))


def channels(o, s, v):
    if s.layout.n <= 512:
        return v[None]
    p = s.layout.p
    from .multigrid import points
    anchored = o.xp.broadcast_to(points(o, v, s.piv)[None], (len(v), p, v.shape[1]))
    if s.layout.local:
        local = points(o, v, s.lp).reshape(-1, s.layout.local, v.shape[1])
        local = o.xp.broadcast_to(local[:,None],(len(local),64,*local.shape[1:]))
        local = local.reshape(-1, s.layout.local, v.shape[1])[:len(v)]
        return o.cat((anchored, local, neighbors(o, v, s)), 1)
    return o.cat((anchored, neighbors(o, v, s)), 1)


def decode(o, b, s, site, raw, prior, w, cfg=Config()):
    if b["layout"].folded:
        from .geometry_rows import decode as row_decode
        return row_decode(o,b,s,site,raw,prior,cfg)
    return pair_fields(o,b,site,channels(o,s,site),expand(o,b,raw),prior)


def pair_fields(o,b,site,u,v,prior):
    xp = o.xp
    task = b["task"]
    z = 0.5 * (site[:, None, :8] + u[..., :8])
    low = (site[:, None, 8:] * u[..., 8:]).sum(-1) * 0.35
    rough = v[..., 0] + z[..., 0] + low
    local = b["local"]
    scale = {"A": 0.31, "D": 0.018, "R1": 0.38, "R2": 0.235}[task]
    amp = scale * (1.0 - 0.86 * local)
    if task == "R1":
        amp = xp.where(b["bond"], 0.042, amp * o.clip(1.0 - local / 0.66, 0.0, 1.0))
    d0 = b["prior"] * xp.exp(amp * xp.tanh(rough))
    odds = (
        prior
        + 1.6 * xp.tanh(z[..., 1] + 0.5 * v[..., 1])
        + 3.0 * xp.tanh(v[..., 1] + v[..., 6] + low)
    )
    if task == "R1":
        odds = odds + b["log_prior"]
        d0 = xp.where(b["center"], 15.15, d0)
    p = 0.5 + 0.49999 * xp.tanh(0.5 * odds)
    d1 = 5.8 + 1.9998 * xp.tanh(0.5 * (v[..., 2] + z[..., 2]))
    if task == "R1":
        d1 = 6.5 + 0.8999 * xp.tanh(0.5 * (v[..., 2] + z[..., 2]))
    conf = 1.0 + 0.65 * xp.tanh(v[..., 3] + z[..., 3] + 0.25 * v[..., 4])
    compliance = 0.5 + 0.35 * xp.tanh(v[..., 5] + z[..., 5] + v[..., 7] + z[..., 7])
    chi = xp.tanh(site[:, 4] + site[:, 6] * 0.3)
    out = dict(d0=d0, d1=d1, P=p, confidence=conf, elastic=compliance, chi=chi)
    if task == "R1":
        out["log_ratio"] = odds - prior
        out["global_chi"] = xp.tanh(site[:, 7] + 0.3 * site[:, 5])
    return out


def stress_projection(o, starts, metric, observed, steps=12, relaxation=1.):
    """Four complete simultaneous projections with least-squares dilation."""
    x = starts
    n = len(metric)
    for _ in range(steps):
        w = metric[None] / distances(o, x)
        nxt = laplace_action(w,x)/n
        x = nxt if relaxation==1. else x+relaxation*(nxt-x)
    delta = x[:, :, None] - x[:, None]
    d = o.xp.sqrt((delta * delta).sum(-1) + o.eye(n)) * (1.0 - o.eye(n))
    rr = (d * d).sum(-1).sum(-1)
    scale = (d * observed).sum(-1).sum(-1) / o.clip(rr, 1.0e-12, 1.0e30)
    sheets = scale[:, None, None] * x
    stress = ((distances(o, sheets) - observed) ** 2).mean(-1).mean(-1)
    # Resolve coincident minima in a fixed order after near-convergence.
    tolerance = (2.**-18)*o.stop(o.clip(o.max(stress),1.,1.e12))
    stress = stress + tolerance*o.float(o.ids(4))
    index = o.xp.argmin(stress)
    best = o.float(o.ids(4) == index)
    return (sheets * best[:, None, None]).sum(0), stress, sheets


def force(o, b, s, x, d0, confidence, elastic, cfg=Config()):
    if b["layout"].folded:
        from .geometry_rows import force as row_force
        return row_force(o,b,s,x,d0,confidence,elastic,cfg)
    n = len(x)
    small = n <= 512
    if small:
        delta = x[:, None] - x[None]
        r = norm(o, delta, 1.0 if b["task"] == "A" else 0.0025)
        valid = 1.0 - o.eye(n)
    else:
        delta = x[:, None] - channels(o, s, x)
        r = norm(o, delta, 1.0)
        valid = o.float(s.mask(o))
    if b["task"] == "R2":
        spring = 0.17 * confidence / n + (1.35 + 0.7 * elastic) * b["local"]
        floor = 1.27
    else:
        k = n if small else r.shape[1]
        spring = 3.1 * confidence / (k * (1.0 + (d0 / 7.0) ** 2)) + 0.53 * elastic * b["local"]
        floor = 1.20
    # Retain short-range exclusion independently of the metric residual.
    repel = 0.34 * o.clip(floor / r - 1, 0.0, 1.0e4) * o.float(~b["bond"])
    if b["task"] == "A":
        # A regularized ratio of lengths has bounded expansion at zero.
        u = (d0 * d0 + 1.0) / (r * r)
        sign = floor / r - 1.0
        cap = 0.17 * (sign + o.xp.sqrt(sign * sign + 0.01)) * o.float(~b["bond"])
        w = valid * (spring * (u - 1.0) / (0.82 * u + 1.18) + cap)
    else:
        w = valid * (spring * (d0 / r - 1.0) + repel)
    return total(o, delta * w[..., None], 1)


def local_refinement(o, b, s, x, d0, cfg=Config()):
    if b["layout"].folded:
        from .geometry_rows import refine
        return refine(o,b,s,x,d0,cfg)
    # A short-range spring corrector acts on the same live geometry columns.
    n = len(x)
    j = s.columns(o)
    gap = o.xp.abs(o.ids(n)[:, None] - j)
    if n <= 512:
        gap = o.xp.abs(o.ids(n)[:, None] - o.ids(n)[None, :])
    live = (gap > 0) & (gap <= 4)
    if n > 512:
        live = live & s.mask(o)
    target = o.xp.where(b["local"] > 0, b["prior"], 0.94 * d0)
    stiffness = o.float(live) * o.xp.where(gap == 1, 0.185, 0.054)
    for _ in range(2):
        vec = x[:, None] - channels(o, s, x)
        r = norm(o, vec, 0.81)
        w = stiffness * (o.xp.sqrt(target * target + 0.81) / r - 1.0)
        z = 1.09 / r - 1.0
        w = w + 0.05 * o.float(live & (gap > 1)) * (z + o.xp.sqrt(z * z + 0.0064))
        x = x + total(o, vec * w[..., None], 1)
    return x


def forward(o, w, b, prior=0.0, training=False, cfg=Config(), sheet_zero=False):
    s, site, raw = trunk(o, w, b, cfg)
    return geometry(o, w, b, s, site, raw, prior, training, cfg, sheet_zero)


def geometry(o, w, b, s, site, raw, prior, training, cfg, sheet_zero):
    fields = decode(o, b, s, site, raw, prior, w, cfg)
    task = b["task"]
    if task=="A" and b["layout"].folded:
        from .geometry_rows import graph
        return graph(o,b,s,fields,cfg)
    if b.get("sparse_ribbon",False):
        from .sparse_origami import collapse as sparse_collapse
        if sheet_zero:
            b = dict(b,cavity=False)
        return sparse_collapse(o,b,s,fields,prior)
    d0 = fields["d0"]
    length = LENGTH[task]
    x = b["initial"]
    if task == "A" and cfg.alpha > 0:
        from .spectral import spectral_seed

        x = spectral_seed(o, s, d0, x, cfg.alpha)
    if task == "D":
        x, energy, states = stress_projection(o,b["starts"],d0,b["prior"],cfg.stress_steps,cfg.stress_relaxation)
        return dict(X=x, E=energy, sheets=states, **fields)
    if task == "R1":
        from .chirality import orient as orient_chain

        x, polarity = orient_chain(o, b, fields["chi"], fields["global_chi"])
        if "shifts" in b:
            shifts=b["shifts"]
            b=dict(b,body_shift=o.xp.where(o.stop(polarity)>=0.,shifts[0],shifts[1]))
    if task in ("A", "R2"):
        x = orient(o, x, b["stars"], fields["chi"], b["star_valid"], length)
    if task != "R1" or b["chiral"]:
        action = torque(o, x, b["stars"], fields["chi"], b["star_valid"], length)
        shift = -0.22 * length**2 * action
        if task == "R1":
            shift = shift * (1 - b["body"][2])[:, None]
        x = x + shift
    if task == "R1":
        if sheet_zero:
            b = dict(b, cavity=False)
        x, energy, states, order = collapse(
            o,
            b,
            x,
            fields["P"],
            d0,
            fields["d1"],
            fields["confidence"],
            prior,
            training,
            field=fields["log_ratio"],
        )
        return dict(
            X=x,
            E=energy,
            sheets=states,
            order=order,
            polarity=polarity,
            **fields,
        )
    root = x
    elastic = fields["elastic"]
    for _ in range(cfg.iterations):
        f = force(o, b, s, x, d0, fields["confidence"], elastic, cfg)
        if task == "A":
            f = f + cfg.tether * (root - x)
        x = x + 0.69 * woodbury(o, b["wood"], f[None])[0]
    if task == "A":
        x = local_refinement(o, b, s, x, d0, cfg)
        if cfg.span_steps and "span" in b:
            from .contour_a import apply
            x = apply(o,x,b["span"],cfg.span_ridge,cfg.span_steps,cfg.span_softening)
        if cfg.axis_steps and len(x)<=512:
            from .contour_a import filter_axes
            x = filter_axes(o,b,x,cfg,fields)
    if task == "R2":
        x = x - x.mean(0)
        if cfg.bond_shrink or cfg.bond_response:
            cov = (x.T@x)/((x*x).sum()+1.e-6)
            x = (1.-cfg.bond_shrink)*x + cfg.bond_response*(x@cov)
        bonds = o.float(b["bond"])
        scale = 0.82 / o.clip(bonds.sum(1, keepdims=True), 1.0, 4.0)
        target = d0 + cfg.bond_blend*(b["covalent"]-d0)
        for _ in range(cfg.bond_steps):
            delta = x[:, None] - x[None]
            w = bonds * (target / norm(o, delta, 1.0e-6) - 1)
            x = x + scale * (w[..., None] * delta).sum(1)
        if cfg.bond_rule:
            from .covalent import polish
            x = polish(o,b,x,bonds,d0,target,scale,cfg)
    x = x - x.mean(0)
    return dict(X=x, **fields)
