"""Empirical scaling exponents (log-log least-squares slope over N = 512..4096).

* flat H^2 (family A, spectral order, b = 64, r = 8): wall-clock slope < 2.2
* hierarchical H x dense on the 2D grid family (bounded sparsity constant): wall-clock slope < 2.2
* formatted H x H product (grid family, H-format output): operation-count slope < 2.2
* dense control: wall-clock slope > 2.5, so the measurement can tell cubic from sub-cubic
"""
import time

import numpy as np
import pytest
import torch

from planar_trimul import H2Config, H2Operator, build_layout, leaf_plan, tree_partition
from planar_trimul.htree_trimul import FLOPS, HMatrix, hh_product, htree_trimul_permuted
from graph_families import family_a, family_c_grid

NS = (512, 1024, 2048, 4096)


def _median_ms(fn, reps=3):
    with torch.no_grad():
        fn()
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter()
            fn()
            ts.append(time.perf_counter() - t0)
    return 1e3 * float(np.median(ts))


def _slope(ns, ys):
    return float(np.polyfit(np.log(ns), np.log(ys), 1)[0])


@pytest.fixture(scope="module")
def timings():
    torch.set_num_threads(8)
    out = {"dense": [], "h2": [], "htree_grid": [], "grid_n": []}
    for n in NS:
        g = family_a(n, 0)
        lay = build_layout(g, "planar_2d_spectral", b=64)
        plan = leaf_plan(g, lay, eta=1.0)
        gen = torch.Generator().manual_seed(n)
        A = torch.randn(2, lay.n_pad, lay.n_pad, generator=gen)
        B = torch.randn(2, lay.n_pad, lay.n_pad, generator=gen)
        op = H2Operator(plan, H2Config(rank=8), "cpu")
        out["dense"].append(_median_ms(lambda: A @ B.transpose(-1, -2)))
        out["h2"].append(_median_ms(lambda: op(A, B)))
        gg = family_c_grid(n) if int(np.sqrt(n)) ** 2 == n else None
        if gg is None:  # non-square N: use the grid on the nearest square side
            s = int(round(np.sqrt(n)))
            from planar_trimul import Graph
            idx = np.arange(s * s).reshape(s, s)
            e = np.concatenate([np.stack([idx[:, :-1].ravel(), idx[:, 1:].ravel()], 1),
                                np.stack([idx[:-1].ravel(), idx[1:].ravel()], 1)])
            gg = Graph(s * s, e, np.ones(len(e)))
        lg = build_layout(gg, "planar_2d_spectral", b=32, pow2_leaves=True)
        part = tree_partition(gg, lg, eta=2.0)
        Ag = torch.randn(2, lg.n_pad, lg.n_pad, generator=gen)
        Bg = torch.randn(2, lg.n_pad, lg.n_pad, generator=gen)
        out["htree_grid"].append(_median_ms(lambda: htree_trimul_permuted(Ag, Bg, part, 8)))
        out["grid_n"].append(gg.n)
    return out


def test_dense_control_is_cubic(timings):
    assert _slope(NS, timings["dense"]) > 2.5, timings


def test_flat_h2_subcubic(timings):
    s = _slope(NS, timings["h2"])
    assert s < 2.2, (s, timings)


def test_htree_dense_output_subcubic(timings):
    s = _slope(timings["grid_n"], timings["htree_grid"])
    assert s < 2.2, (s, timings)


def test_hh_formatted_product_operation_count():
    counts, ns = [], (256, 1024, 4096)
    for n in ns:
        g = family_c_grid(n)
        lay = build_layout(g, "planar_2d_spectral", b=32, pow2_leaves=True)
        part = tree_partition(g, lay, eta=2.0)
        # H-matrices with the partition's structure (values irrelevant for the operation count)
        gen = torch.Generator().manual_seed(n)
        HA = HMatrix.from_dense(torch.randn(1, lay.n_pad, lay.n_pad, generator=gen), part, 8)
        HB = HMatrix.from_dense(torch.randn(1, lay.n_pad, lay.n_pad, generator=gen), part, 8)
        FLOPS["count"] = 0
        with torch.no_grad():
            hh_product(HA, HB, 8)
        counts.append(FLOPS["count"])
    s = _slope(ns, counts)
    assert s < 2.2, (s, counts)
