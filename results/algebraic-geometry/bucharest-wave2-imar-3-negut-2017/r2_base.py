"""Round 2, part 2: the base identities Base(k) of answer_r2.md section 4.
  (S) shuffle side:  E_0 * E^(k-1) - E^(k-1) * E_0 = kappa_k * Delta * E^(k),  E^(k) := E_(0,...,0,1)
      (exact rational-function identity in z_1..z_k, symbolic q1, q2).
  (F) Fock side, all n: [e_0, e^(k-1)] - kappa_k Delta e^(k) = 0 on every K_T(Hilb^n), reduced to
      finitely many configuration types (Lemma 4.3): each type is a multiset of connected skew
      shapes; the identity is checked as a rational function of one free anchor per component.
  Also (J): the shift identities E_d - q E_{d+e_{j+1}-e_j} = E_(d_1..d_j) * E_(d_{j+1}..d_k).
Run: python -I r2_base.py [kmax]
"""
import sys, time, itertools, random
import sympy as sp

t0 = time.time()
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
q1, q2 = sp.symbols('q1 q2')
q = q1 * q2
Delta = (1 - q1) * (1 - q2)


def zeta(x):
    return (1 - x * q1) * (1 - x * q2) / ((1 - x) * (1 - x * q))


def gfun(x):
    return (1 - 1 / x) * (1 - q / x) / ((1 - q1 / x) * (1 - q2 / x))


# ---------------- shuffle side ----------------
def flag_c(d):
    """c(z_1..z_k) = z^d / prod (1 - z_{i+1} q / z_i)   (source (2.6))."""
    def c(zz):
        v = sp.Integer(1)
        for i, di in enumerate(d):
            v *= zz[i] ** di
        for i in range(len(d) - 1):
            v /= (1 - zz[i + 1] * q / zz[i])
        return v
    return c


def sym(c, zz):
    k = len(zz)
    tot = 0
    for p in itertools.permutations(range(k)):
        w = [zz[i] for i in p]
        v = c(w)
        for i in range(k):
            for j in range(i + 1, k):
                v *= zeta(w[i] / w[j])
        tot += v
    return tot


def concat(c1, k1, c2):
    """shuffle product R1 * R2 at the level of c: c1(z_1..z_k1) c2(z_{k1+1}..)."""
    return lambda zz: c1(zz[:k1]) * c2(zz[k1:])


def is_zero_sym(expr, zz, npts=0):
    if npts:
        for _ in range(npts):
            sub = {s: sp.Rational(random.randint(2, 40), random.randint(2, 40)) * random.choice([1, -1])
                   for s in list(zz) + [q1, q2]}
            if sp.nsimplify(expr.subs(sub)) != 0:
                return False
        return True
    return sp.cancel(sp.together(expr)) == 0


random.seed(1)
print("== (J) shift identities E_d - q E_{d+e_{j+1}-e_j} = E' * E'' (symbolic) ==")
for k in range(2, min(KMAX, 3) + 1):
    zz = sp.symbols('z1:%d' % (k + 1))
    for d in [tuple(random.randint(-1, 2) for _ in range(k)) for _ in range(2)]:
        for j in range(1, k):
            dp = list(d); dp[j] += 1; dp[j - 1] -= 1
            lhs = sym(flag_c(d), zz) - q * sym(flag_c(tuple(dp)), zz)
            rhs = sym(concat(flag_c(d[:j]), j, flag_c(d[j:])), zz)
            print("k=%d d=%s j=%d:" % (k, d, j), is_zero_sym(lhs - rhs, zz))

print("== (S) [E_0, E^(k-1)] = kappa_k Delta E^(k) ==")
KAPPA = {}
for k in range(2, KMAX + 1):
    zz = sp.symbols('z1:%d' % (k + 1))
    Ekm1 = flag_c((0,) * (k - 2) + (1,))
    E0 = flag_c((0,))
    comm = lambda w: concat(E0, 1, Ekm1)(w) - concat(Ekm1, k - 1, E0)(w)
    Ek = flag_c((0,) * (k - 1) + (1,))
    # find kappa at a random point, then check identically
    sub = {s: sp.Rational(random.randint(2, 30), random.randint(31, 60)) for s in list(zz) + [q1, q2]}
    a = sp.nsimplify(sym(comm, zz).subs(sub))
    b = sp.nsimplify((Delta * sym(Ek, zz)).subs(sub))
    kap_num = a / b
    # guess kappa as a Laurent monomial-free constant: test kappa = 1 first
    kap = sp.Integer(1) if kap_num == 1 else None
    if kap is None:
        # solve kappa as a rational function of q1,q2 from two more points is not needed if 1
        kap = sp.nsimplify(kap_num)
    KAPPA[k] = kap
    expr = sym(comm, zz) - kap * Delta * sym(Ek, zz)
    if k <= 4:
        res = is_zero_sym(expr, zz)
        how = "symbolic"
    else:
        res = is_zero_sym(expr, zz, npts=8)
        how = "8 random rational points (check only)"
    print("k=%d: kappa=%s, identity %s: %s   (%.0fs)" % (k, kap, how, res, time.time() - t0))


