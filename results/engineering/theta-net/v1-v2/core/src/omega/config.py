# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed-width pair layouts and numerical controls. Vlad-Andrei Pomirleanu."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Layout:
    n: int
    p: int
    k: int
    dense: bool

    @property
    def slots(self):
        # A dense state has one copy. There are no separate pivot rows.
        return self.n if self.dense else 2 * self.p + self.k


@dataclass(frozen=True)
class Config:
    pivots: int = 24
    neighbors: int = 32
    dynamic: int = 8
    views: int = 8
    width: int = 64
    node: int = 96
    triangle: int = 12
    heads: int = 2
    head_dim: int = 8
    expansion: int = 4
    site_width: int = 768
    depth: int = 4
    iterations: int = 3
    ridge: float = 0.0625
    chunk: int = 512
    bits: int = 30
    reversible: bool = True
    deterministic: bool = True
    reference_qr: bool = False
    use_spans: bool = True
    use_transport: bool = True
    use_condensation: bool = True
    use_chirality: bool = True
    use_preconditioner: bool = True

    def __post_init__(self):
        if not (self.pivots >= 2 and 0 < self.dynamic <= self.neighbors - 4):
            raise ValueError("Insufficient static slots or pivots")
        if (
            min(
                self.views,
                self.node,
                self.triangle,
                self.heads,
                self.head_dim,
                self.expansion,
                self.site_width,
                self.chunk,
                self.iterations,
                self.width,
            )
            < 1
        ):
            raise ValueError("Dimensions must be positive")
        if not (2 <= self.depth <= 4096 and 8 <= self.bits <= 30 and 0 < self.ridge <= 1):
            raise ValueError("Invalid depth, mantissa budget or regularization")

    @property
    def threshold(self):
        return 2 * self.pivots + self.neighbors

    def layout(self, n):
        if n < 4:
            raise ValueError("At least four sites are required")
        if n <= self.threshold:
            return Layout(n, n, 0, True)
        p = min(n // 4, self.pivots)
        return Layout(n, p, min(n - 2 * p, self.neighbors), False)

    @classmethod
    def small(cls, **kw):
        base = dict(
            pivots=4,
            neighbors=8,
            dynamic=3,
            width=8,
            node=16,
            triangle=3,
            heads=1,
            head_dim=4,
            expansion=2,
            depth=2,
            chunk=32,
            views=3,
            site_width=24,
        )
        return cls(**(base | kw))
