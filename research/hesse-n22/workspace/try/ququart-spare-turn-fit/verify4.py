"""Exact rational verification of ququart band tables, generalised from
paper/universal-bounds (verify_transfer.pyz, transfer.py) to an arbitrary
certified qutrit visibility V3 inside the planted-ray strategy.

Changes relative to transfer.py (all marked GEN below):
  * planted-ray constants b=(1-V3)/3, K=(1+2 V3)/3 replace 1/10, 4/5;
  * the planted-ray term 4 p_j (alpha-b)(1-x_ij) s_j >= 0 is now kept
    (it vanishes at V3=7/10, v=3/5); it requires alpha >= b, i.e. v <= (4V3-1)/3;
  * the small-m polar tail is parameterised by (v, m0, A, B, r).
The spare rule uses a bilinear overlap and flat budget per pivot.
Standard library only. Run with assertions enabled.
"""
import json
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
if __name__ == "__main__":
    import pathlib
    sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from pair_tools import plus, variable_times, int_coeff, root_check
from star_reference import QUQUART, parameters, binverse, minors

one = (F(1), F(0), F(0), F(0))
xp = (F(0), F(1), F(0), F(0))


def evaluate(poly, x):
    return sum(t*x**i for i, t in enumerate(poly))


ADAPTIVE = list(map(F,['-710912947/2500000000', '2203873457/5000000000', '15481955261/10000000000', '8195478821/10000000000', '-2530958547/5000000000', '-474585199/2000000000', '61738393/10000000000', '153807861/1250000000', '-50884047/625000000', '2792904701/10000000000', '0', '0', '0', '0', '5421199783/10000000000']))

def poly4(v):
    par = ADAPTIVE
    a, b, c, e, f, g, L, H, J, K, _, _, _, _, kap = par
    w = c/2-e/4+f/8+3*L/8+3*kap/32
    same = F(1, 3)+9*a/4+15*b/16+27*H/16

    def sample(x):
        _, _, _, diag, off, h, _ = minors(par, F(1), x, F(0), F(1), ambient=4)
        d0, ell, d2 = diag
        da = (1-x)*d0+x*d2-2*x*(1-x)*off[1][0]
        return ell-(1-v)*(3*h+ell)/4, 3*h-ell-(1-v)*(9*h-ell)/4, da-ell, ell-d2
    values = [sample(x) for x in (F(0), F(1, 4), F(1, 2))]
    polys = []
    for k in range(4):
        a, b, c = [row[k]/(1-x if k in (2, 3) else 1) for row, x in zip(values, (F(0), F(1, 4), F(1, 2)))]
        C = 8*(c+a-2*b)
        polys.append((a, 4*(b-a)-C/4, C, F(0)))
    for x in (F(1, 6), F(2, 7), F(2, 3), F(7, 8), F(1)):
        assert all(evaluate(p, x)*(1-x if k in (2, 3) else 1) == out for k, (out, p) in enumerate(zip(sample(x), polys)))
    return w, same, 9*kap/8, polys


def plant_constants(v, v3):
    """GEN: planted ray with the qutrit simulator at visibility v3 on P_i^perp."""
    alpha = (1-v)/4
    b = (1-v3)/3
    K = (1+2*v3)/3
    assert 0 < v3 < 1 and alpha >= b, "need v <= (4 v3 - 1)/3"
    return alpha, b, K


def small_tail(v, m0, A, B, r):
    """GEN of transfer.small_tail: polar pair + cheapest default, for m <= m0."""
    v, m0, A, B, r = map(F, (v, m0, A, B, r))
    alpha = (1-v)/4
    R = 4/(1-v)-3
    # l(x) y <= A x + B y on 0<=y<=min(1-x, v sqrt(1-x)); t = sqrt(1-x).
    assert 0 < v < 1 and A >= 0
    assert root_check(int_coeff((A, 0, -A-F(1, 2)+B, F(1, 2))), F(0), v)
    assert root_check(int_coeff((A, -v*(F(1, 2)-B), v/2-A, 0)), v, F(1))
    assert r >= 1 and r*r >= R
    S = 4*r/(16*(1+r)**2)
    pair = F(8, 3)*(A*(F(1, 4)-S)+B/4)
    lower = 2*alpha-pair-v*m0/2
    assert lower > 0, float(lower)
    print("Ququart polar pair and common default at", v, "for m<=", m0, ", surplus >=", lower, flush=True)
    return lower


