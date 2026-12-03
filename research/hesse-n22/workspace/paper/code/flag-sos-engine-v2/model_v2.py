"""Exact affine moment models for normalized dimension-three contact tuples."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations
from math import comb, isqrt

CORE_STAGES = ("base", "7a", "7b", "8", "boxes", "cubic", "full")
STAGES = (*CORE_STAGES, "combined-base", "combined-geometry", "combined-full",
          "combined-tight-geometry", "combined-tight", "combined-phase", "combined-sym3",
          "combined-star", "combined-final", "combined-residual", "combined-product",
          "combined-polar-identity", "combined-exact-polar-traces", "combined-conditional-volume",
          "combined-overlap-closure", "combined-saturated-basis")


def token(kind, *labels):
    if kind in ("x", "z", "b", "im"):
        labels = sorted(labels)
    if kind in ("bppa", "bpaa", "cim", "dim"):
        labels = (*sorted(labels[:2]), labels[2])
    if kind in ("pu", "pr", "pc"):
        labels = (labels[0], *sorted(labels[1:]))
    if kind == "baaa":
        labels = sorted(labels)
    return (kind, *labels)


class Poly(dict):
    def __add__(self, other):
        answer = self.copy()
        for monomial, value in polynomial(other).items():
            answer[monomial] = answer.get(monomial, 0) + value
        return Poly({monomial: value for monomial, value in answer.items() if value})

    __radd__ = __add__

    def __neg__(self):
        return Poly({monomial: -value for monomial, value in self.items()})

    def __sub__(self, other):
        return self + -polynomial(other)

    def __rsub__(self, other):
        return polynomial(other) + -self

    def __mul__(self, other):
        answer = {}
        for left, a in self.items():
            for right, b in polynomial(other).items():
                monomial = tuple(sorted(left + right))
                answer[monomial] = answer.get(monomial, 0) + a * b
        return Poly({monomial: value for monomial, value in answer.items() if value})

    __rmul__ = __mul__

    def __pow__(self, exponent):
        assert isinstance(exponent, int) and exponent >= 0
        answer = polynomial(1)
        for _ in range(exponent):
            answer = answer * self
        return answer


def polynomial(value):
    return value if isinstance(value, Poly) else Poly({(): F(value)}) if value else Poly()


def atom(kind, *labels):
    return Poly({(token(kind, *labels),): F(1)})


@lru_cache(None)
def canonical(monomial):
    labels = sorted({i for atom_ in monomial for i in atom_[1:]})
    return min(
        tuple(sorted(token(kind, *(rename[i] for i in inds)) for kind, *inds in monomial))
        for perm in permutations(range(len(labels)))
        for rename in [dict(zip(labels, perm))]
    )


def moment_name(monomial):
    return "*".join(kind + "".join(str(i) for i in inds) for kind, *inds in monomial)


def add_affines(*affines):
    result = {}
    for affine in affines:
        for name, coeff in affine.items():
            result[name] = result.get(name, 0) + coeff
    return {name: value for name, value in result.items() if value}


def scale_affine(scalar, affine):
    return {name: scalar * value for name, value in affine.items() if scalar * value}


def coefficient_product(a, b):
    product = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            product[i+j] += x*y
    return product


def residual_coefficients():
    p = list(map(F, ("2.595681","-2.434773",".756177")))
    defect = [F(1)]+[-coeff for coeff in coefficient_product(p,p)]
    return coefficient_product(defect,defect)


@lru_cache(None)
def polar_residual_cap():
    """Certify lambda*(3-lambda)^2/4*(1-lambda*p(lambda)^2)^2 <= 7/4."""
    residual = coefficient_product([F(0),F(9,4),F(-3,2),F(1,4)], residual_coefficients())
    degree = len(residual)-1
    cap = F(7,4)
    width = F(3,128)
    for cell in range(128):
        start = cell*width
        power = [width**k*sum(residual[i]*comb(i,k)*start**(i-k)
                             for i in range(k,degree+1)) for k in range(degree+1)]
        for j in range(degree+1):
            bernstein = sum(power[k]*F(comb(j,k),comb(degree,k)) for k in range(j+1))
            if bernstein > cap:
                raise ValueError("spectral residual cap failed exact Bernstein check")
    return cap


def build_model(v, stage):
    """Return exact bounds, equality rows, PSD blocks, and tuple-check metadata."""
    v = F(v)
    combined = stage.startswith("combined-")
    geometry_only = stage.endswith("geometry")
    saturated_basis = stage == "combined-saturated-basis"
    overlap_closure = saturated_basis or stage == "combined-overlap-closure"
    conditional_volume = overlap_closure or stage == "combined-conditional-volume"
    exact_polar_traces = conditional_volume or stage == "combined-exact-polar-traces"
    polar_identity = exact_polar_traces or stage == "combined-polar-identity"
    product_closure = polar_identity or stage == "combined-product"
    residual = product_closure or stage == "combined-residual"
    final = residual or stage == "combined-final"
    star = final or stage == "combined-star"
    sym3 = star or stage == "combined-sym3"
    phase = sym3 or stage == "combined-phase"
    tight = phase or stage.startswith("combined-tight")
    active = CORE_STAGES.index("full" if geometry_only or tight else stage.removeprefix("combined-"))
    if F(0) >= v or v >= F(1):
        raise ValueError("trial visibility must be between zero and one")
    t = (1 - v) / 3
    R = 1 / t - 2
    L = 1 - 2 * t
    one = polynomial(1)
    p, P = (atom("p", i) for i in range(2))
    s, S, T = (atom("s", i) for i in range(3))
    q, Q = (atom("q", i) for i in range(2))
    x, y, z = (atom("x", i, j) for i, j in ((0, 1), (0, 2), (1, 2)))
    a, b, ak, bk = (atom("a", i, j) for i, j in ((0, 1), (1, 0), (0, 2), (1, 2)))
    aa, ab = (atom("a", i, j) for i, j in ((2, 0), (2, 1)))
    overlap = atom("z", 0, 1)
    aq = atom("e", 0, 1)
    a_ = atom("bppa", 0, 1, 2)
    b_ = atom("b", 0, 1, 2)
    cc = atom("bpaa", 0, 1, 2)
    d_ = atom("baaa", 0, 1, 2)
    det = 1-x-y-z+2*b_

    bounds, monomials, equality, blocks, failure = {}, {}, {}, {}, set()
    known_equalities, known_blocks = set(), set()

    def avg(poly):
        answer = {}
        for monomial, coeff in polynomial(poly).items():
            if not monomial:
                answer = add_affines(answer, {"const": coeff})
                continue
            monomial = canonical(monomial)
            name = moment_name(monomial)
            if name not in bounds:
                # 0 <= p <= 1/3, 0 <= x <= 1. Every occurrence of a cost
                # contributes a factor of its trace (twice for purity and A^2).
                powers = {}
                bound = F(1)
                if not all(kind in ("p", "x", "b", "im") for kind, *_ in monomial):
                    for kind, *inds in monomial:
                        cost = {"g": inds, "s": inds, "q": inds * 2, "a": inds[1:], "e": inds[1:] * 2,
                                "z": inds, "bppa": inds[2:], "bpaa": inds[:2], "baaa": inds,
                                "pu": inds[:1], "pc": inds[:1]}
                        for i in cost.get(kind, ()):
                            powers[i] = powers.get(i, 0) + 1
                for kind, *_ in monomial:
                    if kind == "p":
                        bound /= 3
                    elif kind == "pu":
                        bound *= 7
                    elif kind == "pr":
                        bound *= 401
                    elif kind.startswith("sym"):
                        bound *= 3
                # Independent labels, E[s_i] = 1, and s_i <= R under failure.
                bound *= R ** sum(max(0, exponent - 1) for exponent in powers.values())
                bounds[name] = bound
                monomials[name] = monomial
            answer = add_affines(answer, {name: coeff})
        return answer

    def eq(name, expr):
        expression = avg(expr)
        key = tuple(sorted(expression.items()))
        if expression and key not in known_equalities:
            equality[name] = expression
            known_equalities.add(key)
            known_equalities.add(tuple((n, -c) for n, c in key))

    def psd(name, matrix, failed=False):
        mat = [[avg(e) for e in row] for row in matrix]
        key = tuple(tuple(tuple(sorted(e.items())) for e in row) for row in mat)
        if key in known_blocks:
            return
        if not any(e for row in mat for e in row):
            return
        known_blocks.add(key)
        blocks[name] = mat
        if failed:
            failure.add(name)

    def gap(name, expr, failed=False):
        psd(name, [[expr]], failed)

    def localize(name, g, basis, failed=False):
        psd(name, [[g * f * h for h in basis] for f in basis], failed)

    def matrix_localize(name, mat, weight, failed=False):
        psd(name, [[weight * entry for entry in row] for row in mat], failed)

    def leaf_contractions(monomial):
        occurrences = {}
        for _, *indices in monomial:
            for index in set(indices):
                occurrences[index] = occurrences.get(index, 0)+1
        for k0, (kind, *indices) in enumerate(monomial):
            product = Poly({monomial[:k0]+monomial[k0+1:]: F(1)})
            for index in indices:
                if occurrences[index] != 1:
                    continue
                if kind == "s":
                    contraction = one
                elif kind == "x":
                    contraction = F(1,3)*one
                elif kind in ("a","e") and indices[0] == index:
                    contraction = F(1,3)*atom("s" if kind == "a" else "q", indices[1])
                elif kind == "b":
                    contraction = F(1,3)*atom("x", *(i for i in indices if i != index))
                elif kind == "bppa" and indices[2] != index:
                    contraction = F(1,3)*atom("a",
                        next(i for i in indices[:2] if i != index), indices[2])
                elif kind == "bpaa" and indices[2] == index:
                    contraction = F(1,3)*atom("z", *indices[:2])
                else:
                    continue
                yield k0, index, product*contraction

    eq("mean-trace", s - 1)
    eq("independent-trace", s * S - 1)
    for i, f in enumerate((one, p, s, s**2, q, p*s, p**2)):
        eq("parseval-x-" + str(i), f * (x - F(1, 3)))
        eq("parseval-a-" + str(i), f * (b - F(1, 3)*s))
        eq("independent-" + str(i), f * (S - 1))
    eq("parseval-A-squared", aq - F(1, 3)*Q)
    gap("support-size", p - F(1, 9))
    gap("independent-weight-floor", p*P - p*F(1, 9))
    eq("independent-squared-weight-positive", p*p*b-F(1,3)*p*p*s)
    localize("weight-cost-moment", s, [one,p])
    gap("weight-cost-positive", p*s)
    gap("weight-cost-square-positive", p*p*s)
    gap("weight-cost-upper", (F(1,3)-p)*s)
    gap("weight-cost-square-upper", p*(F(1,3)-p)*s)
    gap("weight-cost-square-parseval-positive", p*p*b)
    gap("trace-weight-lower", p*s-p*((1-v)/(2*v)), True)
    # Cauchy over the nine labels followed by the secant of sqrt on [min s,max s].
    root_ceiling = F(isqrt(R.numerator*10**8//R.denominator)+1, 10**4)
    gap("trace-weight-ratio-floor", p*s-4*root_ceiling/(9*(1+root_ceiling)**2), True)
    gap("frame-second-below-first", x-x*x)
    gap("frame-third-below-second", x*x-x**3)

    localize("one-body", one, [one, p, s, q])
    localize("pair", one, [one, x, a+b, a-b, s+S, s-S, q+Q, q-Q])
    localize("pair-weights", one, [one, p, P, s, S, p*s, P*S])
    for i, g in enumerate((p, F(1, 3)-p, s, q, q-F(1, 2)*s*s, s*s-q)):
        gap("one-geometry-" + str(i), g)
    for i, g in enumerate((x, 1-x, a, S*(1-x)-a, overlap, s*S-overlap,
                           S*a-aq, aq-a*a, x*(1-x))):
        gap("pair-geometry-" + str(i), g)
    # Contact, dimensions, and binary failure constraints.
    h, k = L*S-t*s, L*s-t*S
    spread = [[v*(s+S)*(1-x), a+b], [a+b, v*(s+S)]]
    binary_frob = v*v*(2*s*S+F(2, 3)*(s-S)**2) - (q+Q-2*overlap-F(1, 3)*(s-S)**2)
    gap("binary-trace-ratio", h, True)
    gap("binary-Rayleigh", h-a, True)
    psd("binary-spread", spread, True)
    gap("binary-frobenius", binary_frob, True)
    purity = h*k+(h-k)*a-aq
    gap("binary-purity", purity, True)
    gap("binary-trace-variance", F(1)+(R-1)**2/(4*R)-s*s, True)
    # Off-diagonal Parseval mass and independent-label rank-one weight.
    gap("frame-2copy", x*x-F(1, 6))
    gap("frame-2copy-diagonal", x*x-p)
    gap("frame-3copy-diagonal", x**3-p)
    gap("frame-3copy-contraction", 3*x**3-F(27, 7)*x*x+F(12, 35))
    # The planted two-dimensional simulator plus classical remainder.
    w = F(81649658, 100000000)
    ell = (1-w)/2
    K = w+ell

    def pivot(r, anti):
        sr = s**r
        if anti:
            return -t*sr*s+F(3, 2)*sr*(((ell-t)+(K-t)*x)*S-ell*(1+x)*a)
        return (3*ell-3*t)*sr-t*sr*s+3*sr*(K*x*a+(t-ell)*x*S-ell*a)

    gap("planted-uniform", pivot(0, False), True)
    for i, r in enumerate((F(7,8), F(5,6), F(4,5), F(3,4))):
        # Rational tangent of x/sqrt(1-x) at x=1-r^2, deleting diagonal labels.
        tangent_slope = (1+r*r)/(2*r**3)
        tangent_intercept = -(1-r*r)**2/(2*r**3)
        gap("binary-spread-tangent-" + str(i),
            v*(F(1,3)-s*p)-tangent_slope*x*a-tangent_intercept*a, True)

    if active >= STAGES.index("7a") and not geometry_only:
        w3, u, m, j, h0 = F(74377460209,112500000000), F(".0004"), F(".0189"), F(".09"), F(31235866817,225000000000)
        gap("7a-fixed-gram-recovery", v-w3-v*(3*u*p+3*(h0-m-j-u)*s*p*p+3*(m+j/3)*s*p), True)

    if active >= STAGES.index("7b"):
        # On an ordered triple L = P0+P1+P2 and p(z) is the rational
        # quadratic in SOLVER.md. pu and pr are the matrix-polynomial
        # contractions Tr(A0 p(L) P0 p(L)) and
        # 1+Tr(P0 (L p(L)^4-2 p(L)^2)).
        pu, pr = (atom(kind, 0, 1, 2) for kind in ("pu", "pr"))
        eq("7b-volume-mass", det-F(2,9))
        eq("7b-volume-trace", det*s-F(2,9)*s)
        gap("7b-volume-approximation", det*pu)
        gap("7b-volume-residual", det*s*pr)
        # Orthogonality of A0 and P0 permits subtracting a scalar from p(L).
        # p([0,3]) lies inside [0,3]. Hence pu <= (3/2)^2*s.
        gap("7b-volume-direction-bound", det*(F(9,4)*s-pu))
        gap("7b-volume-residual-bound", det*s*(401-pr))
        # Ordered draw factor 27/6, times three symmetric column costs.
        gap("7b-volume-polar-failure", F(27,2)*det*(F(51,50)*pu+51*s*pr)-(1-v), True)

    if active >= STAGES.index("8"):
        for r in (1, 2):
            gap("8-cost-biased-" + str(r), pivot(r, False), True)
        for r in (0, 1, 2):
            gap("8-anti-ray-" + str(r), pivot(r, True), True)
        for i, weight in enumerate((one, P, S, Q)):
            eq("8-parseval-purity-" + str(i), weight*(aq-Q*F(1, 3)))
            gap("8-purity-local-" + str(i), weight*purity, True)

    if active >= STAGES.index("boxes"):
        lo = (1-v)/(2*v)
        uni = [one, p, s, q]
        pair = [one, x, a+b, a-b, s+S, s-S, q+Q, q-Q]
        for i, g in enumerate((p, F(1, 3)-p, s, s-lo, R-s, (s-lo)*(R-s),
                               q-F(1, 2)*s*s, s*s-q)):
            localize("box-single-" + str(i), g, uni, i in (3, 4, 5))
        for i, g in enumerate((x, 1-x, a, S*(1-x)-a, (R*s-S)*(R*S-s), h-a)):
            # The full pair basis is used for the two ray-overlap weights.
            localize("box-pair-" + str(i), g, pair if i < 2 else pair[:6], i >= 4)
        for i, g in enumerate((x, 1-x, a, S*(1-x)-a)):
            for j, weight in enumerate((one, p, s, q, x, 1-x)):
                gap("pair-local-%d-%d" % (i,j), g*weight)
        for i, weight in enumerate((x, 1-x, a+b, s+S, q+Q, h-a,
                                    x*x, (1-x)**2, (a+b)**2, (s+S)**2, (q+Q)**2, (h-a)**2)):
            matrix_localize("binary-spread-local-" + str(i), spread, weight, True)
            gap("binary-frobenius-local-" + str(i), binary_frob*weight, True)

    if active >= STAGES.index("cubic"):
        # Cyclic real three-factor traces. The independent P_k contracts to I/3.
        for i, f in enumerate((one, x, a, a+b, s, s+S, p, p+P, q, q+Q, x*x)):
            eq("bargmann-contract-" + str(i), f*(b_-F(1,3)*x))
        for i, f in enumerate((one, y, ak, s, T, p, y*y)):
            eq("ppa-contract-" + str(i), f*(a_-F(1,3)*ak))
        eq("paa-contract", cc-F(1,3)*overlap)
        # These blocks are Gram matrices of actual rays and cost vectors.
        psd("ray-gram-squared-overlap", [[one,x,y],[x,one,z],[y,z,one]])
        real_gram = [[x,b_],[b_,y*z]]
        psd("bargmann-magnitude", real_gram)
        gap("ray-determinant", det)
        triple = [one, x, y, z, b_, s+S+T, a_, a+b+ak+bk+aa+ab]
        localize("ray-determinant-local", det, triple)
        # Gram over A_2-weighted projected rays: |Tr(P0 P1 A2)|^2 <= x a02 a12.
        psd("cost-triple-cauchy", [[x*ak, a_], [a_, bk]])
        switched = (1-x)*(T-t*(s+S+T))-ak-bk+2*a_+x*a
        for i, f in enumerate((one, x, 1-x, s, S, T, p, P, y, z, ak, bk, x*x, (1-x)**2)):
            gap("8-switched-column-" + str(i), f*switched, True)
        # The three costs give a Hilbert–Schmidt Gram matrix after weighting by A_0.
        c_ = atom("bpaa", 0, 1, 2)
        psd("aaa-cauchy", [[atom("s", 0)*atom("q", 1),d_],
                           [d_,atom("s", 0)*atom("q", 2)]])
        gap("paa-cauchy-plus", 2*s*S+2*c_)
        gap("paa-cauchy-minus", 2*s*S-2*c_)
    if active >= STAGES.index("full"):
        # Real part of entrywise Gram products remains positive semidefinite.
        psd("third-copy-hs", [[one,x**3,y**3],[x**3,one,z**3],[y**3,z**3,one]])
        gap("frame-3copy-welch", x**3-F(1,10))
        # Products of pointwise nonnegative pair polynomials provide RLT cuts.
        generators = (p, P, F(1,3)-p, F(1,3)-P, s, S, q, Q, x, 1-x,
                      a, b, S*(1-x)-a, s*(1-x)-b, overlap,
                      (1-v)/(2*v), h-a, k-b, (R*s-S), (R*S-s))
        for i, g in enumerate(generators):
            if i == 15:  # The trace lower bound is used as a polynomial below.
                g = s-g
            for j in range(i, len(generators)):
                f = generators[j] if j != 15 else s-generators[j]
                gap("rlt-pair-%d-%d" % (i,j), g*f, i >= 15 or j >= 15)
        for name, monomial in list(monomials.items()):
            if all(kind in ("p", "s", "q", "a", "e", "x", "z", "pu", "pr")
                   for kind, *_ in monomial):
                gap("moment-positive-" + name, Poly({monomial: F(1)}))
        # Completed cost-biased auxiliary POVM, using trace normalization.
        complement_cost = S-a
        overlap_jk = atom("z", 1, 2)
        cross_jk = atom("bpaa", 1, 2, 0)
        for r in (0, 1, 2):
            sr = s**r
            pair = ((K*complement_cost-t*S)*(complement_cost+1)
                    - w*(Q-2*aq+a*a+complement_cost))
            triple = ((K*complement_cost-t*S)*ak
                      + w*(overlap_jk-2*cross_jk+a*ak))
            gap("8-completed-cost-auxiliary-" + str(r), sr*(-t*s+pair+triple), True)

    if combined:
        from legacy_model import build_exact_model

        g, G = (atom("g", i) for i in range(2))
        vn, ve, vb, _, _ = build_exact_model(v, F(757, 1000))
        aliases = {
            "m_1": one, "m_s": s, "m_q": g, "m_s2": s*s, "m_sq": s*g,
            "m_q2": g*g, "m_s3": s**3, "m_s2q": s*s*g, "m_sq2": s*g*g,
            "m_q3": g**3, "d_1": p, "d_s": p*s, "d_q": p*g,
            "d_s2": p*s*s, "d_sq": p*s*g, "d_q2": p*g*g, "d_t2": p*q*q,
            "m_u2": a*ak, "m_uz": a*y*T, "m_z2": x*y*S*T,
            "m_uy": a*atom("z", 0, 2), "m_zy": x*S*atom("z", 0, 2),
            "m_y2": overlap*atom("z", 0, 2), "m_sy": s*overlap, "m_yq": g*overlap,
        }
        paired = {
            "": (one, one), "s": (s,s), "q": (g,g), "a": (a,polynomial(0)),
            "s2": (s*s,s*s), "sisj": (s*S,s*s), "sq": (s*g,s*g), "siqj": (s*G,s*g),
            "q2": (g*g,g*g), "qiqj": (g*G,g*g), "siaj": (s*a,polynomial(0)),
            "sjaj": (S*a,polynomial(0)), "qiaj": (g*a,polynomial(0)),
            "qjaj": (G*a,polynomial(0)), "a2": (a*a,polynomial(0)),
            "aiaj": (a*b,polynomial(0)), "w": (overlap,q), "sw": (s*overlap,s*q),
            "qw": (g*overlap,g*q), "aw": (a*overlap,polynomial(0)),
            "w2": (overlap*overlap,q*q),
        }
        for degree in range(5):
            prefix = ("","x","x2","x3","x4")[degree]
            for suffix, (off, diagonal) in paired.items():
                aliases["o_"+(prefix+suffix or "1")] = x**degree*off-p*diagonal
        if missing := set(vn)-aliases.keys():
            raise ValueError("Unhandled inherited v1 variables: "+", ".join(sorted(missing)))

        def legacy_expr(expr):
            return sum((coefficient*aliases[name] for name, coefficient in expr.items()), polynomial(0))

        eq("legacy-anisotropy-squared", g*g-(2*q-s*s))
        eq("legacy-anisotropy-squared-diagonal", p*(g*g-(2*q-s*s)))
        for name, expr, right in ve:
            eq("legacy-"+name, legacy_expr(expr)-right)
        for name, (size, matrix) in vb.items():
            failed = name.startswith(("C1","C2","C3","C4","C5","C6","op_", "L1_s_ge_", "L1_s_le_"))
            psd("legacy-"+name, [[legacy_expr(entry) for entry in row] for row in matrix], failed)
        if active >= STAGES.index("full"):
            # Exact determinant-weighted polar cost, represented by the
            # adjugate of the positive square root of L.
            pc = atom("pc", 0, 1, 2)
            gap("7b-exact-polar-positive", pc)
            gap("7b-exact-polar-spectral-bound", det*(s+g)*F(1,2)-pc)
            gap("7b-exact-polar-polynomial-envelope", det*(F(51,50)*pu+51*s*pr)-pc)
            gap("7b-exact-polar-failure", F(27,2)*pc-(1-v), True)
            # Evaluate the binary shift on P_i for off-diagonal i, then use
            # Parseval to eliminate the partner draw.
            for j, weight in enumerate((one,p,s,q,g)):
                gap("binary-upper-trace-local-" + str(j), weight*((2-3*p)*v*s-(1-v)), True)
            if v <= F(".793129"):
                cap = (1-F(3,10**17))/3
                localize("failure-near-sharp-exclusion", cap-p, [one,p,s,g], True)


    if tight:
        # Cayley-Hamilton for the three-column Gram matrix G. For column 0,
        # M_k = (G^k)[0,0] = Tr(P_0 L^(k-1)) for k >= 1.
        pair_sum = x+y+z
        m2 = 1+x+y
        m3 = 1+3*(x+y)+2*b_
        m4 = 3*m3-(3-pair_sum)*m2+det
        m5 = 3*m4-(3-pair_sum)*m3+det*m2
        p1, p2 = F("-2.434773"), F(".756177")
        variance = p1*p1*m3+2*p1*p2*m4+p2*p2*m5-(p1*m2+p2*m3)**2
        gap("7b-trace-variance-upper", det*((s+g)*F(1,2)*variance-pu))
        # Divide 1-x p(x)^2 by x^3-3x^2+9x/4-3/8. The quotient abs is at
        # most 14 and remainder abs at most 1/100000 on [0,3].
        residual_bound = F(3,10**10)+3*14**2*(9*(pair_sum-F(3,4))**2+(det-F(3,8))**2)
        gap("7b-trace-residual-upper", det*s*(residual_bound-pr))
        gap("7b-polar-total-upper", F(2,9)-pc)
        gap("7b-approx-total-upper", F(9,4)-pu)
        body = [one,p,s,q,g]
        psd("support-nine-local", [[polynomial(9),*body]]+
            [[f,*[p*f*h for h in body]] for f in body])
        if phase:
            # Phase-gauged anchor Gram of psi_0, conjugate(G_01)psi_1,
            # conjugate(G_02)psi_2. Complex conjugation fills in the sign
            # when the imaginary Bargmann invariant is negative.
            im = atom("im", 0, 1, 2)
            real = [[one,x,y],[x,x,b_],[y,b_,y]]
            imag = [[0,0,0],[0,0,im],[0,-im,0]]
            psd("ray-bargmann-hermitian", [
                [*real[i], *[-j for j in imag[i]]] for i in range(3)
            ] + [[*imag[i], *real[i]] for i in range(3)])
            eq("ray-bargmann-complex-modulus", b_*b_+im*im-x*y*z)
            gap("ray-bargmann-imaginary-nonnegative", im)
            # These pair-weighted restrictions follow from the full
            # Sym^3 operator inequality conditional on the first label.
            localize("G-3copy-sym", 1-3*x**3, [one,p,s,q])
            for i, wgt in enumerate((pu,s*pr)):
                for j, g0 in enumerate((x, y, z, 1-x, 1-y, 1-z, 1-b_, 1+b_)):
                    gap("polar-mixed-weight-%d-%d" % (i,j), wgt*g0)
        if sym3:
            # T = sum_i c_i P_i^(tensor 3) on Sym^3(C^3), dimension 10.
            # Traces are invariant under all unitary changes of coordinates.
            spectra = [polynomial(10), polynomial(3), 9*x**3,
                       27*(4*b_**3-3*b_*x*y*z)]
            spectra.extend(atom(f"sym{i}", 0) for i in range(4,20))
            psd("G-3copy-spectral-X", [[spectra[i+j+1] for j in range(10)] for i in range(10)])
            psd("G-3copy-spectral-I-minus-X",
                [[spectra[i+j]-spectra[i+j+1] for j in range(10)] for i in range(10)])
            for i, moment in enumerate(spectra[4:], 4):
                gap("3copy-spectral-positive-"+str(i), moment)
                gap("3copy-spectral-upper-"+str(i), 3-moment)
        if star:
            # Contract each singly occurring label in the current flag list.
            # This uses independent Parseval and E_i s_i=1, and preserves
            # multipliers on the other labels.
            for name, monomial in list(monomials.items()):
                for k0, index, contraction in leaf_contractions(monomial):
                    eq(f"parseval-leaf-{name}-{k0}-{index}", Poly({monomial: F(1)})-contraction)
                if all(kind in ("p","s","q","g","x","a","z","e","pu","pr","im")
                       for kind, *_ in monomial):
                    for k0, (kind, *_) in enumerate(monomial):
                        if kind == "x":
                            lower_degree = Poly({monomial[:k0]+monomial[k0+1:]: F(1)})
                            gap(f"overlap-dominated-{name}-{k0}",
                                lower_degree-Poly({monomial: F(1)}))
        if final:
            # The signed Bargmann atom may have either sign. Its square and
            # all other pointwise real squares have nonnegative mean.
            localize("triangle-moment", one, [one,x,y,z,b_,im])
            localize("triangle-det-moment", det, [one,x+y+z,b_,im])
            localize("triangle-overlap-moment", x, [one,y,z,b_,im])
            localize("triangle-complement-moment", 1-x, [one,y,z,b_,im])
            for name, monomial in list(monomials.items()):
                signed = {}
                for kind, *indices in monomial:
                    if kind in ("b","bppa","bpaa","baaa"):
                        atom_key = (kind,*indices)
                        signed[atom_key] = signed.get(atom_key,0)+1
                if signed and all(exponent % 2 == 0 for exponent in signed.values()):
                    gap("signed-even-moment-"+name, Poly({monomial: F(1)}))
        if residual:
            # If lambda is one eigenvalue, the other two sum to 3-lambda,
            # so their product is at most (3-lambda)^2/4.
            localize("7b-trace-spectral-residual-cap", s*(polar_residual_cap()-det*pr),
                     [one,p,s])
        if product_closure:
            # A physical tuple gives the rank-one outer product of its one-body
            # means. In a mixture the same matrix is still positive semidefinite.
            body0 = [one,p,s*s,q,g,s*p]
            body1 = [one,P,S*S,Q,G,S*P]
            psd("independent-onebody-products", [[f*f1 for f1 in body1] for f in body0])
        if polar_identity:
            # Expand A0^(1/2) p(L) psi0 in the two projected ray vectors.
            # The traceless part of their mixed product is the dimension-two
            # anticommutator after compressing to Q0.
            Z = atom("bppa", 1, 2, 0)
            alpha, beta = p1+2*p2, p2
            centered_cross = Z-(b*(1-y)+aa*(1-x)+s*(z-2*b_-1+x+y))*F(1,2)
            exact_pu = (b*(alpha*alpha*x+beta*beta*z*y+2*alpha*beta*b_)
                        + aa*(alpha*alpha*y+beta*beta*z*x+2*alpha*beta*b_)
                        + 2*(alpha*alpha-beta*beta*z)*centered_cross
                        + 2*(alpha*beta*(x+y)+2*beta*beta*b_)*Z)
            eq("7b-polynomial-direction-identity", pu-exact_pu)
            eq("7b-polynomial-direction-det-identity", det*(pu-exact_pu))
        if exact_polar_traces:
            # Both the plain and volume-weighted polynomial residual now use
            # explicit moments of the Gram invariants with no free lift.
            powers = [one,one,m2]
            for order in range(3,11):
                powers.append(3*powers[-1]-(3-pair_sum)*powers[-2]+det*powers[-3])
            exact_pr = sum(c*power for c,power in zip(residual_coefficients(),powers))
            for name, multiplier in (("plain",one),("volume",det*s)):
                relation = multiplier*(pr-exact_pr)
                scaling = F(1)/sum(abs(c) for c in relation.values())
                eq("7b-polynomial-residual-"+name+"-identity", scaling*relation)
        if conditional_volume:
            # The conditional Cauchy–Binet leakage is at most
            # 2(1-c_i)/(5-3c_i), below its tangent at c_i=1/3.
            gap("7b-conditional-volume-leakage",
                F(1, 9)*(s+g)*(F(5, 12)-F(3, 4)*p)-pc)
        # Independent draws factor. Convex envelopes of the squared mean
        # constrain diagonal-weight products in any mixture of contact tuples.
        psd("independent-weight-square-lower", [[one,p],[p,p*P]])
        gap("independent-weight-square-upper", F(4,9)*p-F(1,27)-p*P)
        # Confront large or negative moments from the unbounded primal iterate
        # with the same a priori estimates used by the exact dual verifier.
        nonnegative = {"p", "g", "s", "q", "a", "e", "x", "z", "pu", "pr", "pc", "im"}
        for name, monomial in list(monomials.items()):
            val = Poly({monomial: F(1)})
            if all(kind in nonnegative for kind, *_ in monomial):
                gap("boxed-positive-"+name, val)
            else:
                gap("boxed-lower-"+name, bounds[name]+val, True)
            gap("boxed-upper-"+name, bounds[name]-val, True)

    if conditional_volume:
        # Polar trace expansions introduce new higher-degree flags after
        # the initial Parseval pass. Close only on stored moment names.
        for name, monomial in list(monomials.items()):
            for k0, index, contraction in leaf_contractions(monomial):
                if all(not term or moment_name(canonical(term)) in bounds for term in contraction):
                    eq(f"parseval-leaf-{name}-{k0}-{index}", Poly({monomial: F(1)})-contraction)

    if overlap_closure:
        # Generate all such inequalities representable by the existing basis.
        # A signed atom may appear in the multiplier if its power is even.
        upper_limits = {
            "p": F(1,3), "x": F(1), "im": F(1), "pr": F(401),
            "s": R, "g": R, "a": R, "q": R*R, "e": R*R, "z": R*R,
            "pc": R, "pu": F(9,4)*R,
        }
        trace_bounded = {"s", "g", "a", "q", "e", "z", "pc", "pu"}

        def is_nonnegative(monomial):
            unpaired = set()
            for term in monomial:
                if term[0] in ("b", "bppa", "bpaa", "baaa"):
                    unpaired.symmetric_difference_update((term,))
            return not unpaired

        def stored(poly):
            return all(not term or moment_name(canonical(term)) in bounds for term in poly)

        for name, monomial in list(monomials.items()):
            for k0, (kind, *indices) in enumerate(monomial):
                rest = monomial[:k0]+monomial[k0+1:]
                if not is_nonnegative(rest):
                    continue
                multiplier = Poly({rest: F(1)})
                value = Poly({monomial: F(1)})
                limit = F(3) if kind.startswith("sym") else upper_limits.get(kind)
                if limit is not None and stored(multiplier):
                    gap(f"bounded-factor-{name}-{k0}", limit*multiplier-value,
                        kind in trace_bounded)
                if kind == "g":
                    sharper = atom("s", *indices)
                elif kind == "q":
                    sharper = atom("s", *indices)**2
                elif kind == "a":
                    sharper = atom("s", indices[1])*(1-atom("x", *indices))
                elif kind == "e":
                    sharper = atom("s", indices[1])*atom("a", *indices)
                elif kind == "z":
                    sharper = atom("s", indices[0])*atom("s", indices[1])
                elif kind == "pc":
                    sharper = atom("s", indices[0])
                elif kind == "pu":
                    sharper = F(9,4)*atom("s", indices[0])
                else:
                    continue
                relation = multiplier*sharper-value
                if stored(relation):
                    gap(f"relative-factor-{name}-{k0}", relation)

    if saturated_basis:
        # Only use pointwise nonnegative polynomials. Inequalities valid
        # solely after averaging cannot be multiplied by arbitrary moments.
        structural_scalars = {
            "constant": one,
            "weight": F(1,3)-p,
            "trace": s,
            "anisotropy": g,
            "anisotropy-trace": s-g,
            "contact-purity-lower": q-s*s*F(1,2),
            "contact-purity-upper": s*s-q,
            "overlap": x,
            "overlap-complement": 1-x,
            "overlap-box": x*(1-x),
            "cross-cost": a,
            "cross-cost-complement": S*(1-x)-a,
            "cross-cost-square-upper": S*a-aq,
            "cross-cost-square-lower": (1-x)*aq-a*a,
            "cost-overlap": overlap,
            "cost-overlap-upper": s*S-overlap,
            "cost-overlap-cauchy": q*Q-overlap*overlap,
            "determinant": det,
            "determinant-complement": 1-det,
            "bargmann-square": x*y*z-b_*b_,
            "bargmann-imaginary": im,
            "polar-cost": pc,
            "polar-cost-upper": det*(s+g)*F(1,2)-pc,
            "polar-direction": pu,
            "polar-direction-upper": (s+g)*variance*F(1,2)-pu,
            "polar-residual": pr,
            "polar-residual-upper": residual_bound-pr,
            "polar-volume-residual": polar_residual_cap()-det*pr,
            "polar-cost-envelope": det*(F(51,50)*pu+51*s*pr)-pc,
        }
        failure_scalars = {
            "trace-lower": s-lo,
            "trace-upper": R-s,
            "trace-box": (s-lo)*(R-s),
            "trace-ratio": h,
            "trace-ratio-box": (R*s-S)*(R*S-s),
            "binary-rayleigh": h-a,
            "binary-frobenius": binary_frob,
            "binary-purity": purity,
            "binary-spread-det": spread[0][0]*spread[1][1]-spread[0][1]**2,
            "switched-column": switched,
        }
        if v <= F(".793129"):
            failure_scalars["near-sharp"] = cap-p

        # Relative label placement matters under multiplication. Enumerate
        # the permutations of all stored moments so no placement is omitted.
        relabelled = {monomial: name for name, base in monomials.items()
                      for labels in permutations(range(3))
                      for monomial in [tuple(sorted(token(kind, *(labels[i] for i in indices))
                                                    for kind, *indices in base))]}
        relabelled[()] = "const"
        for failed, scalars in ((False, structural_scalars), (True, failure_scalars)):
            for scalar_name, scalar in scalars.items():
                # If every product term is stored, at least one is divisible
                # by this anchor without new labels or canonical moments.
                anchor = max(scalar, key=len)
                multipliers = set()
                for monomial in relabelled:
                    rest = list(monomial)
                    for factor in anchor:
                        if factor not in rest:
                            break
                        rest.remove(factor)
                    else:
                        candidate = tuple(rest)
                        if candidate in relabelled and is_nonnegative(candidate):
                            multipliers.add(candidate)
                for i, multiplier in enumerate(sorted(multipliers)):
                    relation = Poly({multiplier: F(1)})*scalar
                    if stored(relation):
                        gap(f"saturation-{scalar_name}-{i}", relation, failed)

    return {
        "bounds": dict(sorted(bounds.items())), "equalities": equality, "blocks": blocks,
        "failure_blocks": failure, "monomials": monomials,
    }
