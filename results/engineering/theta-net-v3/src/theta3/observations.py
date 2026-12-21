# (c) 2026 Vlad-Andrei Pomirleanu
"""Deterministic metadata. Only the whitelisted observations enter the model."""

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from omega.data import _neighbors, _tree, _static, _pad, correlated_spans, landmark_paths

from .priors import (
    chain_metric,
    elastic_seed,
    observation_metric,
    ribbon_metric,
    preconditioner,
    graph_metric,
)
from .config import Config, LENGTH


def compact(data):
    return np.ascontiguousarray(data, np.float32)


def chain_observation(feats, cfg):
    x = np.asarray(feats[:, :4], np.float32)
    if x.shape[1] != 4 or not np.array_equal(x, np.eye(4)[x.argmax(1)]):
        raise ValueError("A one-hot alphabet is required")
    n = len(x)
    from .holonomy import propose

    v = propose(x.argmax(1), cfg)
    part = v.part
    links = set(map(tuple, part.pairs.tolist()))
    neighbor = np.zeros((n, 8))
    neighbor[:-1, :4] = x[1:]
    neighbor[1:, 4:] = x[:-1]
    p = part.entries(np.arange(n)[:, None], np.arange(n)[None, :])
    opposite = p @ x
    q = v.graph
    state = np.column_stack(
        (
            x,
            neighbor,
            opposite,
            part.open,
            (q.body >= 0),
            np.log1p(q.degree[q.face]) / 2,
            np.minimum(q.corner, 8) / 8,
        )
    )
    if cfg.ensemble:
        from .ensemble import modes as thermodynamic

        modes = thermodynamic(v, opposite)
    else:
        history = np.column_stack((x, opposite, neighbor)).reshape(n, 4, 4)
        coeff = np.cos((np.arange(64)[:, None] + 0.5) * (np.arange(4)[None, :] + 1) * np.pi / 64)
        modes = coeff @ history / np.sqrt(32)
    from .hankel import density
    h,features=density(x.argmax(1),.6+.4*part.open)
    state[:,12:16]+=.11*features
    return compact(state), compact(modes), links, v


def schur(features, count):
    """Pivoted Cholesky of F F^T. A deterministic tie uses the first row."""
    f = np.array(features, dtype=np.float64)
    if not np.isfinite(f).all() or count > len(f):
        raise ValueError("Invalid feature block")
    f /= np.sqrt(np.mean(f * f, 0) + 0.025)
    residual = (f * f).sum(1)
    work = np.zeros((len(f), count))
    selected = []
    for k in range(count):
        j = int(np.argmax(residual))
        selected.append(j)
        if residual[j] > 1.0e-10:
            col = f @ f[j] - work[:, :k] @ work[j, :k]
            work[:, k] = col / np.sqrt(residual[j])
            residual -= work[:, k] ** 2
        residual[selected] = -np.inf
    return np.array(selected, np.int32)


def star_data(n, bonds, task):
    adj = _neighbors(n, bonds)
    stars = np.zeros((n, 3), np.int32)
    valid = np.zeros(n, bool)
    for i, neighbors in enumerate(adj):
        if task != "R2":
            neighbors = [j for j in (i - 1, i + 1, i + 2, i - 2, i + 3, i - 3) if 0 <= j < n]
        stars[i, : min(3, len(neighbors))] = neighbors[:3]
        valid[i] = len(neighbors) >= 3
    return stars, valid


def incidence(n, pairs):
    a = np.zeros((n, n), bool)
    if len(pairs):
        i, j = np.array(sorted(pairs), np.int32).T
        a[i, j] = a[j, i] = True
    return a


def contains(i, j, pairs, n):
    if not len(pairs):
        return np.zeros(np.broadcast_shapes(i.shape, j.shape), bool)
    a, b = np.array(sorted(pairs), np.int64).T
    return np.isin(i.astype(np.int64) * n + j, np.r_[a * n + b, b * n + a])


