# (c) 2026 Vlad-Andrei Pomirleanu
"""Rectangular QR, cyclic reduction and low-rank updates. Vlad-Andrei Pomirleanu."""


def householder_solve(o, a, b):
    """Least squares by successive reflectors, followed by triangular substitution.

    The last two dimensions are matrix dimensions. A must have full column rank.
    No factorization is dispatched to a host linear algebra library.
    """
    xp = o.xp
    n = a.shape[-1]
    if a.shape[-2] < n or b.shape[-2] != a.shape[-2]:
        raise ValueError("Tall full-rank system required")
    rows = []
    for k in range(n):
        x = a[..., 0]
        length = xp.sqrt((x * x).sum(-1))
        diag = xp.where(x[..., 0] >= 0, -length, length)
        u = o.cat((x[..., :1] - diag[..., None], x[..., 1:]))
        u = u * xp.rsqrt((u * u).sum(-1))[..., None]
        # Apply H = I - 2 u u^T to the trailing matrix and the right side.
        joined = o.cat((a[..., 1:], b))
        out = joined - 2 * u[..., None] * (u[..., None, :] @ joined)
        width = n - k - 1
        rows.append((diag, out[..., 0, :width], out[..., 0, width:]))
        a, b = out[..., 1:, :width], out[..., 1:, width:]
    result = None
    for diag, row, rhs in reversed(rows):
        if result is not None:
            rhs = rhs - (row[..., None, :] @ result)[..., 0, :]
        solved = (rhs / diag[..., None])[..., None, :]
        result = solved if result is None else o.cat((solved, result), -2)
    return result


def ridge_inverse(o, m, epsilon, reference=False):
    """argmin_W ||MW-I||_F^2 + epsilon ||W||_F^2 for positive epsilon."""
    p = m.shape[-1]
    if p != m.shape[-2] or p < 1:
        raise ValueError("Nonempty square pivot block required")
    if isinstance(epsilon, (float, int)):
        if epsilon <= 0:
            raise ValueError("Positive ridge required")
        epsilon = o.array(float(epsilon), o.fp)
    eye = o.xp.broadcast_to(o.eye(p), m.shape)
    aug = o.cat((m, eye * o.xp.sqrt(epsilon)[..., None, None]), -2)
    if o.is_torch and not reference and p >= 8:
        solve = o.xp.linalg.solve_triangular

        class Augmented(o.xp.autograd.Function):
            @staticmethod
            def forward(ctx, a):
                q, r = o.xp.linalg.qr(a, mode="reduced")
                w = solve(r, q[..., :p, :].swapaxes(-1, -2), upper=True)
                ctx.save_for_backward(a, r, w)
                return w

            @staticmethod
            def backward(ctx, grad):
                # Differentiate the rectangular least-squares optimality
                # equation. Two triangular solves apply the inverse action.
                a, r, w = ctx.saved_tensors
                z = solve(r.swapaxes(-1, -2), grad, upper=False)
                y = solve(r, z, upper=True)
                residual = o.cat((eye, eye * 0), -2) - a @ w
                return residual @ y.swapaxes(-1, -2) - (a @ y) @ w.swapaxes(-1, -2)

        return Augmented.apply(aug)
    rhs = o.cat((eye, eye * 0), -2)
    return householder_solve(o, aug, rhs)


def cross_inverse(o, m, cfg):
    scale = (m * m).mean(-1).sum(-1) + 1e-4
    return ridge_inverse(o, m, cfg.ridge * scale, cfg.reference_qr)


def _trim(o, x, n):
    if x.shape[0] < n:
        return o.cat((x, x[:1] * 0), 0)
    return x[:n]


def tridiagonal(o, diag, off, rhs):
    """Solve an SPD tridiagonal system with multiple columns in linear work."""
    n = diag.shape[0]
    if off.shape[0] != n - 1 or rhs.shape[0] != n:
        raise ValueError("Tridiagonal dimensions disagree")
    if n == 1:
        return rhs / diag[:, None]
    if o.device == "cuda" and n <= 256:
        from .cuda_grid import Tridiagonal

        return Tridiagonal.apply(diag, off, rhs)
    # Eliminate odd vertices. The Schur complement on even vertices is tridiagonal.
    odd = diag[1::2]
    ev = diag[::2]
    left = off[::2]
    right = _trim(o, off[1::2], len(odd)) if n > 2 else left * 0
    b = rhs[1::2]

    def collect(l, r):
        return _trim(o, l, len(ev)) + o.cat((r[:1] * 0, r), 0)[: len(ev)]

    d = ev - collect(left * left / odd, right * right / odd)
    f = rhs[::2] - collect((left / odd)[:, None] * b, (right / odd)[:, None] * b)
    g = (-left * right / odd)[: len(ev) - 1]
    x = tridiagonal(o, d, g, f)
    nxt = o.cat((x[1:], x[:1] * 0), 0)[: len(odd)]
    y = (b - left[:, None] * x[: len(odd)] - right[:, None] * nxt) / odd[:, None]
    return o.stack((x, _trim(o, y, len(ev))), 1).reshape(-1, rhs.shape[1])[:n]


def small_spd(o, a):
    """Inverse of I plus a PSD update by a scaled Newton iteration."""
    # The preconditioner constructs U with bounded norm. The iteration is
    # independent of graph order. The exact QR path is available for controls.
    if o.device == "cuda" and a.shape == (3, 3):
        from .cuda_dense import Inverse3

        return Inverse3.apply(a)
    scale = o.max(o.xp.abs(a).sum(-1))
    eye = o.eye(a.shape[0])
    x = eye / scale
    for _ in range(8):
        x = x @ (2 * eye - a @ x)
    return x


class Woodbury:
    """Inverse action of T + U diag(weights) U^T for tridiagonal T."""

    def __init__(self, o, diag, off, u, weights, exact=False):
        self.o, self.diag, self.off = o, diag, off
        self.u = u * o.xp.sqrt(weights)[None, :]
        self.z = tridiagonal(o, diag, off, self.u)
        eye = o.eye(u.shape[1])
        middle = eye + self.u.T @ self.z
        self.core = householder_solve(o, middle, eye) if exact else small_spd(o, middle)

    def __call__(self, rhs):
        base = tridiagonal(self.o, self.diag, self.off, rhs)
        return base - self.z @ (self.core @ (self.u.T @ base))
