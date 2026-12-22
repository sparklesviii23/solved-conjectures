# (c) 2026 Vlad-Andrei Pomirleanu
"""Omega-Net, with a single parameter schema for MLX and PyTorch."""

import math

import numpy as np

from .condensation import embed, update
from .config import Config
from .dyadic import gather
from .flow import stack
from .geometry import decode_geometry
from .ops import rms
from .pairs import support
from .transport import transport


def initialize(cfg=Config(), seed=0):
    """Identical binary32 weights on each device. No device RNG is used."""
    rng = np.random.default_rng(seed)
    c, h, k = cfg.width, cfg.node, cfg.views

    def matrix(a, b, scale=1.0):
        return (rng.normal(size=(a, b)) * (scale / math.sqrt(a))).astype("f")

    def vector(n):
        return np.zeros(n, "f")

    w = dict(
        node=matrix(41, h),
        node_bias=vector(h),
        hidden=matrix(h, h),
        screw=matrix(2 * h + 5, 6 * k, 0.35),
        screw_bias=vector(6 * k),
        left=matrix(h, 2 * c, 0.55),
        right=matrix(h, 2 * c, 0.55),
        pair_input=matrix(24, 2 * c),
        psi=matrix(20 + h + 2 * c, 32),
        phi=matrix(20 + h + 2 * c, 32),
        views=vector(k),
        resonance=np.array([2.0, 1.5, -0.4, 0.15, 0.25], "f"),
        mu=np.array([0.35], "f"),
        condensed=matrix(1, 2 * c, 0.25)[0],
        metric=matrix(2 * c, 3, 0.18),
        metric_bias=vector(15).reshape(5, 3),
        readout=matrix(2 * c, k + 4, 0.3),
        readout_bias=vector(k + 1),
    )
    a = cfg.heads * cfg.head_dim
    for stage in range(2):
        w[f"pair{stage}"] = matrix(c, 2 * cfg.triangle + 3 * a)
        w[f"mix{stage}"] = matrix(cfg.triangle + a, c)
    for i in range(cfg.depth):
        w[f"a{i}"] = matrix(c, c)
        w[f"b{i}"] = vector(c)
        w[f"w{i}"] = matrix(c, c * cfg.expansion)
        w[f"c{i}"] = vector(c * cfg.expansion)
    for i in range(4):
        w[f"site_in{i}"] = matrix(h, cfg.site_width)
        w[f"site_bias{i}"] = vector(cfg.site_width)
        w[f"site_out{i}"] = matrix(cfg.site_width, h)
    return w


def count(w):
    return sum(math.prod(v.shape) for v in w.values())


def forward(o, w, b, cfg=Config(), trace=False):
    m = b["modes"]
    cov = (m.swapaxes(1, 2) @ m).reshape(len(m), 16)
    raw = o.cat((b["feats"], cov, b["parent_info"]))
    node = o.xp.tanh(raw @ w["node"] + w["node_bias"])
    node = rms(o, node + o.xp.tanh(node @ w["hidden"]))
    # Spend most of the transition work on vertices. A single shared
    # diffusion couples all mandatory neighbors before the pair expansion.
    for i in range(4):
        if i == 2:
            adj = o.cat((b["bonds"], b["links"])) if b["task"] != "R2" else b["bonds"]
            live = o.float(adj >= 0)
            if b["layout"].dense:
                mat = o.float(adj[:, :, None] == o.ids(len(node))[None, None, :]).sum(1)
                msg = mat @ node
            else:
                ids = o.clip(adj, 0, len(node) - 1)
                msg = (gather(o, node, ids, cfg.deterministic) * live[..., None]).sum(1)
            node = node + 0.35 * msg / (1 + live.sum(1)[:, None])
        v = o.xp.tanh(rms(o, node) @ w[f"site_in{i}"] + w[f"site_bias{i}"])
        node = node + 0.25 * (v @ w[f"site_out{i}"])
    node = rms(o, node)
    if cfg.use_transport:
        _, pos = transport(o, b, node, w, cfg)
    else:
        pos = o.zeros((len(node), cfg.views, 3))
    s = support(o, b, chunk=cfg.chunk)
    if o.is_torch and o.xp.is_grad_enabled() and cfg.reversible and not s.layout.dense:
        # The second support is built from the first output. Recreate the
        # first conditional state only after the second adjoint has finished.
        from torch.utils.checkpoint import checkpoint

        def first(nodes, initial):
            pairs = embed(o, b, nodes, initial, w, cfg)
            return stack(o, pairs, initial, w, cfg, 0)

        z = checkpoint(first, node, s, use_reentrant=False, preserve_rng_state=False)
    else:
        z = o.ready(embed(o, b, node, s, w, cfg))
        z = o.ready(stack(o, z, s, w, cfg, 0))
    z, s, aux = update(o, b, node, z, pos, s, w, cfg)
    z = o.ready(stack(o, o.ready(z), s, w, cfg, 1))
    result = decode_geometry(o, b, z, pos, s, w, cfg)
    result["proposals"] = aux
    result["positions"] = pos
    if trace:
        result["pair"] = z
    return result


def torch_model(o, cfg=Config(), seed=0, weights=None):
    if not o.is_torch:
        raise ValueError("A PyTorch device is required")
    nn = o.xp.nn

    class Model(nn.Module):
        def __init__(self):
            super().__init__()
            params = initialize(cfg, seed) if weights is None else weights
            self.weights = nn.ParameterDict(
                {k: nn.Parameter(o.array(v).clone()) for k, v in params.items()}
            )
            self.cfg = cfg

        def forward(self, b, trace=False):
            return forward(o, self.weights, b, self.cfg, trace)

    return Model()
