# (c) 2026 Vlad-Andrei Pomirleanu
"""A single reusable set of observation buffers for each execution shape."""

from omega2.model import forward
from omega2.loss import loss


def buffers(o, b):
    for k in sorted(b):
        if isinstance(b[k], tuple):
            yield from b[k]
        elif o.xp.is_tensor(b[k]):
            yield b[k]


class GraphBank:
    def __init__(self, o, weights, prior):
        self.o = o
        self.weights = weights
        self.prior = prior
        self.bank = {}

    def evaluate(self, b, y):
        out = forward(self.o, self.weights, b, self.prior, True)
        obj = loss(self.o, b, out, y)
        grad = self.o.xp.autograd.grad(obj, tuple(self.weights.values()))
        return obj.detach(), tuple(x.contiguous() for x in grad)

    def step(self, b, y):
        torch = self.o.xp
        cuda = torch.cuda
        values = (*buffers(self.o, b), y)
        key = b["task"], tuple((tuple(t.shape), t.dtype) for t in values)
        if key not in self.bank:
            stream = cuda.Stream()
            stream.wait_stream(cuda.current_stream())
            with cuda.stream(stream):
                for _ in range(3):
                    self.evaluate(b, y)
            cuda.current_stream().wait_stream(stream)
            graph = cuda.CUDAGraph()
            with cuda.graph(graph, stream=stream):
                obj, g = self.evaluate(b, y)
            self.bank[key] = graph, values, obj, g
        graph, storage, obj, g = self.bank[key]
        for dst, src in zip(storage, values, strict=True):
            if dst is not src:
                dst.copy_(src)
        graph.replay()
        return obj, g