# Joint rotation on a planted basis. Prices relative to their minimum.
CA,CB=F(33,25),F(7,4)

def angular_bound(v):
    assert 0<v<=F(5,8)
    R=F(23,3)
    assert 4/(1-v)-3<=R
    # Tangents to sqrt(kx), sqrt((3-k)(1-x)) at rational square roots.
    cuts=((1,1,'0.2391','1.3732'),(1,2,'0.48875','0.93838'),
          (R,1,'0.33101','1.33449'),(R,2,'0.70755','0.86585'))
    slack=[]
    for p in (1,R):
        for t in (1,R):
            assert 4*CA*p+4*CB*t >= (p+t)*2*(1+F(17321,10000))
            assert F(17321,10000)**2>3
    for p,k,u,w in cuts:
        u,w=F(u),F(w)
        for x in (0,1):
            bound=(p+R)*(x+(u+k*x/u)/2)+(p+1)*(1-x+(w+(3-k)*(1-x)/w)/2)
            slack.append(CA*p+CB*(R*x+1-x)-bound/2)
    assert min(slack)>0
    return min(slack)

def rotate(v,K3,c):
    assert 0<=c<=v/2
    r=c*c/v
    return r,K3*r*CA,K3*r*CB,1-2*c/v

def row_check(v, v3, mh, P, S, cells, table, mu, nu, w, same, gain, eta, beta, glob, strategy, ml, rot):
    assert 0 <= eta and 0 <= beta and eta+beta <= 1
    alpha, b3, K3 = plant_constants(v, v3)
    r,da,db,qrot=rotate(v,K3,rot)
    k = F(1, 3)-alpha
    inv3 = binverse(3); inv2 = binverse(2)
    for i, j in cells:
        data = [table[(i+a, j+b)] for a, b in product(range(2), repeat=2)]
        # Budget of the two adaptive probabilities.  Bernstein degree (2,1).
        for b in range(2):
            for degree in range(3):
                due = 0
                for a in range(max(degree-1,0),min(degree,1)+1):
                    hp, lp = table[i+a,j+b][5:7]
                    q = P[i+degree-a]
                    due += (hp*(1-4*q)+lp*(1-q))/(2 if degree==1 else 1)
                assert due <= eta, "conditional spare budget"
        vals = []
        for a in range(4):
            x = F(a, 3); p = P[i]*(1-x)+P[i+1]*x
            line = []
            for b in range(3):
                y = F(b, 2); s = S[j]*(1-y)+S[j+1]*y
                co = ((1-x)*(1-y), (1-x)*y, x*(1-y), x*y)
                A, B, C, D, lam = [sum(c*d[kk] for c, d in zip(co, data)) for kk in range(5)]
                base = glob*(1-v/K3-(CA+CB)*r*s*(1-4*p))+(w-v)*s+3*v*same*s*p*p+gain*(beta*v*(1-mh)/4+eta*(v/4-k*mh))
                cross = 3*(A*(1-p)+B*(F(1, 4)-p)+C/4+D*(1-p*s))
                score = p*(base+cross+lam*(alpha-da*(1-4*p))*s-nu*(s-1)-F(1, 10**11))-mu*(1-16*p)
                line.append(score)
            vals.append(line)
        for ia, ib in product(range(4), range(3)):
            coef = sum(inv3[ia][a]*inv2[ib][b]*vals[a][b] for a, b in product(range(4), range(3)))
            if coef < 0:
                raise ArithmeticError(f"row {i, j} {ia, ib}: {float(coef)}")


