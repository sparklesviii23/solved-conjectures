"""Algebraic finite contacts and canonical repairs of decimal proposals."""

from fractions import Fraction as F
import re

from gibbs_interval import C, I, add, eye, inertia, normalize_costs, outer, scale, spectrum, sub, trace


BENCHMARKS = (
    "hesse_sic_iso",
    "hesse_sic_aniso_a0.5",
    "hesse_sic_aniso_a0.8",
    "hesse_sic_aniso_a1.0",
    "flagged_tet_exposing_vtet",
    "flagged_hesse_exposing",
    "doubly_flagged_tetrahedron_exposing",
    "two_orthogonal_tetrahedra_exposing",
)


def diagonal(dim, indices):
    indices = set(indices)
    return [[C(i == j and i in indices) for j in range(dim)] for i in range(dim)]


def embed(matrix, dim, indices):
    result = [[C() for _ in range(dim)] for _ in range(dim)]
    for i, p in enumerate(indices):
        for j, q in enumerate(indices):
            result[p][q] = matrix[i][j]
    return result


def normalized(c, A):
    weights = [I(x) for x in c]
    return weights, normalize_costs(weights, A)


def hesse_rays():
    roots = (C(1), C(F(-1, 2), I(3).sqrt()/2), C(F(-1, 2), -I(3).sqrt()/2))
    rays = []
    for zero in range(3):
        for root in roots:
            ray = [C(), C(1), -root]
            rays.append([ray[(j-zero) % 3] / I(2).sqrt() for j in range(3)])
    return rays