def body_controls(v, joined=False):
    """Assign the closest free corner to its carrier and define the outer hinge."""
    q = v.graph
    n = len(q.body)
    stacks = v.geometry.cylinders if joined else q.stacks
    roots = np.zeros((max(len(stacks), 1), n))
    owners = np.full(n, -1, np.int32)
    for b, row in enumerate(stacks):
        owners[row.ravel()] = b
    direct = owners.copy()
    for b, row in enumerate(stacks):
        i, j = row[0]
        if i > 0 and q.body[i - 1] < 0:
            roots[b, i - 1] = 1.0
        elif j < n - 1 and q.body[j + 1] < 0:
            roots[b, j + 1] = 1.0
        else:
            roots[b, [i, j]] = 0.5
    # Linkers retain independent motion. Only corners contribute hinge torques.
    for u in np.flatnonzero(q.body < 0):
        for d in (1, 2, 3):
            candidates = [direct[j] for j in (u - d, u + d) if 0 <= j < n and q.body[j] >= 0]
            if candidates:
                owners[u] = candidates[0]
                break
    action = np.arange(len(roots))[:, None] == owners[None, :]
    fixed = q.body >= 0
    return compact(roots), compact(action), compact(fixed)


def shortlist(v, limit):
    """Insert a symmetric set of proposals before filling spare offsets."""
    degree = np.zeros(len(v.part.open), np.int32)
    chosen = set()
    for i, j in np.vstack((v.selected, v.active)).tolist():
        if degree[i] >= limit or degree[j] >= limit or (i, j) in chosen:
            continue
        chosen.add((i, j))
        degree[i] += 1
        degree[j] += 1
    return chosen


def storage(layout, graph, piv, chosen, cfg):
    n, p = layout.n, layout.p
    rows = np.arange(n, dtype=np.int32)
    if layout.dense:
        i, j = np.broadcast_arrays(rows[:, None], rows[None, :])
        return i, j, None, i != j
    fixed = _static(n, layout, cfg, piv, graph)
    base = [set(row.tolist()) for row in fixed]
    aux = [[] for _ in range(n)]
    protected = set(piv.tolist())

    def add(i, j):
        if i in protected or j in protected or j in base[i] or j in aux[i]:
            return
        if max(len(aux[i]), len(aux[j])) < cfg.dynamic:
            aux[i].append(j)
            aux[j].append(i)

    for i, j in sorted(chosen):
        add(i, j)
    # Reserve the unused residual slots for long dyadic offsets.
    for delta in (12, 24, 48, 8, 16, 32, 64, 96):
        for i in range(n - delta):
            add(i, i + delta)
    nbr = np.column_stack((fixed, _pad(aux, cfg.dynamic)))
    c = np.broadcast_to(piv[None, :], (n, p))
    r = np.broadcast_to(rows[:, None], (n, p))
    i = np.column_stack((r, c, np.broadcast_to(rows[:, None], nbr.shape)))
    j = np.column_stack((c, r, np.maximum(nbr, 0)))
    valid = np.column_stack((r != c, r != c, nbr >= 0))
    return i, j, nbr, valid


def lookup(n, rows, cols, valid):
    """Represent each directed pair once, including the intersection of two pivots."""
    out = np.full((n, n), rows.size, np.int32)
    flat = np.flatnonzero(valid)
    out[rows.flat[flat], cols.flat[flat]] = flat
    return out


def geodesic(n, bonds, links, extra, task, piv):
    if n > 512:
        return landmark_paths(n, bonds | links | extra, piv)
    g = np.zeros((n, n))
    for group, length in ((links, 2.4 if task == "R1" else 1.7), (extra, 1.55), (bonds, 1.0)):
        if len(group):
            a, b = np.array(sorted(group)).T
            g[a, b] = g[b, a] = length
    return shortest_path(csr_matrix(g), method="D", directed=False)


