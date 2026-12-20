# (c) 2026 Vlad-Andrei Pomirleanu
import numpy as np
from omega.dyadic import reduce_sum, gather
from omega.ops import cross


def total(o, x, axis):
    # The derivative is that of the corresponding real linear map.
    exact = reduce_sum(o, o.stop(x), axis)
    y = x.sum(axis)
    return exact + (y - o.stop(y))


def packets(o, u, donor, acceptor):
    n = len(u)

    def shifted(x, sign):
        z = o.zeros((2, 8))
        data = o.cat([z, x * u[:, None], z], 0)
        return o.cat([data[2 + sign * t : 2 + sign * t + n] for t in range(-2, 3)])

    return shifted(donor, 1), shifted(acceptor, -1)


def action(o, a, b, c):
    return total(o, a * total(o, b * c[:, None], 0)[None, :], 1)


def scale(o, u, a, b, cap=True):
    c = o.float(u > 0)
    a = a * c[:, None]
    b = b * c[:, None]
    for _ in range(4):
        r = u / (1e-8 + action(o, a, b, c))
        c = u / (1e-8 + action(o, b, a, r))
    left, right = a * r[:, None], b * c[:, None]
    if cap:
        mass = marginal(o, left, right)
        t = o.clip(u / (mass + 1e-8), 0.0, 1.0)[:, None]
        left, right = left * t, right * t
    return left, right


def marginal(o, a, b):
    ones = a[:, 0] * 0 + 1
    return (action(o, a, b, ones) + action(o, b, a, ones)) * 0.5


def entries(o, a, b, i, j):
    return 0.5 * (total(o, gather(o,a,i) * gather(o,b,j), 1) + total(o, gather(o,b,i) * gather(o,a,j), 1))


def pivot_tensor(o, x, n):
    y = o.stop(x[:n])
    ids = o.ids(n)
    used = ids < 0
    selected = []
    for _ in range(min(n, 24)):
        norms = total(o, y * y, 1)
        scores = o.xp.where(used, -1.0, norms)
        k = -o.max(o.xp.where(scores == o.max(scores), -ids, -n))
        selected.append(k)
        used = used | (ids == k)
        row = y[k.reshape(1)]
        denom = norms[k.reshape(1)]
        y = y - total(o, y * row, 1)[:, None] * row / o.xp.where(denom > 0, denom, 1.0)
    return o.stack(selected, 0)


def pivots(o, x, n):
    return o.numpy(pivot_tensor(o, x, n))


def support(n, indices, edges, extra=()):
    anchors = set(indices)
    k = min(32, n - len(indices))
    adj = [{} for _ in range(n)]
    for i, j in edges:
        if not (0 <= i < n and 0 <= j < n):
            raise ValueError("edge")
        if j not in anchors:
            adj[i][j] = None
        if i not in anchors:
            adj[j][i] = None
    if any(len(row) > k for row in adj):
        raise ValueError("mandatory degree")
    for i, j in extra:
        if j not in anchors and len(adj[i]) < k:
            adj[i][j] = None
    for i, row in enumerate(adj):
        for d in range(n):
            if len(row) == k:
                break
            for j in (i + d, i - d):
                if 0 <= j < n and j not in anchors and len(row) < k:
                    row[j] = None
    return np.array([list(indices) + list(row) for row in adj])


def volume(o, x, i, j):
    origin=gather(o,x,i)
    next_site=gather(o,x,i+1)
    a=next_site-origin
    b=gather(o,x,j)-origin
    c=gather(o,x,j-1)-next_site
    return total(o, a * cross(o, b, c), 1)


def wells(o, logits, bias):
    xp = o.xp
    return (
        xp.sigmoid(logits[:, 0] + bias),
        3 + 5 * xp.sigmoid(logits[:, 1]),
        xp.exp(o.clip(logits[:, 2], -4.0, 8.0)),
    )


def energy(o, d, p, short, long, t1, t0):
    xp = o.xp

    def rho(x):
        return xp.sqrt(x * x + 1e-6) - 0.001

    return -xp.logaddexp(
        xp.log(p) - rho(d - short) / t1, xp.log1p(-p) - rho(d - long) / t0
    )


def four_targets(o, p, short, long, indices, scores, threshold):
    xp = o.xp
    indices = o.convert(indices)
    i, j = indices[:, 0], indices[:, 1]
    mask = p > 0.5
    eligible = (xp.abs(i - j) >= 12) & (p > threshold) & (~mask)
    keys = xp.round(o.stop(scores) * 1073741824.0)
    ids = o.ids(len(i))
    masks = [mask]
    for _ in range(3):
        best = o.max(xp.where(eligible, keys, -1.0))
        take = eligible & (keys == best)
        for column in (i, j, ids):
            first = -o.max(xp.where(take, -column, -2147483647))
            take = take & (column == first)
        mask = mask | take
        masks.append(mask)
        for col in (i, j):
            idx = o.max(xp.where(take, col, -1))
            eligible = eligible & (i != idx) & (j != idx)
    m = o.float(o.stack(masks, 0))
    return m * short + (1 - m) * long


def collapse(o, x, e, training, temperature):
    if training:
        return (o.softmax(-e / temperature, 0)[:, None, None] * x).sum(0)
    ids = o.ids(len(e))
    k = -o.max(o.xp.where(e == -o.max(-e), -ids, -len(e)))
    return x[k.reshape(1)][0]