def hesse(alpha):
    P = [outer(ray) for ray in hesse_rays()]
    A = [add(scale(sub(eye(3), p), (1-alpha)/2), scale(diagonal(3, [i//3]), alpha))
         for i, p in enumerate(P)]
    return normalized([F(1, 3)]*9, A)


def dot(left, right):
    return sum(a.conj() * b for a, b in zip(left, right))


def flagged_hesse():
    rays = hesse_rays()
    P = [embed(outer(ray), 4, range(3)) for ray in rays]
    triplet = [rays[i] for i in (0, 1, 3)]
    gram = [[dot(a, b) for b in triplet] for a in triplet]
    e, m, h = [x.sqrt() for x in spectrum(gram, I(0), I(3))]
    v = (4 * ((h + m)/(3 - e))**2 - 1)/3
    b = F(-17, 25)
    c = (1-v)*(1+4*b+e)/4
    plane, flag = diagonal(4, range(3)), diagonal(4, [3])
    f, z = -(v*(b+e)+c), v*(1+b)+c
    assert min(v.lo, f.lo, z.lo) > 0
    return normalized([F(1,3)]*9+[1], [add(scale(sub(plane, p), v), scale(flag, f)) for p in P] + [scale(plane, z)])


SIGNS = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def tetra_projectors(dim, idx):
    a = 1 / I(3).sqrt()
    result = []
    for x, y, z in SIGNS:
        row = [[C(1+z*a), C(x*a, -y*a)], [C(x*a, y*a), C(1-z*a)]]
        result.append(embed(scale(row, F(1, 2)), dim, [idx, idx+1]))
    return result


def tetra_exposing(d, mode):
    P = tetra_projectors(d, 0)
    plane, flags = diagonal(d, [0, 1]), diagonal(d, range(2, d))
    x = 1 / I(3).sqrt()
    if d == 3:
        r3 = 1-I(8).sqrt()/3
        c = (1+x)/2
        D = c+1
        B = (2-(4+24*(D-1)*D).sqrt())/(12*(D-1))
        S = B+c
        g = 1+B+1/(6*B)
        q = g/(2*(S+1))
        v = 1-3*q
        f_b1 = ((3*q-r3)/v + (S*(1-4*q)-q)/v)/2
        f, z = v*f_b1, v*(S-f_b1)
        if mode == "anisotropic":
            f, z = I(F(1, 16)), I(1)
        if mode == "isotropic":
            f, z, v = I(F(1, 2)), I(F(1, 2)), I(F(1, 2))
    else:
        nflags = d-2
        h = (1-x*x).sqrt()
        k = 2*(d-1)-nflags*(1-x)
        ell = 2*k-2*nflags*h*h
        q = (ell-(ell*ell-4*k*k*x*x).sqrt())/(2*k*k)
        v = 1-d*q
        g = (1-x+h/(1-2*nflags*q).sqrt())/2
        b = F(-4, 5)
        c = q*(1+d*b+nflags*g)
        f, z = -(v*(b+g)+c), v*(1+b)+c
    assert min(v.lo, f.lo, z.lo) > 0
    return normalized([F(1,2)]*4+[1]*(d-2),
                      [add(scale(sub(plane, p), v), scale(flags, f)) for p in P] + [scale(plane, z)]*(d-2))


def double_tetra(a=None):
    if a is None:
        p = ((1+1/I(3).sqrt())/2).sqrt()
        q = (1-p*p).sqrt()
        c = (2*p*q+(4*p*p*q*q-(1+2*p*p)*(2*q*q-1)).sqrt())/(1+2*p*p)
        a = c/((1+2*p*p)*c-2*p*q)
    a = a if isinstance(a, I) else I(a)
    assert a.lo >= 0 and (1-a).lo >= 0
    costs = []
    for idx in (0, 2):
        plane = diagonal(4, [idx, idx+1])
        outside = sub(eye(4), plane)
        for p in tetra_projectors(4, idx):
            costs.append(add(scale(sub(plane, p), a), scale(outside, (1-a)/2)))
    return normalized([F(1,2)]*8, costs)


def rare(d, eps):
    p = (1-eps)/(2-eps)
    A = [diagonal(d, [1])]
    weights = [eps, (2-eps)/2, (2-eps)/2]+[1]*(d-2)
    u, v = I(p).sqrt(), I(1-p).sqrt()
    rest = [outer([C(u), C(sign*v)]+[C()]*(d-2)) for sign in (1, -1)]
    rest.extend(diagonal(d, [k]) for k in range(2, d))
    A.extend(scale(sub(eye(d), P), eps**2/(d-1)) for P in rest)
    return normalized(weights, A)


def real_tetra(alpha):
    matrices = []
    for s in SIGNS:
        (x, y, z) = coords = [a / I(3).sqrt() for a in s]
        P = outer([C(a) for a in coords])
        cross = [[C(), C(0,-z), C(0,y)], [C(0,z), C(), C(0,-x)], [C(0,-y), C(0,x), C()]]
        matrices.append(scale(add(sub(eye(3), P), scale(cross, alpha)), F(1,2)))
    return normalized([F(3,4)]*4, matrices)


def structured(name):
    if name == "hesse_sic_iso":
        return hesse(F(0))
    if name.startswith("hesse_sic_aniso_a"):
        return hesse(F(name.removeprefix("hesse_sic_aniso_a")))
    if name == "flagged_hesse_exposing":
        return flagged_hesse()
    if name == "flagged_tet_exposing_vtet":
        return tetra_exposing(3, "exposing")
    if name == "flagged_tet_iso":
        return tetra_exposing(3, "isotropic")
    if name == "flagged_tet_aniso_z1_f0625":
        return tetra_exposing(3, "anisotropic")
    if name == "doubly_flagged_tetrahedron_exposing":
        return tetra_exposing(4, "exposing")
    if name == "two_orthogonal_tetrahedra_exposing":
        return double_tetra()
    if name.startswith("double_tetrahedron_a"):
        return double_tetra(F(name.removeprefix("double_tetrahedron_a")))
    match = re.fullmatch(r"rare_d(\d)_eps(.+)", name)
    if match is not None:
        return rare(int(match[1]), F(match[2]))
    if name.startswith("rare_label_eps"):
        return rare(3, F(name.removeprefix("rare_label_eps")))
    if name == "complete_mub_d4":
        return complete_mub4()
    if name.startswith("real_tet_a"):
        return real_tetra(F(name.removeprefix("real_tet_a")))
    return None


def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def complete_mub4():
    Pauli = (
        eye(2),
        [[C(), C(1)], [C(1), C()]],
        [[C(), C(0,-1)], [C(0,1), C()]],
        [[C(1), C()], [C(), C(-1)]],
    )

    def tensor(a, b):
        return [[Pauli[a][i//2][j//2]*Pauli[b][i%2][j%2] for j in range(4)] for i in range(4)]

    costs = []
    for left, right in (((3,0),(0,3)), ((1,0),(0,1)), ((2,0),(0,2)), ((1,2),(2,3)), ((1,3),(2,1))):
        A, B = tensor(*left), tensor(*right)
        for sb in (-1,1):
            for sa in (-1,1):
                P = scale(matmul(add(eye(4),scale(A,sa)),add(eye(4),scale(B,sb))), F(1,4))
                costs.append(scale(sub(eye(4),P), F(1,3)))
    return normalized([F(1,5)]*20, costs)


def parse_proposals(lines):
    stream = iter(lines)
    for header in stream:
        name, _, ds, ns, _ = header.split()
        d, n = int(ds), int(ns)
        rows = [next(stream).split() for _ in range(n)]
        yield name, d, rows


def repaired(d, rows):
    """Exact contact defined by rational strings, modified Gram-Schmidt and PSD projection.

    The input matrices are symmetrized before the fixed 10^-12 diagonal lift.
    This repair defines a nearby exact tuple, with no reliance on approximate
    Parseval, numerical positivity or numerical null spaces in the input.
    """
    ws = [I(F(row[0])).sqrt() for row in rows]
    vectors = [[C(F(row[1+j]), F(row[1+d+j])) * w for j in range(d)] for row,w in zip(rows,ws)]
    frame = []
    for vec in zip(*vectors):
        for b in frame:
            coefficient = dot(b, vec)
            vec = [x - y*coefficient for x,y in zip(vec,b)]
        length = dot(vec, vec).re.sqrt()
        assert length.lo > 0
        frame.append([x/length for x in vec])
    weights, costs, sources = [], [], []
    for row, ray in zip(rows, zip(*frame)):
        c = dot(ray, ray).re
        assert c.lo > 0
        P = scale(outer(ray), 1/c)
        Q = sub(eye(d), P)
        raw = [[C(F(row[1+2*d+i*d+j]), F(row[1+2*d+d*d+i*d+j])) for j in range(d)] for i in range(d)]
        sources.append(raw)
        lifted = add(scale(add(raw, [[raw[j][i].conj() for j in range(d)] for i in range(d)]), F(1,2)),
                     scale(eye(d), F(1,10**12)))
        assert inertia(lifted, 0) == 0
        costs.append(matmul(matmul(Q, lifted), Q))
        weights.append(c)
    normalized_costs = normalize_costs(weights, costs)
    tol = I(F(1,10**8)).lo
    for w, row in zip(weights, rows):
        residual = w-F(row[0])
        assert max(-residual.lo,residual.hi) < tol
    for A,B in zip(normalized_costs, sources):
        for row in sub(A,B):
            assert all(max(-z.re.lo,z.re.hi,-z.im.lo,z.im.hi) < tol for z in row)
    return weights, normalized_costs