def alpha_features(x, modes, kind, depth, task):
    code = np.broadcast_to(np.eye(4)[("A", "D", "R1", "R2").index(task)], (len(x), 4))
    gram = (modes.swapaxes(1, 2) @ modes).reshape(len(x), 16)
    pos = np.arange(len(x)) / len(x)
    levels = depth / max(1, depth.max())
    site = np.column_stack(
        (x, gram, code, np.eye(4)[kind], pos, levels, np.sin(6.28 * pos), np.cos(6.28 * pos))
    )
    return compact(site)


def prepare(e, task="A", cfg=Config(), ribbon_control=None):
    family = task
    if task == "Scratch":
        task = "R1"
    if task not in LENGTH:
        raise ValueError("Unknown observation family")
    v = None
    n = len(e["feats"])
    if n>512:
        raise ValueError("Use a streamed graph or ribbon above 512 sites")
    layout = cfg.layout(n)
    if task == "R1":
        if cfg.ribbon_fit:
            from .contact_prior import profile
            cfg,ribbon_control = profile(cfg,family,n,ribbon_control)
        x, modes, links, v = chain_observation(e["feats"], cfg)
    else:
        x = np.array(e["feats"], dtype=np.float32, copy=True)
        if task in ("A", "D"):
            x[:, :12] = 0
        raw = np.asarray(e["M"])
        modes = compact(raw.transpose(1, 0, 2) / np.float32(np.sqrt(len(raw))))
        links = {tuple(sorted(map(int, a))) for a in e["chords"]}
    if (
        x.shape != (n, 20)
        or modes.shape != (n, 64, 4)
        or not np.isfinite(x).all()
        or not np.isfinite(modes).all()
    ):
        raise ValueError("Observation shape or range")
    if any(not (0 <= i < j < n) for i, j in links):
        raise ValueError("Edge index")
    bonds = links if task == "R2" else {(i, i + 1) for i in range(n - 1)}
    extra = correlated_spans(x, modes, links, 32)[0] if task == "A" else {}
    bridges = set(extra)
    if v is not None:
        extra = {e: 2 for e in v.geometry.edges}
        extra.update({e.opposite: 3 for e in v.geometry.seams})
        bridges = set(extra)
    graph = bonds | links | bridges
    jumps, depth, kind = _tree(n, bonds, links, extra)
    stars, star_valid = star_data(n, bonds, task)
    node = alpha_features(x, modes, kind, depth, task)
    if v is not None:
        from .ensemble import routes

        # The chain site state has neither contour origin nor root-depth inputs.
        node[:, 40:44] = routes(v)
        node[:, 44:] = np.column_stack(
            (
                v.part.open,
                v.graph.body >= 0,
                np.tanh(v.graph.degree[v.graph.face] / 3),
                np.tanh(v.graph.corner / 3),
            )
        )
    piv = np.arange(n, dtype=np.int32) if layout.dense else schur(node, layout.p)
    chosen = shortlist(v, cfg.dynamic) if v is not None else set()
    extended = {}
    if not layout.dense and layout.local:
        from .multigrid import small_plan

        extended, rows, cols, nbr, valid = small_plan(node, layout, piv, graph, chosen)
    else:
        rows, cols, nbr, valid = storage(layout, graph, piv, chosen, cfg)
    if v is not None:
        from .teichmuller import metric_graph

        path = metric_graph(n, v.part, v.geometry)
    else:
        path = geodesic(n, bonds, links, bridges, task, piv)
    if not np.isfinite(path).all():
        raise ValueError("Disconnected graph")
    p = layout.p
    b = dict(
        task=task,
        layout=layout,
        node=node,
        modes=modes,
        piv=piv,
        stars=stars,
        star_valid=star_valid,
        valid=valid,
        parents=jumps[0],
        chiral=cfg.screw,
        cavity=cfg.cavity,
    )
    b.update(extended)
    if nbr is not None:
        b.update(nbr=nbr)
    if n <= 512:
        i, j = np.ogrid[:n, :n]
        bond = incidence(n, bonds)
        link = incidence(n, links)
        bridge = incidence(n, bridges)
        if not layout.dense:
            take = lookup(n, rows, cols, valid)
            adj = np.full(rows.size, n * n, np.int32)
            ix = np.flatnonzero(take < rows.size)
            adj[take.ravel()[ix]] = ix
            b.update(lookup=take, adjoint=adj.reshape(rows.shape))
    else:
        if task != "A":
            raise ValueError("Large-order scaling is defined on A")
        i = np.arange(n, dtype=np.int32)[:, None]
        a = layout.a
        j = np.column_stack((cols[:, :a], cols[:, 2 * a :]))
        # Two-hop landmark upper bound with an exact contour fallback.
        short = np.abs(i - j)
        for t in range(p):
            short = np.minimum(short, path[:, t, None] + path[j, t])
        short[:, :p] = path
        b["col"] = j
        b["keep"] = np.column_stack((valid[:, :a], nbr >= 0))
        bond = np.abs(i - j) == 1
        link = contains(i, j, links, n)
        bridge = contains(i, j, bridges, n)
        path = np.where(bridge, 1.55, np.where(link, 1.7, short))
    gap = np.abs(i - j)
    local = np.zeros_like(path, float)
    if task == "A":
        b.update(metric_weight=cfg.metric_weight,bond_softening=cfg.bond_softening)
        if cfg.span_steps:
            from .contour_a import factors
            b["span"] = factors(x,links,cfg.span_ridge,cfg.span_depth,cfg.span_link)
        prior, near = chain_metric(x, path, i, j, link, bridge)
        local = np.where(bond, 1.0, np.where(bridge, 0.72, np.where(link | near, 0.24, 0.0)))
        initial = elastic_seed(x, links, bridges, cfg.covariance_power, cfg.radius_rule)
    elif task == "D":
        from .priors import prepare_stress
        prior, starts = observation_metric(modes,cfg.spectral_rule)
        starts = prepare_stress(prior,starts,cfg)
        initial = starts[0]
        b["starts"] = compact(starts)
        bond[:] = False
    elif task == "R2":
        prior, local, initial = graph_metric(x, path, bond)
        from .covalent import corrected as metric
        b["covalent"] = metric(x,bond,prior)
        b["hydrogen"] = compact(x[:,0:1])
    else:
        prior, local = ribbon_metric(v, path, gap, cfg.screw)
        from .teichmuller import apply_metric
        from .chirality import scaffolds, coarse, reference_shape,handedness

        target = cfg.short_shape if n<=85 else cfg.medium_shape
        reference = reference_shape(cfg,n)
        prior, local = apply_metric(prior,local,v.geometry,reference)
        arc_weight = cfg.arc_weight if n<=85 else cfg.medium_arc_weight
        if arc_weight>0.:
            # Unpaired consecutive triples require a finite bending radius.
            free = v.graph.body<0
            loose = free[:,None] | free[None,:]
            span = (gap>=2)&(gap<=cfg.arc_extent)&loose&(local==0)
            local[span] = arc_weight/(gap[span]-1.)
            prior[span] *= cfg.arc_scale
            prior[bond&loose] = cfg.arc_bond
        # Supported antiparallel rungs have a duplex span and a soft stiffness.
        center = v.duplex & (local == 0) & (v.kind > 0) & (v.weld == 0)
        prior[center] = 15.15
        local[center] = 0.09
        initial, other, scaffold, hand_score = scaffolds(prior, bond, local, v.geometry, cfg)
        if target and target!=reference:
            from .priors import fit_stacks
            if cfg.deferred_vote:
                b.update(vote_initial=compact(initial),vote_other=compact(other))
            initial,other = (fit_stacks(z,v.geometry.cylinders,target) for z in (initial,other))
            prior,local = apply_metric(prior,local,v.geometry,target)
        if cfg.contour_steps:
            from .contour import factors
            b["contour"] = factors(v,cfg)
            if n>85:
                b["anisotropy"]=cfg.medium_anisotropy
            else:
                b["anisotropy"]=cfg.short_anisotropy
        if cfg.signed_weight>0.:
            b.update(signed_weight=cfg.signed_weight,signed_floor=cfg.signed_floor,
                     signed_near=cfg.signed_near,signed_far=cfg.signed_far)
        eligible = v.kind > 0
        available = np.zeros_like(eligible)
        available[rows[valid], cols[valid]] = True
        if not np.array_equal(available, available.T):
            raise ValueError("Asymmetric live support")
        # A dense geometric query can use the vertex term outside the cross support.
        full = cfg.short_read_all if n<=85 else cfg.read_all
        use = eligible if full else eligible & available
        active = use & (~center) & (v.weld == 0)
        from .recruit import precompute
        b.update(precompute(v,prior,piv,active,family))
        if full:
            b["represented"] = active & available
        if cfg.ribbon_fit:
            from .contact_prior import correction
            b.update(correction(v,initial,other,active,ribbon_control,cfg))
            if cfg.body_response and "contour" in b:
                from .body_response import response
                table=ribbon_control["responses"]
                gain=cfg.short_motion if n<=85 else cfg.medium_motion
                sample=dict(contour=b["contour"],initial=initial,other=other)
                b["shifts"]=np.float32(gain)*response(sample,table[cfg.motion_basis])
        exposure = v.part.open[:, None] * v.part.open[None, :]
        b.update(
            body=body_controls(v),
            joined=body_controls(v, True),
            welded=bool(v.geometry.seams),
            coarse=coarse(v.graph,b.get("vote_initial",initial)),
            sector=v.kind,
            other=compact(other),
            scaffold=compact(scaffold),
            hand_score=hand_score,
            tetra_vote=float(.009*(handedness(initial,v.graph.stacks,target)-handedness(other,v.graph.stacks,target))) if len(v.graph.stacks)<3 else 0.,
            orient=cfg.orient,
            angle_weight=cfg.short_angle_weight if n<=85 else cfg.angle_weight,
            barrier=cfg.short_barrier if n <= 85 else cfg.barrier,
            dipoles=cfg.dipoles,
            beta=cfg.short_beta if n<=85 else cfg.beta,
            flank=cfg.flank,
            relief_width=cfg.relief_width,
            collective=cfg.collective,
            mobile=cfg.mobile,
            raw_weight=cfg.local_raw_weight if n<=85 and len(v.graph.stacks)<3 else cfg.raw_weight,
            hand_weight=cfg.hand_weight,
            clearance=cfg.clearance,
            support_slope=cfg.support_slope,
            active=active,
            eligible=eligible,
            center=center,
            plaque=(cfg.parallel, cfg.square, cfg.threshold_patch, cfg.separation),
            disjoint=cfg.disjoint,
            compliance=cfg.compliance,
            closure=cfg.short_closure if n<=85 else cfg.closure,
            closure_ridge=cfg.closure_ridge,
            clearance_rate=cfg.clearance_rate,
            clearance_radius=cfg.clearance_radius,
            score=compact(v.score),
            log_prior=compact(v.prior),
            exposure=compact(exposure),
            cut=compact(v.separation),
            weld=compact(v.weld),
            field=compact(v.shifted),
            mass=compact(v.mass),
            mates=v.part.mates,
            openness=compact(v.part.open),
        )
    if task == "R2":
        chain = np.zeros(n - 1)
    else:
        chain = np.ones(n - 1)
    coupled = (
        sorted(links | bridges)
        if v is None
        else sorted(links | {q.opposite for q in v.geometry.seams})
    )
    if n > 512:
        coupled = sorted(coupled, key=lambda a: a[0] - a[1])[:p]
    lam, mu = {"R1": (1.8, 4.0), "A": (0.55, 0.35), "D": (0.15, 0.1), "R2": (0.0, 1.8)}[task]
    b.update(
        wood=preconditioner(n, chain, coupled, lam, mu),
        initial=compact(initial),
        prior=compact(prior),
        bond=bond,
        local=compact(local),
    )
    if task in ("A","R2") and n<=512:
        # The geometry is fixed during fitting. Assemble its small inverse once.
        base,z,c,diag,off=b["wood"]
        b["wood"] = (compact(base-z@c), z[:,:0], c[:0], diag, off)
    b.update(pair_fields(rows, cols, valid, b, path, jumps, links, bridges, v))
    from .lattice import conditioning,compact_moments
    b["descriptor"]=conditioning(node,modes)
    b["moments"]=compact_moments(modes,rows,cols)
    b.pop("modes")
    return b


