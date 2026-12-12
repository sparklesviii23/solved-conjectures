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


def charge(T,p,q,x,y):
    # T is the vector of free operators in program.py, followed by margin
    a=1/9-p;b=1/9-q;u=8*a+b;z=a+8*b;m=3*(a+b)
    h=[u+z*x-m,u*x+z-m,6*(a+b)*x]
    V=h+[y*f for f in h]+[z*y-m,2*(z-m)*y,2*z*x*y]
    r=2*x-1;w=1-p-q
    return sum((T[i]+r*(T[i+9]+r*T[i+18]))*v for i,v in enumerate(V))+w*(T[-1]/2+sum((T[27+2*j]+T[28+2*j]*y)*r**j for j in range(4)))
def edge(T,p,q,x,y,z,s,t):
    return s*charge(T,p,q,x,y)+t*charge(T,q,p,x,z)
def basis(n):
    return np.linalg.inv(
        [
            [comb(n, i) * x**i * (1 - x) ** (n - i) for i in range(n + 1)]
            for x in np.linspace(0, 1, n + 1)
        ]
    )


def fit(T,v, ml, mh, npb=9, nsb=6):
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
    D = 6 * n + 4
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
        keys = [6 * i + d for i in ix for d in range(6)] + [D - 4, D - 3, D - 2, D - 1]
        mat = np.zeros((4, 3, 29))
        for i, tau in enumerate(np.linspace(0, 1, 4)):
            for j, eta in enumerate(np.linspace(0, 1, 3)):
                p = (1 - tau) * P[ip] + tau * P[ip + 1]
                s = (1 - eta) * S[js] + eta * S[js + 1]
                interp = np.outer([1 - tau, tau], [1 - eta, eta]).flatten()
                mat[i, j, :24] = np.outer(
                    interp,
                    [
                        -3 * p * (1 - p),
                        -3 * p * (1 / 3 - p),
                        -p,
                        -3 * p * (1 - p * s),
                        -p * (al * s - (0.5 - al) * mh),
                        -p * al * s,
                    ],
                ).flatten()
                mat[i, j, 24:] = [
                    -p * (2 * al - v * mh / 3),
                    1 - 9 * p,
                    p * (s - 1),
                    p,
                    0.0,
                ]
        ct = np.einsum("ai,bj,ijk->abk", I3, I2, mat).reshape(-1, 29)
        for row in ct:
            add(dict(zip(keys, row[:-1])), row[-1])
    for (ii, jj), k_ in list(idx.items()):
        if (ii, jj + 1) in idx:
            add({6 * k_ + 4: 1.0, 6 * idx[ii, jj + 1] + 4: -1.0}, 0.0)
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


    def array(x):
        a=charge(T,p,u,x,0)
        b=charge(T,u,p,x,0)
        return s*a+t*b,s*(charge(T,p,u,x,1)-a),t*(charge(T,u,p,x,1)-b)
    active={}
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
            np.linspace(0, 1, 121)[:, None] * xMax,
            np.stack(extra),
            np.maximum(0, xMax[None, :] - (np.linspace(0, 0.3, 29)[:, None]) ** 2),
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

    v2=0.81649
    mix=(1-v2)/2
    pr=(mix-al)*(1-xx)
    prx=(v2*xx-mix*(1-xx))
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
                    row[6 * ident + k] = row.get(6 * ident + k, 0) + f
            xx0 = xx[a, b]
            cost = lpol[a, b] * (rx * s[b] + ry * t[b]) - gx[a, b] * rx - gy[a, b] * ry
            for ident, other in [(i[b], t[b]), (j[b], s[b])]:
                row[6 * ident + 4] = row.get(6 * ident + 4, 0) + 0.5 * (
                    cost - al * (1 - xx0) * other
                )
            for ident,cost0 in [(i[b],t[b]*(pr[a,b]+prx[a,b]*ry)),(j[b],s[b]*(pr[a,b]+prx[a,b]*rx))]:
                row[6*ident+5]=row.get(6*ident+5,0)+cost0
            row[D - 4] = cost
            active[len(bs)]=key
            add(row, ct[a, b] + ax[a, b] * rx + ay[a, b] * ry)

    limit = -3
    for it in range(int(os.environ.get("LPITERS", "32"))):
        va, vb, vc, vd, lam, eta = zz[: 6 * n].reshape(n, 6).T
        polar = zz[-4] + 0.5 * (lam[i] + lam[j])
        ex = (vc[i] - ax + prx*s*eta[j] + polar * lpol * s - polar * gx) * vx + (
            vc[j] - ay + prx*t*eta[i] + polar * lpol * t - polar * gy
        ) * vy
        wi = ex.argmax(axis=0)
        viol = (
            va[i]
            + va[j]
            + (vb[i] + vb[j]) * xx
            + vd[i] * t
            + vd[j] * s
            + pr*(s*eta[j]+t*eta[i])
            - ct
            + ex.max(axis=0)
            - 0.5 * al * (1 - xx) * (lam[i] * t + lam[j] * s)
        )
        mx = viol.max()
        if mx <= 1e-7 and it:
            break
        bad = np.column_stack([viol.argmax(axis=0), np.arange(len(i))])
        bad = bad[viol.max(axis=0) > -1e-7]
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
                ([(-5000, 5000)] * 4 + [(0, 5000)]*2) * n + [(0, 5000), (-5000, 0), (-5000, 5000), (-5000, 5000)]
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

    yy=np.array(model.getSolution().row_dual)
    keys=[k for k in active if yy[k]<-1e-10]
    a,b,k=np.array([active[w] for w in keys]).T
    c=edge(np.eye(len(T))[:,:,None],p[b],u[b],xx[a,b],vx[k,a,b],vy[k,a,b],s[b],t[b])@(-yy[keys])
    if os.getenv("SHOW"):
        for l in np.argsort(yy[keys])[:12]:
            r,h,g=a[l],b[l],k[l]
            print(np.round([-yy[keys[l]],p[h],u[h],s[h],t[h],xx[r,h],vx[g,r,h],vy[g,r,h]],5))
    return zz[-1],c,mx,it
