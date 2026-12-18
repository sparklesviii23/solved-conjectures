"""Per-structure preprocessing for BMH-Net (GPU) and the training batch.

prepare(ex, cfg): chord list -> graph; ensemble M -> Bose-Einstein filter -> Woodbury precision ->
E_corr (GPU hash top-k); landmark geodesics -> Nystrom factor; static strip edges. The time of these
steps is reported as the preprocessing latency.

(c) 2026 Vlad-Andrei Pomirleanu.
"""
from __future__ import annotations

import time
from dataclasses import dataclass

import mlx.core as mx
import numpy as np

from benchmarks import data as D
from .resolvent import coupling_inputs
from .spectral import anchors, geodesics, nystrom_parts
from .strip import static_edges


@dataclass
class Batch:
    N: int
    inp: dict
    Dt: mx.array | None
    mask: mx.array | None
    ex: dict
    prep_ms: float
    geo_rounds: int


def preprocess(feats: np.ndarray, M: np.ndarray, chords: np.ndarray, cfg):
    """GPU preprocessing. Returns the model input dict and the number of geodesic rounds."""
    N = feats.shape[0]
    ch = mx.array(np.asarray(chords, np.int32).reshape(-1, 2))
    Mm = mx.array(M)
    c = coupling_inputs(Mm, ch, use_bose=cfg.use_bose, use_woodbury=cfg.use_woodbury)
    se = static_edges(N, ch, (c["idx"], c["rho"], c["raw"], c["valid"]), window=cfg.window,
                      dilated=cfg.use_dilated)
    inp = dict(feats=mx.array(feats), F_raw=c["F_raw"], F_prec=c["F_prec"], se=se, corr=c)
    rounds = 0
    if cfg.use_spectral:
        anc = anchors(N, cfg.m_land)
        d, rounds = geodesics(N, c["partner"], anc)
        inp["K_nm"], inp["W_geo"] = nystrom_parts(d, anc)
    mx.eval(*arrays(inp))
    return inp, rounds


def arrays(tree):
    """Every mx.array leaf of a nested dict / list."""
    if isinstance(tree, mx.array):
        return [tree]
    if isinstance(tree, dict):
        return [a for v in tree.values() for a in arrays(v)]
    if isinstance(tree, (list, tuple)):
        return [a for v in tree for a in arrays(v)]
    return []


def prepare(ex, cfg, targets: bool = True) -> Batch:
    t0 = time.perf_counter()
    inp, rounds = preprocess(ex["feats"], ex["M"], ex["chords"], cfg)
    dt = (time.perf_counter() - t0) * 1e3
    N = ex["N"]
    Dt = mask = None
    if targets:
        Dt = mx.array(D.dmat(ex["X"]).astype(np.float32))
        mask = mx.array(np.triu(np.ones((N, N), np.float32), 1))
    return Batch(N, inp, Dt, mask, ex, dt, rounds)
