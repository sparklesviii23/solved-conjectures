"""Level-2 "native" block: the gated update applied directly to the compressed far cores.

This drops dense equivalence on purpose. Near blocks get the exact block; far cores S [F, C, r, r]
are treated as if their r x r entries were pair entries: LayerNorm and the projections act on the
channel vector of every core entry, the gates multiply core entries, and the contraction runs in
the fixed bases Q_z (no fiber pass, no skeleton, no lifting). It is the speed and memory ceiling of
a model trained natively in compressed space. Its output is not the dense block's output (the
nonlinearities do not commute with the basis change); RESULTS_V3.md reports latency, memory and
the deviation from the dense block for reference only.
"""
from __future__ import annotations

import numpy as np

try:
    import mlx.core as mx
except ImportError:  # pragma: no cover
    mx = None

from .persistent_h2 import H2State
from .v3_engine import V3Engine


class NativeSkeleton(V3Engine):
    def stage_ab(self, z: H2State, p) -> H2State:
        base, G = self.base, self.G
        Ch = p.w_ab.shape[1] // 4
        Cg = Ch // G
        Q32 = self._mx(self.Qz, mx.float32)
        C = z.near.shape[-1]
        E = z.near.shape[0]
        entries = z.core.transpose(0, 2, 3, 1).astype(self.dtype)  # core entries as pseudo-entries [F, r, r, C]
        y_near, y_core = [], []
        for c0, c1, g in self.channel_chunks(Ch):
            cw = c1 - c0
            w_g = self._chan_params(p, c0, c1)
            an, bn = [], []
            for sl in self._chunks(E, self.b * self.b * (C + 6 * cw) * 2 * 2):
                a, b = self._ab_group(z.near[sl], p, w_g, base.near_mask[sl])
                mx.eval(a, b)
                an.append(a)
                bn.append(b)
            an, bn = mx.concatenate(an, 0), mx.concatenate(bn, 0)
            a, b = self._ab_group(entries, p, w_g)
            ca, cb = a.transpose(0, 3, 1, 2).astype(mx.float32), b.transpose(0, 3, 1, 2).astype(mx.float32)
            if p.direction == "incoming":
                an, bn = an[base.tperm].swapaxes(1, 2), bn[base.tperm].swapaxes(1, 2)
                ca, cb = ca[self.far_tperm].swapaxes(-1, -2), cb[self.far_tperm].swapaxes(-1, -2)
            Qc = mx.repeat(Q32[g:g + 1], cw, axis=0)
            y = base.contract(H2State(an, self._dense_core(ca)), H2State(bn, self._dense_core(cb)), Qc)
            yc = y.core[self.far_flat]
            mx.eval(y.near, yc)
            y_near.append(y.near)
            y_core.append(yc)
            del an, bn, ca, cb, y
        out = H2State(mx.concatenate(y_near, -1), mx.concatenate(y_core, 1))
        mx.eval(out.near, out.core)
        return out

    def stage_c(self, z: H2State, y: H2State, p) -> H2State:
        base = self.base
        C = z.near.shape[-1]
        near = []
        for sl in self._chunks(z.near.shape[0], self.b * self.b * 3 * C * 2 * 2):
            o = z.near[sl] + base._update_entries(z.near[sl], y.near[sl], p)
            mx.eval(o)
            near.append(o)
        ze = z.core.transpose(0, 2, 3, 1)
        ye = y.core.transpose(0, 2, 3, 1).astype(self.dtype)
        core = (ze + base._update_entries(ze.astype(self.dtype), ye, p).astype(mx.float32)).transpose(0, 3, 1, 2)
        out = H2State(mx.concatenate(near, 0), core)
        mx.eval(out.near, out.core)
        return out

    def block(self, z: H2State, p) -> H2State:
        if self.sk_ab is None:
            self.Qab, self.sk_ab = self.Qz, self.sk_z
        y = self.stage_ab(z, p)
        out = self.stage_c(z, y, p)
        self.blocks_done += 1
        return out


__all__ = ["NativeSkeleton", "np"]