def preprocess(o, e, task="A", cfg=Config()):
    return o.convert(prepare(e, task, cfg))


def pair_fields(i, j, valid, b, path, jumps, links, bridges, v):
    n, p = b["layout"].n, b["layout"].a

    def slots(q):
        if n <= 512:
            return q[i, j]
        return np.column_stack((q[:, :p], q[:, :p], q[:, p:]))

    gap = np.abs(i - j)
    paths = slots(path)
    d = slots(b["prior"])
    dist = np.sqrt(np.sum((b["initial"][i] - b["initial"][j]) ** 2, -1))
    out = np.zeros((*i.shape, 24), np.float32)
    for k, data in enumerate(
        (
            np.ones_like(gap),
            np.sign(i - j),
            (i - j) / n,
            np.log1p(gap) / 5,
            1 / (1 + gap),
            np.log1p(paths) / 4,
            1 / (1 + paths),
            np.tanh(d * 0.1),
            np.tanh(dist * 0.1),
            slots(b["bond"]),
            slots(b["local"]),
            contains(i, j, links, n),
            contains(i, j, bridges, n),
            (jumps[0][i] == j) | (jumps[0][j] == i),
            np.abs(jumps[0][i] - jumps[0][j]) / n,
            (gap <= 4),
            (gap >= 12),
            np.tanh((dist - d) / 4),
        )
    ):
        out[..., k] = data
    if v is not None:
        # Keep relative offsets and local geometric ratios. Remove all root identifiers.
        out[..., 2] = np.tanh((i - j) / 6.0)
        out[..., 3] = np.tanh(gap / 12.0)
        out[..., 5] = np.tanh(paths / 6.0)
        out[..., 7] = 1.0 / (1.0 + d / 5.9)
        out[..., 8] = np.tanh((dist - d) / (d + 5.9))
        out[..., 13] = v.weld[i, j]
        out[..., 14] = v.motif[i, j]
        out[..., 17] = np.tanh((dist - d) / (d + 1.0))
        for k, data in enumerate(
            (
                v.part.entries(i, j),
                v.part.open[i],
                v.part.open[j],
                v.shifted[i, j],
                v.kind[i, j] / 4,
                1.0 / (1.0 + v.separation[i, j]),
            )
        ):
            out[..., 18 + k] = data
        represented = b.get("represented",b["active"])
        live = represented[i,j] & valid
        if not np.all(represented <= incidence(n, list(zip(i[live], j[live])))):
            raise ValueError("Missing selected pair")
        injection = np.stack(
            (
                live,
                live * v.score[i, j],
                live * v.shifted[i, j],
                v.weld[i, j],
            ),
            axis=-1,
        )
    else:
        injection = np.stack((out[..., 11], out[..., 12], out[..., 10], out[..., 17]), axis=-1)
    out *= valid[..., None]
    return dict(edge=out, inject=compact(injection * valid[..., None]))