def interval_for(tests, xmax):
    l = F(0); r = xmax
    for a, b in tests:
        if b > 0:
            l = max(l, -a/b)
        elif b < 0:
            r = min(r, -a/b)
        elif a < 0:
            return None
        if l > r:
            return None
    return l, r


def subtract(a, b):
    return tuple(x-y for x, y in zip(a, b))


def vertices(c1, c2, r, v, xmax, spread, e1=F(0), e2=F(0)):
    z = (F(0), F(0)); q = (F(1), F(-1)); a = (c1, -e1); b = (c2, -e2)
    ymax = [a, q]; zmax = [b, q]
    sums = []
    if spread:
        sums = [((1+r)*v*F(41, 40)+(1-r), -(1+r)*v*F(5, 8)-(1-r))]
    candidates = set(product([z, *ymax], [z, *zmax]))
    for g in sums:
        for u in [z, *ymax]:
            candidates.add((u, subtract(g, u)))
        for u in [z, *zmax]:
            candidates.add((subtract(g, u), u))
    for y, zv in sorted(candidates):
        tests = [y, zv, *(subtract(c, y) for c in ymax), *(subtract(c, zv) for c in zmax),
                 *(subtract(subtract(c, y), zv) for c in sums)]
        domain = interval_for(tests, xmax)
        if domain is not None:
            yield y, zv, domain


def pair_terms(m, n, v, v3, ml, mh, P, S, table, polys, gain, eta, glob, omega, strategy, extra, rot):
    """Return (stable, first, second, c1, c2, xmax, bounds) or None if the node pair is excluded."""
    U, V, Y, X = polys
    alpha, b3, K3 = plant_constants(v, v3)
    r,da,db,qrot=rotate(v,K3,rot)
    i, j = m; k, l = n
    pl, ul = P[max(0, i-1)], P[max(0, k-1)]
    sl, sh = S[max(0, j-1)], S[min(len(S)-1, j+1)]
    tl, th = S[max(0, l-1)], S[min(len(S)-1, l+1)]
    c1 = 1-3*alpha-alpha*tl/sh; c2 = 1-3*alpha-alpha*sl/th
    if min(c1, c2) < 0 or pl*sl+ul*tl+(1-pl-ul)*ml > 1:
        return None
    xmax = min(F(1), (1-4*pl)*(1-4*ul)/(16*pl*ul)) if pl and ul else F(1)
    p, s, u, t = P[i], S[j], P[k], S[l]
    a, b, c, d, la, hi, li = table[m]; e, g, h, jj, lb, hj, lj = table[n]
    stable = plus((s*u+t*p, U), (s*p+t*u, V), (-a-e-d*t-jj*s, one), (-b-g, xp))
    if extra:
        # GEN: planted term (4/3)(alpha-b)(1-x)(lambda_i s_j + lambda_j s_i), alpha >= b.
        cst = F(4, 3)*(alpha-b3)*(la*t+lb*s)
        stable = plus((1, stable), (cst, one), (-cst-F(4,3)*db*(la*t+lb*s), xp))
    # GEN: per-pivot coefficient (4/3)(b - K x) with b=(1-v3)/3, K=(1+2v3)/3.
    first = plus((s*u, Y), (s*p, X), (-c+F(4, 3)*b3*lb*s, one), (-qrot*(F(4, 3)*K3*lb+F(4, 3)*glob)*s, xp))
    second = plus((t*p, Y), (t*u, X), (-h+F(4, 3)*b3*la*t, one), (-qrot*(F(4, 3)*K3*la+F(4, 3)*glob)*t, xp))
    kcost = F(1,3)-alpha
    stable = plus((1,stable), (gain*kcost*(li*(mh-t)+lj*(mh-s))/3,one),
                  (4*gain*kcost*(hi*(mh-t)+hj*(mh-s))/3,xp))
    first = plus((1,first), (gain*s*lj/9,one), (4*gain*s*hj/9,xp))
    second = plus((1,second), (gain*t*li/9,one), (4*gain*t*hi/9,xp))
    return stable, first, second, c1, c2, xmax, (sl, sh, tl, th)


