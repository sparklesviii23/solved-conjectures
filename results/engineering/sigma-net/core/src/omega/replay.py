# (c) 2026 Vlad-Andrei Pomirleanu
"""Shape-specific CUDA graphs for changing streamed observations.

Only the differentiable evaluation is captured. The optimizer, norm checks,
EMA update and copy into reusable buffers remain in the measured interval.
"""

from .objective import loss


def buffers(o, b):
    for key in sorted(b):
        v = b[key]
        if isinstance(v, tuple):
            yield from v
        elif o.xp.is_tensor(v):
            yield v


def signature(o, b, y):
    return (b["task"], b["layout"], tuple((tuple(t.shape), t.dtype) for t in (*buffers(o, b), y)))


def differentiate(tr, b, y):
    torch = tr.o.xp
    out = tr.model(b)
    value = loss(tr.o, b, out, y, tr.cfg)
    params = tuple(tr.model.parameters())
    # autograd.grad can return strided views. Fused Adam requires the same
    # contiguous layout as the parameter and both moment tensors.
    if getattr(tr, "diagnose", False):
        last = []
        pending = [value.grad_fn]
        seen = set()
        while pending:
            node = pending.pop()
            if node is None or node in seen:
                continue
            seen.add(node)
            node.register_prehook(lambda args, name=node.name(): last.append(name))
            pending.extend(n for n, _ in node.next_functions)
        try:
            grads = torch.autograd.grad(value, params)
        except RuntimeError as err:
            raise RuntimeError(f"Last derivative nodes {last[-6:]}") from err
    else:
        grads = torch.autograd.grad(value, params)
    grads = tuple(g.contiguous() for g in grads)
    checks = [
        v.detach().abs().amax()
        for v in out.values()
        if torch.is_tensor(v) and v.is_floating_point()
    ]
    checks.extend(
        v.detach().abs().amax() for v in out["proposals"].values() if v.is_floating_point()
    )
    return value.detach(), torch.stack(checks).amax(), grads


class Record:
    def __init__(self, tr, b, y):
        self.o = tr.o
        torch = self.o.xp
        self.key = signature(self.o, b, y)

        def owned(x):
            if isinstance(x, tuple):
                return tuple(map(owned, x))
            return x.clone() if torch.is_tensor(x) else x

        b = {k: owned(v) for k, v in b.items()}
        y = y.clone()
        self.storage = tuple(buffers(self.o, b)) + (y,)
        self.graph = torch.cuda.CUDAGraph()
        with torch.cuda.graph(self.graph):
            self.outputs = differentiate(tr, b, y)

    def evaluate(self, b, y):
        if signature(self.o, b, y) != self.key:
            raise ValueError("Graph signature mismatch")
        with self.o.xp.no_grad():
            for dest, src in zip(self.storage, (*buffers(self.o, b), y), strict=True):
                if dest.data_ptr() != src.data_ptr():
                    dest.copy_(src)
        self.graph.replay()
        return self.outputs


class Records:
    def __init__(self, tr):
        self.tr = tr
        self.graphs = {}
        self.warm = set()
        self.replays = 0
        self.side = tr.o.xp.cuda.Stream()

    def evaluate(self, b, y):
        tr = self.tr
        key = signature(tr.o, b, y)
        if key not in self.warm:
            # Warm-up is a real training observation. No extra updates.
            cuda = tr.o.xp.cuda
            self.side.wait_stream(cuda.current_stream())
            with cuda.stream(self.side):
                out = differentiate(tr, b, y)
                for tensor in (*buffers(tr.o, b), y):
                    tensor.record_stream(self.side)
            cuda.current_stream().wait_stream(self.side)
            for tensor in (*out[:2], *out[2]):
                tensor.record_stream(cuda.current_stream())
            self.warm.add(key)
            return out
        if key not in self.graphs:
            self.graphs[key] = Record(tr, b, y)
        self.replays += 1
        return self.graphs[key].evaluate(b, y)


class Optimizer:
    """One graph for Adam and the moving average, independent of graph order."""

    def __init__(self, tr):
        self.tr = tr
        t = tr.o.xp
        self.params = list(tr.model.parameters())
        self.grads = [t.empty_like(p) for p in self.params]
        self.lr = t.zeros((), device=tr.o.device)
        self.rate = t.zeros_like(self.lr)
        self.graph = None
        self.warm = False
        tr.opt = t.optim.Adam(self.params, lr=self.lr, capturable=True, fused=True)

    def advance(self):
        tr = self.tr
        t = tr.o.xp
        for param, g in zip(self.params, self.grads, strict=True):
            param.grad = g
        norm = t.nn.utils.clip_grad_norm_(self.params, 1.0)
        tr.opt.step()
        with t.no_grad():
            if tr.ema is not None:
                saved = list(tr.ema.values())
                differences = t._foreach_sub(list(tr.w.values()), saved)
                t._foreach_mul_(differences, self.rate)
                t._foreach_add_(saved, differences)
            magnitude = t.stack(t._foreach_norm(self.params, 2.0)).amax()
        return norm, magnitude

    def apply(self, b, y, lr, rate):
        tr = self.tr
        t = tr.o.xp
        value, maximum, gradients = tr.records.evaluate(b, y)
        with t.no_grad():
            t._foreach_copy_(self.grads, list(gradients))
            self.lr.fill_(lr)
            self.rate.fill_(rate)
        if not self.warm:
            side = tr.records.side
            side.wait_stream(t.cuda.current_stream())
            with t.cuda.stream(side):
                stats = self.advance()
            t.cuda.current_stream().wait_stream(side)
            for x in stats:
                x.record_stream(t.cuda.current_stream())
            self.warm = True
        else:
            if self.graph is None:
                self.graph = t.cuda.CUDAGraph()
                with t.cuda.graph(self.graph):
                    self.stats = self.advance()
            self.graph.replay()
            stats = self.stats
        # A nonfinite value aborts the run before the next observation.
        tr.o.finite(t.stack((value, maximum, *stats)))
        return value
