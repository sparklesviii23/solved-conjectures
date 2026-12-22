# (c) 2026 Vlad-Andrei Pomirleanu
"""Shared array operations, with no silent backend or device fallback."""

import math

import numpy as np


class Ops:
    def __init__(self, backend="torch", device="cpu"):
        self.is_torch = backend == "torch"
        self.lean = False
        self.device = device
        self.constants = {}
        if self.is_torch:
            import torch as t

            if device not in ("cpu", "cuda"):
                raise ValueError(device)
            self.xp = t
            self.index = t.int64
        elif backend == "mlx":
            import mlx.core as a

            if device not in ("cpu", "metal"):
                raise ValueError(device)
            a.set_default_device(a.cpu if device == "cpu" else a.gpu)
            self.xp = a
            self.index = a.int32
        else:
            raise ValueError(backend)
        self.fp = self.xp.float32
        self.i32 = self.xp.int32
        self.i64 = self.xp.int64
        self.boolean = self.xp.bool if self.is_torch else self.xp.bool_

    def array(self, x, dtype=None):
        if self.is_torch:
            return self.xp.as_tensor(x, device=self.device, dtype=dtype)
        return self.xp.array(x, dtype=dtype)

    def constant(self, values, dtype):
        key = tuple(values), dtype
        if key not in self.constants:
            self.constants[key] = self.array(values, dtype)
        return self.constants[key]

    def convert(self, x):
        if isinstance(x, dict):
            return {k: self.convert(v) for k, v in x.items()}
        if isinstance(x, tuple):
            return tuple(self.convert(v) for v in x)
        if isinstance(x, np.ndarray):
            return self.array(x, self.index if x.dtype in (np.int32, np.int64) else None)
        return x

    def numpy(self, x):
        if self.is_torch:
            return x.detach().cpu().numpy()
        return np.asarray(x)

    def stop(self, x):
        return x.detach() if self.is_torch else self.xp.stop_gradient(x)

    def cast(self, x, dtype):
        return x.to(dtype) if self.is_torch else x.astype(dtype)

    def float(self, x):
        return self.cast(x, self.fp)

    def view(self, x, dtype):
        if self.is_torch:
            return x.contiguous().view(dtype)
        return self.xp.view(x, dtype)

    def zeros(self, shape, dtype=None):
        if self.is_torch:
            return self.xp.zeros(shape, dtype=dtype or self.fp, device=self.device)
        return self.xp.zeros(shape, dtype=dtype or self.fp)

    def eye(self, n):
        if self.is_torch:
            key = ("eye", n)
            if key not in self.constants:
                self.constants[key] = self.xp.eye(n, dtype=self.fp, device=self.device)
            return self.constants[key]
        return self.xp.eye(n, dtype=self.fp)

    def ids(self, n):
        if self.is_torch:
            key = ("ids", n)
            if key not in self.constants:
                self.constants[key] = self.xp.arange(n, dtype=self.index, device=self.device)
            return self.constants[key]
        return self.xp.arange(n, dtype=self.index)

    def cat(self, args, axis=-1):
        if self.is_torch:
            return self.xp.cat(tuple(args), dim=axis)
        return self.xp.concatenate(list(args), axis=axis)

    def stack(self, args, axis=-1):
        if self.is_torch:
            return self.xp.stack(tuple(args), dim=axis)
        return self.xp.stack(list(args), axis=axis)

    def max(self, x, axis=None):
        if self.is_torch:
            return self.xp.amax(x, dim=axis)
        return self.xp.max(x, axis=axis)

    def clip(self, x, a, b):
        if self.is_torch:
            return x.clamp(min=a, max=b)
        return self.xp.clip(x, a, b)

    def sortidx(self, x, axis=-1):
        if self.is_torch:
            return self.xp.argsort(x, dim=axis, stable=True)
        return self.xp.argsort(x, axis=axis).astype(self.index)

    def take(self, x, idx, axis=-1):
        if self.is_torch:
            return self.xp.gather(x, axis, idx)
        return self.xp.take_along_axis(x, idx, axis=axis)

    def softmax(self, x, axis=-1):
        if self.is_torch:
            return self.xp.softmax(x, dim=axis)
        return self.xp.softmax(x, axis=axis, precise=True)

    def attention(self, q, k, v, mask):
        scale = 1.0 / math.sqrt(q.shape[-1])
        if self.is_torch:
            from torch.nn.functional import scaled_dot_product_attention

            return scaled_dot_product_attention(
                q.contiguous(), k.contiguous(), v.contiguous(), attn_mask=mask, scale=scale
            )
        return self.xp.fast.scaled_dot_product_attention(q, k, v, scale=scale, mask=mask)

    def ready(self, value):
        if self.lean and not self.is_torch:
            self.xp.eval(value)
        return value

    def collect(self, blocks, axis=0):
        return self.cat([self.ready(a) for a in blocks], axis)

    def sync(self, *args):
        if self.is_torch:
            if self.device == "cuda":
                self.xp.cuda.synchronize()
        else:
            self.xp.eval(*args)
            self.xp.synchronize()

    def finite(self, *trees):
        def arrays(x):
            if isinstance(x, dict):
                for v in x.values():
                    yield from arrays(v)
            elif isinstance(x, (tuple, list)):
                for v in x:
                    yield from arrays(v)
            elif hasattr(x, "dtype"):
                yield x
            elif x is None:
                raise ValueError("Missing tensor")

        tests = [self.xp.isfinite(v).all() for v in arrays(trees)]
        if not tests or not self.stack(tests).all().item():
            raise FloatingPointError("Nonfinite or empty result")


def norm(o, x, eps=1e-8):
    return o.xp.sqrt((x * x).sum(-1) + eps)


def unit(o, x, eps=1e-8):
    return x / norm(o, x, eps)[..., None]


def rms(o, x):
    return x * o.xp.rsqrt((x * x).mean(-1)[..., None] + 1e-5)


def cross(o, x, y):
    return o.stack(
        (
            x[..., 1] * y[..., 2] - x[..., 2] * y[..., 1],
            x[..., 2] * y[..., 0] - x[..., 0] * y[..., 2],
            x[..., 0] * y[..., 1] - x[..., 1] * y[..., 0],
        )
    )


def chunks(n, size):
    for start in range(0, n, size):
        yield slice(start, min(n, start + size))