def active_nodes(cells):
    return sorted({(i+a, j+b) for i, j in cells for a, b in product(range(2), repeat=2)})


def pair_check(cells, v, v3, ml, mh, P, S, table, polys, gain, eta, spread, glob, eigen, omega, strategy, extra, rot):
    active = active_nodes(cells)
    counts = 0
    assert omega == 0
    for m, n in combinations_with_replacement(active, 2):
        out = pair_terms(m, n, v, v3, ml, mh, P, S, table, polys, gain, eta, glob, omega, strategy, extra, rot)
        if out is None:
            continue
        stable, first, second, c1, c2, xmax, (sl, sh, tl, th) = out
        e1 = c1**2/(c1+c2*th/sl) if eigen and c1 else F(0)
        e2 = c2**2/(c2+c1*sh/tl) if eigen and c2 else F(0)
        for point1, point2, domain in vertices(c1, c2, min(1, sl/th, tl/sh), v, xmax, spread, e1, e2):
            poly = plus((1, stable), (point1[0], first), (point1[1], variable_times(first)),
                        (point2[0], second), (point2[1], variable_times(second)))
            if not root_check(int_coeff(poly), *domain):
                raise ArithmeticError(f"pair {m, n} at {tuple(map(float, domain))}")
            counts += 1
    return counts


def band_cells(v, ml, P, S):
    cells = []
    for i, p in enumerate(P[:-1]):
        lo = (1-v)/(v*(3-4*p)); hi = (1+3*v)/(1-v+4*v*p)
        if p:
            hi = min(hi, ml+(1-ml)/p)
        cells.extend((i, j) for j in range(len(S)-1) if S[j] <= hi and S[j+1] >= lo)
    return cells


def verify(data, v3_certified):
    v3 = F(data.get("v3", "7/10"))
    assert v3 <= F(v3_certified), "table uses a qutrit visibility that is not certified"
    glob = F(data["global"]); assert glob >= 0
    v, ml, mh = map(F, [data['v'], data['ml'], data['mh']])
    plant_constants(v, v3)
    rot=F(data["rot"])
    angular_bound(v)
    assert 0 < v and 0 < ml <= mh <= 1
    R = 4/(1-v)-3
    P = list(map(F, data['P'])); S = list(map(F, data['S']))
    assert P[0] == 0 and P[-1] == F(1, 4) and S[0] <= ml and S[-1] >= R*mh
    assert all(a < b for seq in (P, S) for a, b in zip(seq, seq[1:]))
    scale = data['scale']; eta = F(data['eta']); beta = F(data['beta'])
    table = {tuple(n): tuple(F(z, scale) for z in row) for n, row in zip(data['nodes'], data['values'])}
    assert all(len(z)==7 and min(z[4:])>=0 for z in table.values())
    mu, nu = [F(a, scale) for a in data['moments']]
    assert mu <= 0
    cells = band_cells(v, ml, P, S)
    w, same, gain, polys = poly4(v)
    strategy = data.get("strategy", "previous")
    assert strategy == "adaptive"
    extra = bool(data.get("extra", False)); assert extra
    row_check(v, v3, mh, P, S, cells, table, mu, nu, w, same, gain, eta, beta, glob, strategy, ml, rot)
    k = pair_check(cells, v, v3, ml, mh, P, S, table, polys, gain, eta, data['spread'], glob,
                   data.get('eigen', False), F(data.get('omega', 0)), strategy, extra, rot)
    print('Exact ququart minimum-trace band v =', v, 'v3 =', v3, '[', ml, ',', mh, '] cells', len(cells),
          'pair polynomials', k, flush=True)
    return v, ml, mh


if __name__ == "__main__":
    import pathlib
    v3c = sys.argv[1]
    for file in sys.argv[2:]:
        verify(json.loads(pathlib.Path(file).read_text()), v3c)