# ---------------- Fock side: configuration types ----------------
def skew_shapes(size, box=6):
    """connected skew shapes of the given size, up to translation."""
    def parts_in_box(nmax):
        def rec(i, prev, n):
            if i == box:
                yield ()
                return
            for r in range(min(prev, nmax), -1, -1):
                for rest in rec(i + 1, r, nmax):
                    yield (r,) + rest
        return rec(0, box, box)
    allp = list(parts_in_box(box))
    shapes = set()
    cellsets = {p: set((i, j) for i, r in enumerate(p) for j in range(r)) for p in allp}
    for nu in allp:
        cn = cellsets[nu]
        if len(cn) < size:
            continue
        for lam in allp:
            cl = cellsets[lam]
            if len(cn) - len(cl) != size or not cl <= cn:
                continue
            S = cn - cl
            # connectivity
            S0 = [min(S)]
            seen = {S0[0]}
            while S0:
                (i, j) = S0.pop()
                for nb in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if nb in S and nb not in seen:
                        seen.add(nb); S0.append(nb)
            if len(seen) != size:
                continue
            mi = min(i for i, j in S); mj = min(j for i, j in S)
            shapes.add(tuple(sorted((i - mi, j - mj) for i, j in S)))
    return sorted(shapes)


def configurations(k, shapes_by_size):
    """multisets of connected skew shapes of total size k."""
    def size_parts(n, maxp):
        if n == 0:
            yield ()
            return
        for p in range(min(n, maxp), 0, -1):
            for rest in size_parts(n - p, p):
                yield (p,) + rest
    out = []
    for sp_ in size_parts(k, k):
        lists = [shapes_by_size[s] for s in sp_]
        for combo in itertools.product(*lists):
            key = tuple(sorted(zip(sp_, combo)))
            if key not in [tuple(sorted(zip(sp_, c))) for c in []]:
                out.append(combo)
    # remove duplicates (same multiset)
    uniq = []
    seen = set()
    for c in out:
        key = tuple(sorted(c))
        if key not in seen:
            seen.add(key); uniq.append(c)
    return uniq


def config_value(cy, comps):
    """Phi = sum over linear extensions T of cy(y_T) prod_{incomparable x <_T y} g(y/x)."""
    us = sp.symbols('u1:%d' % (len(comps) + 1))
    boxes = []   # (comp index, (i, j), weight)
    for ci, comp in enumerate(comps):
        for (i, j) in comp:
            boxes.append((ci, (i, j), us[ci] * q1 ** j * q2 ** i))
    k = len(boxes)

    def leq(a, b):
        return a[0] == b[0] and a[1][0] <= b[1][0] and a[1][1] <= b[1][1]

    tot = 0
    for p in itertools.permutations(range(k)):
        bad = False
        for x in range(k):
            for y in range(x + 1, k):
                if leq(boxes[p[y]], boxes[p[x]]):
                    bad = True; break
            if bad:
                break
        if bad:
            continue
        ys = [boxes[i][2] for i in p]
        v = cy(ys)
        for x in range(k):
            for y in range(x + 1, k):
                bx, by = boxes[p[x]], boxes[p[y]]
                if not leq(bx, by) and not leq(by, bx):
                    v *= gfun(by[2] / bx[2])
        tot += v
    return sp.cancel(sp.together(tot)) == 0


def y_from_z(cz):
    """convert a shuffle-variable function c(z_1..z_k) (z_k first added) to y-order."""
    return lambda ys: cz(list(reversed(ys)))


print("== (F) Fock side Base(k): all configuration types ==")
shapes_by_size = {s: skew_shapes(s) for s in range(1, KMAX + 1)}
print("connected skew shapes by size:", {s: len(v) for s, v in shapes_by_size.items()})
for k in range(2, KMAX + 1):
    kap = KAPPA[k]
    Ekm1 = flag_c((0,) * (k - 2) + (1,))
    E0 = flag_c((0,))
    Ek = flag_c((0,) * (k - 1) + (1,))
    Dz = lambda w, Ekm1=Ekm1, E0=E0, Ek=Ek, k=k, kap=kap: (concat(E0, 1, Ekm1)(w) - concat(Ekm1, k - 1, E0)(w)
                                                             - kap * Delta * Ek(w))
    Dy = y_from_z(Dz)
    confs = configurations(k, shapes_by_size)
    fails = [c for c in confs if not config_value(Dy, c)]
    print("k=%d: %d configuration types, failing: %d   (%.0fs)" % (k, len(confs), len(fails), time.time() - t0))
    for c in fails[:3]:
        print("   fail:", c)
print("elapsed %.1fs" % (time.time() - t0))
