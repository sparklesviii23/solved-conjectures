"""Peak live tensor bytes of a PyTorch computation (device independent).

Every tensor produced inside the mode is attributed to its storage. A storage is live
while at least one tensor produced inside the mode references it; storages that already
belonged to an input are not counted. This measures what the computation itself
allocates (allocator caching and fragmentation excluded).
"""
from __future__ import annotations

import weakref

import torch
from torch.utils._python_dispatch import TorchDispatchMode
from torch.utils._pytree import tree_leaves


class PeakLiveBytes(TorchDispatchMode):
    def __init__(self):
        super().__init__()
        self.refs: dict[int, int] = {}
        self.size: dict[int, int] = {}
        self.cur = 0
        self.peak = 0

    def _release(self, key):
        self.refs[key] -= 1
        if self.refs[key] == 0:
            self.cur -= self.size.pop(key)
            del self.refs[key]

    def __torch_dispatch__(self, func, types, args=(), kwargs=None):
        out = func(*args, **(kwargs or {}))
        inputs = {t.untyped_storage().data_ptr() for t in tree_leaves((args, kwargs)) if isinstance(t, torch.Tensor)}
        for t in tree_leaves(out):
            if not isinstance(t, torch.Tensor):
                continue
            st = t.untyped_storage()
            key = st.data_ptr()
            if key in self.refs:
                self.refs[key] += 1
            elif key in inputs or st.nbytes() == 0:
                continue
            else:
                self.refs[key] = 1
                self.size[key] = st.nbytes()
                self.cur += st.nbytes()
                self.peak = max(self.peak, self.cur)
            weakref.finalize(t, self._release, key)
        return out


def peak_mb(fn, *args) -> float:
    with torch.no_grad(), PeakLiveBytes() as m:
        out = fn(*args)
        del out
    return m.peak / 2 ** 20
