# (c) 2026 Vlad-Andrei Pomirleanu
"""One observation arena, one parameter vector and sequential graph replay."""

from dataclasses import dataclass
import numpy as np
from .observations import host
from .model import initialize, forward, count
from .loss import loss


@dataclass(frozen=True)
class Packet:
    task: str
    layout: tuple
    data: object

    @property
    def key(self):
        return self.task, self.layout

    def unpack(self, arena):
        b = dict(task=self.task)
        target = None
        for key, dtype, shape, lo, hi in self.layout:
            x = arena[lo:hi].view(dtype).view(shape)
            if key == "target":
                target = x
            else:
                b[key] = x
        return b, target


def pack(torch, b, y=None, pin=False):
    """Serialize a target-free observation, then append the supervision if supplied."""
    table = []
    names = []
    length = 0
    inputs = {k: v for k, v in b.items() if k != "task"}
    if y is not None:
        inputs["target"] = np.pad(y, ((0, len(b["raw"]) - len(y)), (0, 0))).astype("f")
    for key, v in sorted(inputs.items()):
        dtype = np.int64 if v.dtype in (np.int32, np.int64) else v.dtype
        t = torch.from_numpy(np.ascontiguousarray(v, dtype=dtype))
        n = t.numel() * t.element_size()
        table.append(t.view(torch.uint8).reshape(-1))
        names.append((key, t.dtype, tuple(t.shape), length, length + n))
        length += ((n + 255) // 256) * 256
    data = torch.empty(length, dtype=torch.uint8, pin_memory=pin)
    for (_, _, _, lo, hi), value in zip(names, table, strict=True):
        data[lo:hi].copy_(value)
    return Packet(b["task"], tuple(names), data)


class Vector:
    def __init__(self, o, initial):
        self.sizes = [x.size for x in initial.values()]
        self.shapes = {k: v.shape for k, v in initial.items()}
        self.o = o
        self.value = o.array(np.concatenate([v.reshape(-1) for v in initial.values()]))
        if o.is_torch:
            self.value.requires_grad_(True)

    def decode(self, value):
        if self.o.is_torch:
            chunks = value.split(self.sizes)
        else:
            chunks = self.o.xp.split(value, np.cumsum(self.sizes)[:-1].tolist())
        return {k: x.reshape(self.shapes[k]) for k, x in zip(self.shapes, chunks, strict=True)}


class Step:
    """The norm clip, Adam moments and moving mean are part of each update."""

    def __init__(self, o, seed, prior):
        self.o = o
        if o.device == "cuda":
            o.xp.utils.deterministic.fill_uninitialized_memory = False
        self.prior = prior
        self.vector = Vector(o, initialize(seed))
        self.params = sum(self.vector.sizes)
        v = self.vector.value
        self.ema = v.detach().clone() if o.is_torch else v
        self.first = o.xp.zeros_like(v)
        self.second = o.xp.zeros_like(v)
        self.clock = o.zeros((4,))
        self.iterations = 0

    def evaluate(self, v, b, y):
        w = self.vector.decode(v)
        return loss(self.o, b, forward(self.o, w, b, self.prior, True), y)

    def torch_step(self, b, y):
        t = self.o.xp
        v = self.vector.value
        obj = self.evaluate(v, b, y)
        g = t.autograd.grad(obj, v)[0]
        with t.no_grad():
            if self.o.device == "cuda":
                from .kernels import moments

                moments(v, g, self.first, self.second, self.ema, self.clock)
                return obj.detach()
            lr, rate, d1, d2 = self.clock.unbind()
            g = g / t.clamp(t.linalg.vector_norm(g) + 1.0e-6, min=1.0)
            self.first.mul_(0.9).add_(g, alpha=0.1)
            self.second.mul_(0.999).addcmul_(g, g, value=0.001)
            delta = (self.first * d1) / (t.sqrt(self.second * d2) + 1e-8)
            v.sub_(lr * delta)
            self.ema.lerp_(v, rate)
        return obj.detach()

    def schedule(self, lr):
        self.iterations += 1
        i = self.iterations
        return (lr, max(0.002, 9.0 / (i + 9)), 1.0 / (1.0 - 0.9**i), 1.0 / (1.0 - 0.999**i))

    def local_step(self, b, y, lr):
        o = self.o
        xp = o.xp
        lr, rate, d1, d2 = self.schedule(lr)
        if o.is_torch:
            self.clock.copy_(xp.tensor([lr, rate, d1, d2], dtype=xp.float32))
            return self.torch_step(b, y)
        v = self.vector.value
        obj, g = xp.value_and_grad(lambda z: self.evaluate(z, b, y))(v)
        g = g / o.clip(xp.sqrt((g * g).sum()) + 1.0e-6, 1.0, 1.0e30)
        self.first = 0.9 * self.first + 0.1 * g
        self.second = 0.999 * self.second + 0.001 * g * g
        v = v - lr * (self.first * d1) / (xp.sqrt(self.second * d2) + 1e-8)
        self.ema = self.ema + rate * (v - self.ema)
        self.vector.value = v
        xp.eval(obj, v, self.first, self.second, self.ema)
        return obj

    def predict(self, b, ema=True, **flags):
        v = self.ema if ema else self.vector.value
        if self.o.is_torch:
            with self.o.xp.no_grad():
                return forward(self.o, self.vector.decode(v), b, self.prior, **flags)
        return forward(self.o, self.vector.decode(v), b, self.prior, **flags)


class GraphBank:
    """All captures share one byte arena. Graphs must run sequentially."""

    def __init__(self, step, max_bytes):
        self.step = step
        self.t = step.o.xp
        cuda = self.t.cuda
        self.arena = self.t.empty(max_bytes, dtype=self.t.uint8, device="cuda")
        self.pool = cuda.graph_pool_handle()
        self.stream = cuda.Stream()
        self.bank = {}
        self.replays = 0

    def stage(self, packet):
        n = packet.data.numel()
        if n > len(self.arena):
            raise ValueError("Observation exceeds reserved arena")
        self.arena[:n].copy_(packet.data, non_blocking=True)

    def set_clock(self, values):
        self.step.clock.copy_(
            self.t.tensor(values, dtype=self.t.float32, device="cpu"), non_blocking=True
        )

    def capture(self, packet):
        if packet.key in self.bank:
            return
        self.stage(packet)
        b, y = packet.unpack(self.arena)
        fn = (lambda: self.step.predict(b)) if y is None else (lambda: self.step.torch_step(b, y))
        cuda = self.t.cuda
        # The moment state, parameters and schedule are invariant to warmup.
        tensors = (
            self.step.vector.value,
            self.step.first,
            self.step.second,
            self.step.ema,
            self.step.clock,
        )
        copies = [x.detach().clone() for x in tensors]
        self.set_clock((1e-5, 0.01, 10.0, 1000.0))
        self.stream.wait_stream(cuda.current_stream())
        with cuda.stream(self.stream):
            for _ in range(3):
                fn()
        cuda.current_stream().wait_stream(self.stream)
        graph = cuda.CUDAGraph()
        with cuda.graph(graph, stream=self.stream, pool=self.pool):
            out = fn()
        with self.t.no_grad():
            for dst, src in zip(tensors, copies, strict=True):
                dst.copy_(src)
        self.bank[packet.key] = (graph, out)

    def run(self, packet, lr=None, record=True):
        if record:
            self.capture(packet)
        self.stage(packet)
        if lr is not None:
            self.set_clock(self.step.schedule(lr))
        if record:
            graph, out = self.bank[packet.key]
            graph.replay()
            self.replays += 1
            return out
        b, y = packet.unpack(self.arena)
        return self.step.predict(b) if y is None else self.step.torch_step(b, y)
