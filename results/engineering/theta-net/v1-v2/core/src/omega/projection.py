# (c) 2026 Vlad-Andrei Pomirleanu
"""Bound the reduction length of tall projection adjoints."""


def block_product(o, x, g, tile=256):
    a = x.reshape(-1, x.shape[-1])
    b = g.reshape(-1, g.shape[-1])
    groups = len(a) // tile
    if groups < 2:
        return a.T @ b
    n = groups * tile
    u = a[:n].reshape(groups, tile, -1)
    v = b[:n].reshape(groups, tile, -1)
    blocks = u.swapaxes(1, 2) @ v
    if not o.is_torch and o.device=="cpu" and groups>2:
        # Keep adjacent block sums balanced on the CPU vector path.
        while len(blocks)>1:
            end = 2*(len(blocks)//2)
            val = blocks[:end:2]+blocks[1:end:2]
            blocks = val if end==len(blocks) else o.cat((val,blocks[-1:]),0)
        partial = blocks[0]
    else:
        partial = blocks.sum(0)
    if n != len(a):
        partial = partial + a[n:].T @ b[n:]
    return partial


def project(o, x, w):
    if x.ndim == 2 and len(x) == 1:
        return project(o, o.cat((x, x), 0), w)[:1]
    if o.is_torch:
        if not o.xp.is_grad_enabled():
            return x @ w

        class Projection(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, a, b):
                ctx.save_for_backward(a, b)
                return a @ b

            @staticmethod
            def backward(ctx, grad):
                a, b = ctx.saved_tensors
                return grad @ b.T, block_product(o, a, grad)

        return Projection.apply(x, w)

    @o.xp.custom_function
    def inner(a, b):
        return a @ b

    @inner.vjp
    def adjoint(primals, g, result):
        a, b = primals
        return g @ b.T, block_product(o, a, g)

    return inner(x, w)
