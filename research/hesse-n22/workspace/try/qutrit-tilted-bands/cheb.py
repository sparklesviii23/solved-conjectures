"""Floating proposal generator adapted from qutrit-star-exact-0715/band_fit2.py. Run accept.py to test the result exactly."""
from pathlib import Path
from itertools import product
import sys, json, time
import numpy as np
from scipy.sparse import coo_matrix, vstack
from scipy.optimize import linprog
from math import comb
import os
from fractions import Fraction

d0 = json.load(open(Path(__file__).with_name("rule.json")))
w, hstar = map(lambda name: float(Fraction(d0[name])), ["w", "hstar"])
_PH, _PD, _PX, _PY, _PZ = [
    [float(Fraction(f)) for f in reversed(d0[name])]
    for name in ["h", "d", "bX", "bY", "bZ"]
]
os.environ["RULE"] = "tilt" + os.getenv("K", "1")


def basis(n):
    return np.linalg.inv(
        [
            [comb(n, i) * x**i * (1 - x) ** (n - i) for i in range(n + 1)]
            for x in np.linspace(0, 1, n + 1)
        ]
    )


def fit(v, ml, mh, npb=9, nsb=6):
    start = time.time()
    al = (1 - v) / 3
    R = 3 / (1 - v) - 2
    P = np.linspace(0, 1 / 3, npb + 1)
    S = ml * (mh * R / ml) ** ((1 - np.cos(np.linspace(0, np.pi, nsb + 1))) * 0.5)
    maxs = len(S)
    nodes = []
    idx = {}
    cells = []
    for ip in range(npb):
        for js in range(nsb):
            pl, pr = P[ip : ip + 2]
            sl, sr = S[js : js + 2]
            if sr < (1 - v) / (v * (2 - 3 * pl)) or sl > min(
                (1 + 2 * v) / (1 - v + 3 * v * pl), ml + (1 - ml) / pl if pl else 100
            ):
                continue
            for ii, jj in product(range(ip, ip + 2), range(js, js + 2)):
                if (ii, jj) not in idx:
                    idx[ii, jj] = len(nodes)
                    nodes.append((ii, jj))
            cells.append((ip, js))
    n = len(nodes)
    D = 5 * n + 4
    rows = []
    cols = []
    val = []
    bs = []

    def add(rr, b):
        m = len(bs)
        bs.append(b)
        for k, z in rr.items():
            if abs(z) > 1e-12:
                rows.append(m)
                cols.append(k)
                val.append(z)

    # label row constraint in p and s with exact Bernstein degrees for family
    I3 = basis(3)
    I2 = basis(2)
    for ip, js in cells:
        ix = [idx[ip + a, js + b] for a, b in product(range(2), repeat=2)]
        keys = [5 * i + d for i in ix for d in range(5)] + [D - 4, D - 3, D - 2, D - 1]
        mat = np.zeros((4, 3, 25))
        for i, tau in enumerate(np.linspace(0, 1, 4)):
            for j, eta in enumerate(np.linspace(0, 1, 3)):
                p = (1 - tau) * P[ip] + tau * P[ip + 1]
                s = (1 - eta) * S[js] + eta * S[js + 1]
                interp = np.outer([1 - tau, tau], [1 - eta, eta]).flatten()
                mat[i, j, :20] = np.outer(
                    interp,
                    [
                        -3 * p * (1 - p),
                        -3 * p * (1 / 3 - p),
                        -p,
                        -3 * p * (1 - p * s),
                        -p * (al * s - (0.5 - al) * mh),
                    ],
                ).flatten()
                mat[i, j, 20:] = [
                    -p * (2 * al - v * mh / 3),
                    1 - 9 * p,
                    p * (s - 1),
                    p,
                    p * ((w - v) * s + 3 * v * hstar * s * p * p),
                ]
        ct = np.einsum("ai,bj,ijk->abk", I3, I2, mat).reshape(-1, 25)
        for row in ct:
            add(dict(zip(keys, row[:-1])), row[-1])
    for (ii, jj), k_ in list(idx.items()):
        if (ii, jj + 1) in idx:
            add({5 * k_ + 4: 1.0, 5 * idx[ii, jj + 1] + 4: -1.0}, 0.0)
    ip, js = np.array(nodes).T
    pp = P[ip]
    ss = S[js]
    # outer hull of adjacent cells; use physical ratio bounds to omit impossible pairs
    i, j = np.triu_indices(n)
    sl = S[np.maximum(js - 1, 0)]
    sh = S[np.minimum(js + 1, nsb)]
    pl = P[np.maximum(ip - 1, 0)]
    ph = P[np.minimum(ip + 1, npb)]
    c1 = 1 - 2 * al - al * sl[j] / sh[i]
    c2 = 1 - 2 * al - al * sl[i] / sh[j]
    xMax = np.minimum(
        1,
        np.maximum(0, (1 - 3 * pl[i]) * (1 - 3 * pl[j]))
        / (9 * np.maximum(1e-12, pl[i] * pl[j])),
    )
    valid = (
        (c1 >= 0)
        & (c2 >= 0)
        & (pl[i] * sl[i] + pl[j] * sl[j] + (1 - pl[i] - pl[j]) * ml <= 1 + 1e-9)
    )
    i = i[valid]
    j = j[valid]
    c1 = c1[valid]
    c2 = c2[valid]
    xMax = xMax[valid]
    p, u, s, t = pp[i], pp[j], ss[i], ss[j]
    sl1, sh1, tl1, th1 = sl[i], sh[i], sl[j], sh[j]

    def array(xx):
        h = np.polyval(_PH, xx)
        b = np.polyval(_PD, xx)
        bX = np.polyval(_PX, xx)
        bY = np.polyval(_PY, xx)
        U = b - (1 - v) * h
        V = (1 + 2 * v) * h - b
        return (
            s * (u * U + p * V) + t * (p * U + u * V),
            s * (u * bY - p * bX),
            t * (p * bY - u * bX),
        )

    # Seek dual profiles; rational polygon checks are separate.
    span1 = c1 * c1 / (c1 + c2 * sh[j] / sl[i] + 1e-15)
    span2 = c2 * c2 / (c2 + c1 * sh[i] / sl[j] + 1e-15)
    floor = np.minimum(np.minimum(sl[i] / sh[j], sl[j] / sh[i]), 1)
    ya = [(0 * c1, 0 * c1), (c1, -span1), (0 * c1 + 1, 0 * c1 - 1)]
    za = [(0 * c2, 0 * c2), (c2, -span2), (0 * c2 + 1, 0 * c2 - 1)]
    gg = [
        (
            (1 + floor) * v * (1 + z * z) / (2 * z) + 1 - floor,
            -(1 + floor) * v / (2 * z) - 1 + floor,
        )
        for z in (0.5, 0.65, 0.8, 0.95)
    ]
    lines = [(ya[1], ya[2]), (za[1], za[2])] + [
        (l, j) for k, l in enumerate(gg) for j in gg[k + 1 :]
    ]
    lines.extend(((a + c, b + d), g) for a, b in ya for c, d in za for g in gg)
    extra = [
        np.clip(
            np.divide(q - w, b - d, out=0 * xMax, where=np.abs(b - d) > 1e-15), 0, xMax
        )
        for (w, b), (q, d) in lines
    ]
    xx = np.concatenate(
        (
            np.linspace(0, 1, 51)[:, None] * xMax,
            np.stack(extra),
            np.maximum(0, xMax[None, :] - (np.linspace(0, 0.3, 10)[:, None]) ** 2),
        )
    )
    uc = np.sqrt(1 - xx)
    lpol = (1 - uc) / 2
    ct, ax, ay = array(xx)
    ux = np.minimum(1 - xx, c1 - span1 * xx)
    uy = np.minimum(1 - xx, c2 - span2 * xx)
    cap = np.minimum(
        1 - xx,
        v
        * np.minimum.reduce(
            [(1 + z * z - xx) / (2 * z) for z in (0.5, 0.65, 0.8, 0.95)]
        ),
    ) * (1 + floor) + (1 - xx) * (1 - floor)
    ux = np.minimum(ux, cap)
    uy = np.minimum(uy, cap)
    vx = np.stack([0 * xx, ux, 0 * xx, ux, np.minimum(ux, cap - uy)])
    vy = np.stack([0 * xx, 0 * xx, uy, np.minimum(uy, cap - ux), uy])

    def direction(l, h):
        m = np.clip(np.round(10 * float(os.getenv("K", "1")) * (l - h) / (l + h)), 0, 9)
        k = m / 10
        d = np.ceil(1000 * (1 - np.sqrt(1 - k * k))) / 1000
        return k, d

    k1, d1 = direction(sl1, th1)
    k2, d2 = direction(tl1, sh1)
    gx = xx * 0.5 * ((k1 - uc * d1) * sl1 - (k2 + uc * d2) * sh1)
    gy = xx * 0.5 * ((k2 - uc * d2) * tl1 - (k1 + uc * d1) * th1)
    delta = np.minimum(gx, 0) * 0

    fixed = set()
    zz = np.zeros(D)
    rng = np.random.default_rng(249)

    def grow(indices, wi):
        for a, b in indices:
            k1 = wi[a, b]
            rx = vx[k1, a, b]
            ry = vy[k1, a, b]
            key = (int(a), int(b), int(k1))
            if key in fixed:
                continue
            fixed.add(key)
            row = {}
            for ident, vs in [
                (i[b], [1, xx[a, b], rx, t[b]]),
                (j[b], [1, xx[a, b], ry, s[b]]),
            ]:
                for k, f in enumerate(vs):
                    row[5 * ident + k] = row.get(5 * ident + k, 0) + f
            xx0 = xx[a, b]
            cost = lpol[a, b] * (rx * s[b] + ry * t[b]) - gx[a, b] * rx - gy[a, b] * ry
            for ident, other in [(i[b], t[b]), (j[b], s[b])]:
                row[5 * ident + 4] = row.get(5 * ident + 4, 0) + 0.5 * (
                    cost - al * (1 - xx0) * other
                )
            row[D - 4] = cost
            add(row, ct[a, b] + ax[a, b] * rx + ay[a, b] * ry - 0.00004)

    limit = -3
    for it in range(int(os.environ.get("LPITERS", "32"))):
        va, vb, vc, vd, lam = zz[: 5 * n].reshape(n, 5).T
        polar = zz[-4] + 0.5 * (lam[i] + lam[j])
        ex = (vc[i] - ax + polar * lpol * s - polar * gx) * vx + (
            vc[j] - ay + polar * lpol * t - polar * gy
        ) * vy
        wi = ex.argmax(axis=0)
        viol = (
            va[i]
            + va[j]
            + (vb[i] + vb[j]) * xx
            + vd[i] * t
            + vd[j] * s
            - ct
            + ex.max(axis=0)
            - 0.5 * al * (1 - xx) * (lam[i] * t + lam[j] * s)
        )
        mx = viol.max()
        if mx <= 0.000015 and it:
            break
        bad = np.column_stack([viol.argmax(axis=0), np.arange(len(i))])
        bad = bad[viol.max(axis=0) > -0.000024]
        if len(bad) > 1500:
            rank = np.argpartition(-viol.ravel(), 400)[:400]
            bad = np.concatenate(
                [
                    np.array(np.unravel_index(rank, viol.shape)).T,
                    bad[rng.choice(len(bad), 1100, replace=False)],
                ]
            )
        grow(bad, wi)
        if it == 0:
            import highspy as hi

            model = hi.Highs()
            for k_, v_ in dict(
                output_flag=False,
                threads=1,
                primal_feasibility_tolerance=1e-8,
                dual_feasibility_tolerance=1e-8,
            ).items():
                model.setOptionValue(k_, v_)
            obj = np.r_[np.zeros(D - 1), -1.0]
            lo, up = np.array(
                ([(-2, 2)] * 4 + [(0, 10)]) * n
                + [(0, 15), (-8, 0), (-8, 8), (-3, 0.03)]
            ).T
            model.addCols(D, obj, lo, up, 0, [], [], [])
            mark = 0
            last = 0
        mat = coo_matrix(
            (val[last:], (np.array(rows[last:], int) - mark, cols[last:])),
            shape=(len(bs) - mark, D),
        ).tocsr()
        if len(bs) == mark:
            break
        model.addRows(
            len(bs) - mark,
            np.full(len(bs) - mark, -hi.kHighsInf),
            bs[mark:],
            mat.nnz,
            mat.indptr,
            mat.indices,
            mat.data,
        )
        mark = len(bs)
        last = len(rows)
        model.run()
        if model.getModelStatus() != hi.HighsModelStatus.kOptimal:
            raise RuntimeError(model.getModelStatus())
        zz = np.array(model.getSolution().col_value)
        if zz[-1] < 0:
            break
        if it % 3 == 0:
            print(
                "iter",
                it,
                "margin",
                round(zz[-1], 7),
                "viol",
                round(mx, 7),
                "elapsed",
                round(time.time() - start, 1),
                flush=True,
            )
    ms = np.array([mx])
    print(
        "result",
        v,
        ml,
        mh,
        npb,
        nsb,
        "margin",
        zz[-1],
        "worst",
        ms.max(),
        "time",
        time.time() - start,
        flush=True,
    )
    if zz[-1] > 0 and mx < 0.00015:
        file = Path(__file__).parent / (
            "fit_%s_%s_%s_%s.json"
            % (os.path.basename(os.environ["RULE"]).split(".")[0], v, ml, mh)
        )
        file.write_text(
            json.dumps(
                dict(
                    v=v,
                    K=os.getenv("K", "1"),
                    ml=ml,
                    mh=mh,
                    P=P.tolist(),
                    S=S.tolist(),
                    nodes=nodes,
                    coefs=np.r_[zz[:-4], zz[-3:]].tolist(),
                    polar=float(zz[-4]),
                )
            )
        )


if __name__ == "__main__":
    fit(*[float(z) for z in sys.argv[1:4]], *[int(z) for z in sys.argv[4:]])
