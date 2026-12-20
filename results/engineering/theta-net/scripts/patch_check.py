# (c) 2026 Vlad-Andrei Pomirleanu
"""An independent four-distance witness with two crossing backbone segments."""

from scipy.spatial.distance import cdist
import numpy as np
from theta.origami import collapse
from theta.priors import preconditioner
from theta.plaquette import extract


def sample():
    from theta.config import Config

    cfg = Config()
    n = 24
    x = np.arange(n, dtype=float)[:, None] * np.array([[11.0, 0.0, 0.0]]) + [50.0, 0.0, 0.0]
    x[[2, 3, 18, 19]] = [[-2.95, 0, 0], [2.95, 0, 0], [0, -2.95, 20], [0, 2.95, 20]]
    mask = np.zeros((n, n), bool)
    mask[2:4, 18:20] = True
    mask |= mask.T.copy()
    p = np.where(mask, 0.68, 0.001)
    bond = np.zeros_like(mask)
    bond[2, 3] = bond[18, 19] = True
    bond |= bond.T.copy()
    empty = (np.zeros((1, n), "f"), np.zeros((1, n), "f"), np.zeros(n, "f"))
    b = dict(
        active=mask,
        eligible=mask,
        cavity=True,
        body=empty,
        welded=False,
        bond=bond,
        local=np.zeros((n, n), "f"),
        exposure=np.ones((n, n), "f"),
        wood=preconditioner(n, np.diag(bond, 1).astype(int), [], 1.8, 4.0),
        binding=cfg.binding,
        compliance=cfg.compliance,
        plaque=(cfg.parallel, cfg.square, cfg.threshold_patch, cfg.separation),
        disjoint=cfg.disjoint,
        barrier=cfg.barrier,
        clearance=cfg.clearance,
        support_slope=cfg.support_slope,
        weld=np.zeros_like(mask),
    )
    return b, *(z.astype("f") for z in (x, p, cdist(x, x), np.full((n, n), 6.2), np.ones((n, n))))


def measure(o):
    b, x, p, d0, d1, conf = o.convert(sample())
    h = o.xp.log(p) - o.xp.log1p(-p) + 5.3
    disjoint, _ = extract(o, h, dict(b, disjoint=True))
    y, en, all_x, order = collapse(o, b, x, p, d0, d1, conf, -5.30)
    for z in (y, en, all_x, order):
        o.finite(z)
    energy = o.numpy(en)
    section = lambda u: cdist(o.numpy(u)[2:4], o.numpy(u)[18:20]).ravel().tolist()
    return dict(
        initial=section(x),
        distances=section(y),
        sheet=int(np.argmin(energy)),
        energies=energy.tolist(),
        disjoint=int((o.numpy(disjoint) > 0).sum() // 2),
        plaques=int((o.numpy(order) > 0).sum() // 2),
    )
