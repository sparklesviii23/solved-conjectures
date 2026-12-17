"""© 2026 Vlad-Andrei Pomirleanu. Frozen Pairformer inference."""
import json
from pathlib import Path
import numpy as np
import torch
from torch import nn
from planar_trimul import Graph, build_layout, leaf_plan, H2Config, H2Operator, h2_trimul


def nussinov(seq):
    n = len(seq)
    dp = np.zeros((n, n), dtype=int)
    choice = np.full((n, n), -1)
    for i in reversed(range(n)):
        for j in range(i + 4, n):
            dp[i, j] = dp[i + 1, j]
            for k in range(i + 4, j + 1):
                if seq[i] + seq[k] in ('AU','UA','CG','GC','GU','UG'):
                    v = 1 + dp[i+1, k-1] + (dp[k+1, j] if k < j else 0)
                    if v > dp[i, j]:
                        dp[i, j], choice[i, j] = v, k
    stack, pairs = [(0, n-1)], []
    while stack:
        i, j = stack.pop()
        if j <= i:
            continue
        k = int(choice[i, j])
        if k < 0:
            stack.append((i+1, j))
        else:
            pairs.append([i, k])
            stack.extend([(i+1, k-1), (k+1, j)])
    return pairs


def predict(seq):
    try:
        import RNA
    except ImportError:
        return dict(sequence=seq, tool='Nussinov', pairs=nussinov(seq), probabilities=None)
    fc = RNA.fold_compound(seq)
    _, mfe = fc.mfe()
    fc.exp_params_rescale(mfe)
    fc.pf()
    probs = [[i-1, j-1, p] for i, row in enumerate(fc.bpp()) for j, p in enumerate(row)
             if 0 < i < j and p > 0]
    return dict(sequence=seq, tool='ViennaRNA '+RNA.__version__+' McCaskill',
                probabilities=probs, pairs=[[i,j] for i,j,p in probs if p > .5])


def geometry(record, order='dual_tree', b=32):
    graph = Graph.chain_plus_chords(len(record['sequence']), record['pairs'])
    name = {'1d_seq':'linear_1d', '2d_spectral':'planar_2d_spectral'}.get(order, order)
    layout = build_layout(graph, name, b=b, seed=101)
    plan = leaf_plan(graph, layout, edge_override=True)
    u, v = layout.leaf_of_vertex()[graph.edges.T]
    if plan.far[u,v].any() or plan.far[v,u].any():
        raise ValueError('Unprotected edge')
    return layout, plan


class PlanarTriMul(nn.Module):
    def __init__(self, base, layout, plan, rank):
        super().__init__()
        self.base, self.layout, self.plan = base, layout, plan
        self.cfg = H2Config(rank=rank)
        self.op = None

    def forward(self, z, mask=None, inplace_safe=False, _add_with_inplace=False,
                _inplace_chunk_size=256, triangle_multiplicative='torch'):
        m = self.base
        if z.shape[-3:-1] != (self.layout.n, self.layout.n):
            raise ValueError('Expected one token per nucleotide')
        x = m.layer_norm_in(z)
        def project(g, p):
            y = g(x).sigmoid()
            if inplace_safe:
                y = y * p(x)
                if mask is not None:
                    y = y * mask.unsqueeze(-1)
            else:
                scale = z.new_ones(z.shape[:-1]) if mask is None else mask
                y = (scale.unsqueeze(-1) * y) * p(x)
            return y
        a = project(m.linear_a_g, m.linear_a_p)
        b = project(m.linear_b_g, m.linear_b_p)
        if not inplace_safe and torch.is_autocast_enabled() and torch.get_autocast_dtype("cuda") == torch.float16:
            sa, sb = a.std(), b.std()
            if sa != 0 and sb != 0:
                a, b = a / sa, b / sb
        a = a.movedim(-1, -3).flatten(0, -3)
        b = b.movedim(-1, -3).flatten(0, -3)
        with torch.autocast(z.device.type, enabled=False):
            if self.op is None or self.op.farf.device != z.device:
                self.op = H2Operator(self.plan, self.cfg, z.device)
            y = h2_trimul(a.float(), b.float(), self.layout, self.plan, self.cfg,
                          'outgoing' if m._outgoing else 'incoming', op=self.op)
        y = y.movedim(0, -1).reshape(*z.shape[:-1], -1)
        update = m.linear_z(m.layer_norm_out(y)) * m.linear_g(x).sigmoid()
        return update + z if inplace_safe and _add_with_inplace else update


def install(model, record, mode, order='dual_tree', b=32, rank=16, early=None):
    if mode not in ('dense','h2_exact','h2_r','h2_adaptive'):
        raise ValueError(mode)
    if mode == 'h2_adaptive' and (early is None or not 0 <= early <= 48):
        raise ValueError('Specify early block count')
    layout, plan = geometry(record, order, b)
    blocks = model.pairformer_stack.blocks
    assert len(blocks) == 48
    rank = b if mode == 'h2_exact' else rank
    if not 1 <= rank <= b:
        raise ValueError(rank)
    for i, block in enumerate(blocks):
        for name in ('tri_mul_out','tri_mul_in'):
            base = getattr(block, name)
            if isinstance(base, PlanarTriMul):
                base = base.base
            if mode != 'dense' and (mode != 'h2_adaptive' or i >= early):
                base = PlanarTriMul(base, layout, plan, rank).eval()
            setattr(block, name, base)
    return plan
