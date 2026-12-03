#!/usr/bin/env python3
"""
Standalone, zero-dependency Python 3 exact-rational verifier for the Qutrit (d=3)
Hesse Conjecture Flag-SOS dual infeasibility certificate (certificate.json).

Runnable under:
  python3 -IS /path/to/verify_flag_sos.py /path/to/certificate.json

Verification guarantees (all in exact fractions.Fraction arithmetic):
  1. Independently reconstructs every equality constraint E y = d and every PSD
     block F_b(y) from the mathematical specification at rational v (using a
     certified rational lower bound K3_lo <= (1 + sqrt(2/3))/2 so Constraint 5
     is strictly relaxed, making the infeasibility proof 100% sound for exact K3).
  2. Symmetrizes every dual Gram matrix Z_b, applies a tiny rational diagonal
     shift (if needed) to ensure strict positive definiteness, and verifies
     Z_b >= 0 via exact rational LDL^T factorization (every pivot D_i >= 0).
  3. Computes exact rational coefficient residuals r_k = sum_b <A_{b,k}, Z_b> + (E^T lambda)_k.
  4. Bounds every moment variable |y_k| <= M_k using exact a priori bounds from
     0 <= x_ij <= 1, 0 <= q_i <= s_i <= s_max = (1+2v)/(1-v), 0 <= a_ij <= s_max,
     0 <= w_ij <= s_max^2, 0 < pi_i <= 1/3, and verifies strictly positive
     certified net separation:
         lambda^T d - sum_k |r_k| M_k > 0.
"""

import json
import math
import sys
from fractions import Fraction


def exact_k3_lower_bound(digits=24):
    """Return exact rational K3_lo <= (1 + sqrt(2/3))/2, certified by (2*K3_lo - 1)^2 <= 2/3."""
    scale = 10 ** digits
    # floor(sqrt(2 * scale^2 / 3))
    s_int = math.isqrt((2 * scale * scale) // 3)
    sqrt_lo = Fraction(s_int, scale)
    assert sqrt_lo * sqrt_lo <= Fraction(2, 3), "K3 lower bound check failed"
    k3_lo = (Fraction(1) + sqrt_lo) / 2
    assert (2 * k3_lo - 1) ** 2 <= Fraction(2, 3)
    return k3_lo


def canonical_off_name(xp, si, sj, qi, qj, aij, aji, w):
    xp_str = "" if xp == 0 else ("x" if xp == 1 else f"x{xp}")
    deg = si + sj + qi + qj + aij + aji
    if w == 0 and deg == 0:
        return "o_1" if xp == 0 else f"o_{xp_str}"
    if w == 1 and deg == 0:
        return f"o_{xp_str}w"
    if w == 2 and deg == 0 and xp == 0:
        return "o_w2"
    if w == 1 and deg == 1 and xp == 0:
        if si + sj == 1: return "o_sw"
        if qi + qj == 1: return "o_qw"
        if aij + aji == 1: return "o_aw"
    if w == 0 and deg == 1:
        if si + sj == 1: return f"o_{xp_str}s"
        if qi + qj == 1: return f"o_{xp_str}q"
        if aij + aji == 1: return f"o_{xp_str}a"
    if w == 0 and deg == 2:
        if si == 2 or sj == 2: return f"o_{xp_str}s2"
        if si == 1 and sj == 1: return f"o_{xp_str}sisj"
        if (si == 1 and qi == 1) or (sj == 1 and qj == 1): return f"o_{xp_str}sq"
        if (si == 1 and qj == 1) or (sj == 1 and qi == 1): return f"o_{xp_str}siqj"
        if qi == 2 or qj == 2: return f"o_{xp_str}q2"
        if qi == 1 and qj == 1: return f"o_{xp_str}qiqj"
        if (si == 1 and aij == 1) or (sj == 1 and aji == 1): return f"o_{xp_str}siaj"
        if (sj == 1 and aij == 1) or (si == 1 and aji == 1): return f"o_{xp_str}sjaj"
        if (qi == 1 and aij == 1) or (qj == 1 and aji == 1): return f"o_{xp_str}qiaj"
        if (qj == 1 and aij == 1) or (qi == 1 and aji == 1): return f"o_{xp_str}qjaj"
        if aij == 2 or aji == 2: return f"o_{xp_str}a2"
        if aij == 1 and aji == 1: return f"o_{xp_str}aiaj"
    raise ValueError(f"Unsupported monomial: {(xp, si, sj, qi, qj, aij, aji, w)}")


class Poly2:
    def __init__(self, terms=None):
        # terms: dict mapping (xp, si, sj, qi, qj, aij, aji, w) -> Fraction
        self.terms = {}
        if terms:
            for k, v in terms.items():
                if v != 0:
                    self.terms[k] = self.terms.get(k, Fraction(0)) + v

    def __add__(self, o):
        r = dict(self.terms)
        for k, v in o.terms.items():
            nv = r.get(k, Fraction(0)) + v
            if nv == 0: r.pop(k, None)
            else: r[k] = nv
        return Poly2(r)

    def __sub__(self, o):
        return self + (o * Fraction(-1))

    def __mul__(self, o):
        if isinstance(o, (int, Fraction)):
            s = Fraction(o)
            if s == 0: return Poly2()
            return Poly2({k: v * s for k, v in self.terms.items()})
        r = {}
        for a, ca in self.terms.items():
            for b, cb in o.terms.items():
                c = tuple(a[i] + b[i] for i in range(8))
                nv = r.get(c, Fraction(0)) + ca * cb
                if nv == 0: r.pop(c, None)
                else: r[c] = nv
        return Poly2(r)

    def expect_off(self):
        e = {}
        for atom, coeff in self.terms.items():
            if coeff == 0: continue
            nm = canonical_off_name(*atom)
            nv = e.get(nm, Fraction(0)) + coeff
            if nv == 0: e.pop(nm, None)
            else: e[nm] = nv
        return e


def expr_add(e1, e2, s2=Fraction(1)):
    r = dict(e1)
    for k, v in e2.items():
        nv = r.get(k, Fraction(0)) + v * s2
        if nv == 0: r.pop(k, None)
        else: r[k] = nv
    return r


def expr_scale(e, s):
    if s == 0: return {}
    return {k: v * s for k, v in e.items() if v != 0}


def build_exact_model(v_frac, u_iso_frac):
    """Independently build exact rational equalities and PSD blocks matching FlagSOSModel."""
    F = Fraction
    v = v_frac

    var_names = [
        "m_1", "m_s", "m_q", "m_s2", "m_sq", "m_q2",
        "m_s3", "m_s2q", "m_sq2", "m_q3",
        "d_1", "d_s", "d_q", "d_s2", "d_sq", "d_q2", "d_t2",
        "m_u2", "m_uz", "m_z2", "m_uy", "m_zy", "m_y2", "m_sy", "m_yq",
        "o_1", "o_x", "o_x2", "o_x3", "o_x4",
        "o_s", "o_q", "o_a", "o_xs", "o_xq", "o_xa", "o_x2s", "o_x2q", "o_x2a",
        "o_x3s", "o_x3q", "o_x3a", "o_x4s",
        "o_s2", "o_sisj", "o_sq", "o_siqj", "o_q2", "o_qiqj",
        "o_siaj", "o_sjaj", "o_qiaj", "o_qjaj", "o_a2", "o_aiaj",
        "o_xs2", "o_xsisj", "o_xsq", "o_xsiqj", "o_xq2", "o_xqiqj",
        "o_xsiaj", "o_xsjaj", "o_xqiaj", "o_xqjaj", "o_xa2", "o_xaiaj",
        "o_x2s2", "o_x2sisj", "o_x2sq", "o_x2siqj", "o_x2q2", "o_x2qiqj",
        "o_x2siaj", "o_x2sjaj", "o_x2qiaj", "o_x2qjaj", "o_x2a2", "o_x2aiaj",
        "o_x3s2", "o_x3sisj", "o_x3sq", "o_x3siqj", "o_x3q2", "o_x3qiqj",
        "o_x3siaj", "o_x3sjaj", "o_x3qiaj", "o_x3qjaj", "o_x3a2", "o_x3aiaj",
        "o_x3w", "o_x4s2", "o_x4sisj", "o_x4q2",
        "o_w", "o_xw", "o_x2w", "o_sw", "o_qw", "o_aw", "o_w2"
    ]

    V = lambda nm, c=F(1): {nm: F(c)}
    S = lambda pairs: {nm: F(c) for nm, c in pairs if F(c) != 0}

    equalities = []
    def add_eq(name, lhs, rhs):
        equalities.append((name, lhs, F(rhs)))

    add_eq("norm_1", V("m_1"), 1)
    add_eq("norm_s", V("m_s"), 1)
    add_eq("marg_1",  S([("d_1", 1), ("o_1", 1), ("m_1", -1)]), 0)
    add_eq("marg_s",  S([("d_s", 1), ("o_s", 1), ("m_s", -1)]), 0)
    add_eq("marg_q",  S([("d_q", 1), ("o_q", 1), ("m_q", -1)]), 0)
    add_eq("marg_s2", S([("d_s2", 1), ("o_s2", 1), ("m_s2", -1)]), 0)
    add_eq("marg_sq", S([("d_sq", 1), ("o_sq", 1), ("m_sq", -1)]), 0)
    add_eq("marg_q2", S([("d_q2", 1), ("o_q2", 1), ("m_q2", -1)]), 0)
    add_eq("prod_ss", S([("d_s2", 1), ("o_sisj", 1), ("m_s", -1)]), 0)
    add_eq("prod_sq", S([("d_sq", 1), ("o_siqj", 1), ("m_q", -1)]), 0)
    add_eq("pars_x1",  S([("d_1", 1), ("o_x", 1), ("m_1", F(-1, 3))]), 0)
    add_eq("pars_xs",  S([("d_s", 1), ("o_xs", 1), ("m_s", F(-1, 3))]), 0)
    add_eq("pars_xq",  S([("d_q", 1), ("o_xq", 1), ("m_q", F(-1, 3))]), 0)
    add_eq("pars_xs2", S([("d_s2", 1), ("o_xs2", 1), ("m_s2", F(-1, 3))]), 0)
    add_eq("pars_xsq", S([("d_sq", 1), ("o_xsq", 1), ("m_sq", F(-1, 3))]), 0)
    add_eq("pars_xq2", S([("d_q2", 1), ("o_xq2", 1), ("m_q2", F(-1, 3))]), 0)
    add_eq("pars_a1", S([("o_a", 1), ("m_s", F(-1, 3))]), 0)
    add_eq("pars_as", S([("o_sjaj", 1), ("m_s2", F(-1, 3))]), 0)
    add_eq("pars_aq", S([("o_qjaj", 1), ("m_sq", F(-1, 3))]), 0)

    blocks = {}
    def add_blk(name, dim, mat):
        blocks[name] = (dim, mat)

    def add_scalar(name, expr):
        blocks[name] = (1, [[expr]])

    def sym_mat(dim, fn):
        m = [[{} for _ in range(dim)] for _ in range(dim)]
        for r in range(dim):
            for c in range(r, dim):
                e = fn(r, c)
                m[r][c] = e
                m[c][r] = e
        return m

    # 3. 1-body & n<=9 blocks
    g_1sq = [["m_1","m_s","m_q"],["m_s","m_s2","m_sq"],["m_q","m_sq","m_q2"]]
    g_q   = [["m_q","m_sq","m_q2"],["m_sq","m_s2q","m_sq2"],["m_q2","m_sq2","m_q3"]]
    g_s   = [["m_s","m_s2","m_sq"],["m_s2","m_s3","m_s2q"],["m_sq","m_s2q","m_sq2"]]
    g_d   = [["d_1","d_s","d_q"],["d_s","d_s2","d_sq"],["d_q","d_sq","d_q2"]]
    add_blk("M1_1sq", 3, sym_mat(3, lambda r, c: V(g_1sq[r][c])))
    add_blk("L1_q", 3, sym_mat(3, lambda r, c: V(g_q[r][c])))
    add_blk("L1_s_minus_q", 3, sym_mat(3, lambda r, c: S([(g_s[r][c], 1), (g_q[r][c], -1)])))
    add_blk("L1_pi_le_1_3", 3, sym_mat(3, lambda r, c: S([(g_1sq[r][c], F(1, 3)), (g_d[r][c], -1)])))

    mvec = ["m_1", "m_s", "m_q"]
    def fn_n9(r, c):
        if r == 0 and c == 0: return V("m_1", 9)
        if r == 0: return V(mvec[c - 1])
        return V(g_d[r - 1][c - 1])
    add_blk("M_n_le_9", 4, sym_mat(4, fn_n9))

    add_blk("Md_t2", 2, [
        [V("d_1"), S([("d_s2", F(1, 2)), ("d_q2", F(1, 2))])],
        [S([("d_s2", F(1, 2)), ("d_q2", F(1, 2))]), V("d_t2")]
    ])

    # 4. Off-diagonal polynomial helpers
    P1   = Poly2({(0,0,0,0,0,0,0,0): F(1)})
    Px   = Poly2({(1,0,0,0,0,0,0,0): F(1)})
    Psi  = Poly2({(0,1,0,0,0,0,0,0): F(1)})
    Psj  = Poly2({(0,0,1,0,0,0,0,0): F(1)})
    Pqi  = Poly2({(0,0,0,1,0,0,0,0): F(1)})
    Pqj  = Poly2({(0,0,0,0,1,0,0,0): F(1)})
    Paij = Poly2({(0,0,0,0,0,1,0,0): F(1)})
    Paji = Poly2({(0,0,0,0,0,0,1,0): F(1)})
    Pw   = Poly2({(0,0,0,0,0,0,0,1): F(1)})
    P1mx = P1 - Px
    Ps_p, Ps_m = Psi + Psj, Psi - Psj
    Pq_p, Pq_m = Pqi + Pqj, Pqi - Pqj
    Pa_p, Pa_m = Paij + Paji, Paij - Paji

    def add_off_gram(name, basis, wt):
        d = len(basis)
        add_blk(name, d, sym_mat(d, lambda r, c: (wt * basis[r] * basis[c]).expect_off()))

    b_even = [P1, Px, Px * Px, Ps_p, Pq_p, Pa_p, Px * Ps_p, Px * Pq_p, Px * Pa_p]
    b_ev8  = [P1, Px, Ps_p, Pq_p, Pa_p, Px * Ps_p, Px * Pq_p, Px * Pa_p]
    b_odd  = [Ps_m, Pq_m, Pa_m, Px * Ps_m, Px * Pq_m, Px * Pa_m]
    b_w    = [P1, Px, Ps_p, Pq_p, Pa_p, Pw]
    b_ev4  = [P1, Ps_p, Pq_p, Pa_p]
    b_od3  = [Ps_m, Pq_m, Pa_m]
    bx2    = [P1, Px]

    add_off_gram("Mo_even", b_even, P1)
    add_off_gram("Mo_odd",  b_odd, P1)
    add_off_gram("Mo_w",    b_w, P1)
    add_off_gram("Lo_x_even",      b_ev8, Px)
    add_off_gram("Lo_1mx_even",    b_ev8, P1mx)
    add_off_gram("Lo_x1mx_even",   b_ev4, Px * P1mx)
    add_off_gram("Lo_x_odd",       b_odd, Px)
    add_off_gram("Lo_1mx_odd",     b_odd, P1mx)
    add_off_gram("Lo_x1mx_odd",    b_od3, Px * P1mx)
    add_off_gram("Lo_x2_1mx_even", b_ev4, Px * Px * P1mx)
    add_off_gram("Lo_x3_even",     b_ev4, Px * Px * Px)
    add_off_gram("Lo_x2_1mx_odd",  b_od3, Px * Px * P1mx)
    add_off_gram("Lo_x3_odd",      b_od3, Px * Px * Px)
    add_off_gram("Lo_x_pure",      bx2, Px)
    add_off_gram("Lo_1mx_pure",    bx2, P1mx)
    add_off_gram("Lo_x1mx_pure",   bx2, Px * P1mx)

    # 5. Quantum C^3 Operator Gram Blocks
    E2_x2    = S([("d_1", 1), ("o_x2", 1)])
    E2_xa    = V("o_xa")
    E2_sx2   = S([("d_s", 1), ("o_x2s", 1)])
    E2_sxa   = V("o_xsiaj")
    E2_ssx2  = S([("d_s2", 1), ("o_x2sisj", 1)])
    E2_ssx   = S([("d_s2", 1), ("o_xsisj", 1)])
    E2_sa    = V("o_siaj")
    E2_w     = S([("d_s2", F(1, 2)), ("d_q2", F(1, 2)), ("o_w", 1)])
    E2_xw_aa = S([("d_s2", F(1, 2)), ("d_q2", F(1, 2)), ("o_xw", 1), ("o_aiaj", 1)])
    E2_qx2   = S([("d_q", 1), ("o_x2q", 1)])
    E2_qxa   = V("o_xqiaj")
    E2_sqx2  = S([("d_sq", 1), ("o_x2siqj", 1)])
    E2_sqx   = S([("d_sq", 1), ("o_xsiqj", 1)])
    E2_qa    = V("o_qiaj")
    E2_qqx2  = S([("d_q2", 1), ("o_x2qiqj", 1)])
    E2_qqx   = S([("d_q2", 1), ("o_xqiqj", 1)])

    # G_0body (4x4)
    g0 = [[{}]*4 for _ in range(4)]
    def set_sym(mat, r, c, e):
        mat[r][c] = e
        mat[c][r] = e
    set_sym(g0, 0, 0, V("m_1", 3))
    set_sym(g0, 0, 1, V("m_s", 3))
    set_sym(g0, 0, 2, V("m_s", 3))
    set_sym(g0, 0, 3, V("m_q", 3))
    set_sym(g0, 1, 1, expr_scale(E2_ssx, 9))
    set_sym(g0, 1, 2, expr_scale(E2_sa,  9))
    set_sym(g0, 1, 3, expr_scale(E2_sqx, 9))
    set_sym(g0, 2, 2, expr_scale(E2_w,   9))
    set_sym(g0, 2, 3, expr_scale(E2_qa,  9))
    set_sym(g0, 3, 3, expr_scale(E2_qqx, 9))
    add_blk("G_0body", 4, g0)

    # G_2copy (7x7)
    g2c = [[{}]*7 for _ in range(7)]
    set_sym(g2c, 0, 0, V("m_1", 6))
    set_sym(g2c, 0, 2, V("m_1", 3))
    set_sym(g2c, 0, 3, V("m_s", F(3, 2)))
    set_sym(g2c, 0, 4, V("m_s", 3))
    set_sym(g2c, 0, 5, V("m_s", 6))
    set_sym(g2c, 0, 6, V("m_s", 6))
    set_sym(g2c, 1, 1, V("m_1", 3))
    set_sym(g2c, 1, 3, V("m_s", F(3, 2)))
    set_sym(g2c, 1, 5, V("m_s", 3))
    set_sym(g2c, 1, 6, V("m_s", 3))
    set_sym(g2c, 2, 2, expr_scale(E2_x2, 9))
    set_sym(g2c, 2, 3, expr_scale(E2_xa, 9))
    set_sym(g2c, 2, 4, expr_scale(E2_sx2, 9))
    set_sym(g2c, 2, 5, V("m_s", 3))
    set_sym(g2c, 2, 6, V("m_s", 3))
    set_sym(g2c, 3, 3, expr_scale(E2_xw_aa, F(9, 2)))
    set_sym(g2c, 3, 4, expr_scale(E2_sxa, 9))
    set_sym(g2c, 3, 5, expr_add(expr_scale(E2_ssx, F(9, 2)), E2_sa, F(9, 2)))
    set_sym(g2c, 3, 6, expr_add(expr_scale(E2_sa,  F(9, 2)), E2_w,  F(9, 2)))
    set_sym(g2c, 4, 4, expr_scale(E2_ssx2, 9))
    set_sym(g2c, 4, 5, expr_scale(E2_ssx,  9))
    set_sym(g2c, 4, 6, expr_scale(E2_sa,   9))
    set_sym(g2c, 5, 5, expr_add(expr_scale(E2_ssx, F(27, 2)), V("m_1"), F(9, 2)))
    set_sym(g2c, 5, 6, expr_add(expr_scale(E2_sa,  F(27, 2)), V("m_1"), F(9, 2)))
    set_sym(g2c, 6, 6, expr_add(expr_scale(E2_w,   F(27, 2)), V("m_1"), F(9, 2)))
    add_blk("G_2copy", 7, g2c)

    # G_2copy_sym (7x7)
    gsym = [[{}]*7 for _ in range(7)]
    set_sym(gsym, 0, 0, V("m_1", 6))
    set_sym(gsym, 0, 1, V("m_1", 3))
    set_sym(gsym, 0, 2, V("m_s", F(3, 2)))
    set_sym(gsym, 0, 3, V("m_s", 3))
    set_sym(gsym, 0, 4, V("m_s", 6))
    set_sym(gsym, 0, 5, V("m_s", 6))
    set_sym(gsym, 0, 6, V("m_q", 3))
    set_sym(gsym, 1, 1, expr_scale(E2_x2, 9))
    set_sym(gsym, 1, 2, expr_scale(E2_xa, 9))
    set_sym(gsym, 1, 3, expr_scale(E2_sx2, 9))
    set_sym(gsym, 1, 4, V("m_s", 3))
    set_sym(gsym, 1, 5, V("m_s", 3))
    set_sym(gsym, 1, 6, expr_scale(E2_qx2, 9))
    e22 = expr_scale(E2_xw_aa, F(9, 2))
    e22 = expr_add(e22, E2_ssx, F(-9, 4))
    e22 = expr_add(e22, E2_sa,  F(-9, 2))
    e22 = expr_add(e22, E2_w,   F(-9, 4))
    e22 = expr_add(e22, V("m_1"), F(9, 4))
    set_sym(gsym, 2, 2, e22)
    set_sym(gsym, 2, 3, expr_scale(E2_sxa, 9))
    set_sym(gsym, 2, 4, expr_add(expr_scale(E2_ssx, F(9, 4)), E2_sa, F(9, 4)))
    set_sym(gsym, 2, 5, expr_add(expr_scale(E2_sa,  F(9, 4)), E2_w,  F(9, 4)))
    set_sym(gsym, 2, 6, expr_scale(E2_qxa, 9))
    set_sym(gsym, 3, 3, expr_scale(E2_ssx2, 9))
    set_sym(gsym, 3, 4, expr_scale(E2_ssx,  9))
    set_sym(gsym, 3, 5, expr_scale(E2_sa,   9))
    set_sym(gsym, 3, 6, expr_scale(E2_sqx2, 9))
    set_sym(gsym, 4, 4, expr_add(expr_scale(E2_ssx, F(45, 4)), V("m_1"), F(9, 4)))
    set_sym(gsym, 4, 5, expr_add(expr_scale(E2_sa,  F(45, 4)), V("m_1"), F(9, 4)))
    set_sym(gsym, 4, 6, expr_scale(E2_sqx, 9))
    set_sym(gsym, 5, 5, expr_add(expr_scale(E2_w, F(45, 4)), V("m_1"), F(9, 4)))
    set_sym(gsym, 5, 6, expr_scale(E2_qa, 9))
    set_sym(gsym, 6, 6, expr_scale(E2_qqx2, 9))
    add_blk("G_2copy_sym", 7, gsym)

    # G_2copy_AA (6x6)
    gaa = [[{}]*6 for _ in range(6)]
    set_sym(gaa, 0, 0, V("m_1", 6))
    set_sym(gaa, 0, 2, V("m_1", 3))
    set_sym(gaa, 0, 3, V("m_s", F(3, 2)))
    set_sym(gaa, 0, 4, V("m_s", 6))
    set_sym(gaa, 0, 5, S([("m_s2", F(9, 4)), ("m_q2", F(3, 4))]))
    set_sym(gaa, 1, 1, V("m_1", 3))
    set_sym(gaa, 1, 3, V("m_s", F(3, 2)))
    set_sym(gaa, 1, 4, V("m_s", 3))
    set_sym(gaa, 1, 5, S([("m_s2", F(3, 4)), ("m_q2", F(-3, 4))]))
    set_sym(gaa, 2, 2, expr_scale(E2_x2, 9))
    set_sym(gaa, 2, 3, expr_scale(E2_xa, 9))
    set_sym(gaa, 2, 4, V("m_s", 3))
    set_sym(gaa, 2, 5, V("o_a2", 9))
    set_sym(gaa, 3, 3, expr_scale(E2_xw_aa, F(9, 2)))
    set_sym(gaa, 3, 4, expr_add(expr_scale(E2_sa, F(9, 2)), E2_w, F(9, 2)))
    set_sym(gaa, 3, 5, V("o_aw", 9))
    set_sym(gaa, 4, 4, expr_add(expr_scale(E2_w, F(27, 2)), V("m_1"), F(9, 2)))
    set_sym(gaa, 4, 5, V("m_sy", 9))
    set_sym(gaa, 5, 5, S([("d_t2", 9), ("o_w2", 9)]))
    add_blk("G_2copy_AA", 6, gaa)

    # G5_even, G5_odd, G5_odd_4x4, Q_3D_sym
    t_sum = (Psi * Psi + Pqi * Pqi + Psj * Psj + Pqj * Pqj) * F(1, 2)
    frob  = t_sum - Pw * 2 - (Ps_m * Ps_m) * F(1, 3)
    for tag, wt in [("1", P1), ("x", Px), ("1mx", P1mx), ("x1mx", Px * P1mx)]:
        m3 = [[{}]*3 for _ in range(3)]
        set_sym(m3, 0, 0, (wt * (P1 * 3)).expect_off())
        set_sym(m3, 0, 1, (wt * (P1 * 2)).expect_off())
        set_sym(m3, 0, 2, (wt * Ps_p).expect_off())
        set_sym(m3, 1, 1, (wt * ((P1 + Px) * 2)).expect_off())
        set_sym(m3, 1, 2, (wt * Pa_p).expect_off())
        set_sym(m3, 2, 2, (wt * (t_sum + Pw * 2)).expect_off())
        add_blk(f"G5_even_{tag}", 3, m3)

        m2 = [[{}]*2 for _ in range(2)]
        set_sym(m2, 0, 0, (wt * (P1mx * 2)).expect_off())
        set_sym(m2, 0, 1, (wt * (Pa_p * -1)).expect_off())
        set_sym(m2, 1, 1, (wt * frob).expect_off())
        add_blk(f"G5_odd_{tag}", 2, m2)

    for tag, tw in [("1x", P1), ("x", Px), ("1mx", P1mx)]:
        m4 = [[{}]*4 for _ in range(4)]
        for a in range(2):
            for b in range(a, 2):
                w = tw * bx2[a] * bx2[b]
                set_sym(m4, 2*a,   2*b,   (w * (P1mx * 2)).expect_off())
                set_sym(m4, 2*a,   2*b+1, (w * (Pa_p * -1)).expect_off())
                set_sym(m4, 2*a+1, 2*b,   (w * (Pa_p * -1)).expect_off())
                set_sym(m4, 2*a+1, 2*b+1, (w * frob).expect_off())
        add_blk(f"G5_odd_4x4_{tag}", 4, m4)

    b_j = Psj * P1mx * Paij - Paij * Paij - (Psj * Psj - Pqj * Pqj) * F(1, 4) * P1mx * P1mx
    b_i = Psi * P1mx * Paji - Paji * Paji - (Psi * Psi - Pqi * Pqi) * F(1, 4) * P1mx * P1mx
    b_sum = b_i + b_j
    twoD = P1mx * P1mx * Pw - Px * Paij * Paji - (Psi * P1mx - Paji) * (Psj * P1mx - Paij)
    for tag, wt in [("", P1), ("_x", Px), ("_1mx", P1mx)]:
        mq = [[{}]*2 for _ in range(2)]
        set_sym(mq, 0, 0, (wt * Px * b_sum).expect_off())
        set_sym(mq, 0, 1, (wt * twoD).expect_off())
        set_sym(mq, 1, 1, (wt * b_sum).expect_off())
        add_blk(f"Q_3D_sym{tag}", 2, mq)

    # 3-body star & covariance & G_1body
    m3s = [[{}]*6 for _ in range(6)]
    set_sym(m3s, 0, 0, V("m_1")); set_sym(m3s, 0, 1, V("m_s")); set_sym(m3s, 0, 2, V("m_q"))
    set_sym(m3s, 0, 3, V("m_1", F(1, 3))); set_sym(m3s, 0, 4, V("m_1", F(1, 3))); set_sym(m3s, 0, 5, E2_w)
    set_sym(m3s, 1, 1, V("m_s2")); set_sym(m3s, 1, 2, V("m_sq")); set_sym(m3s, 1, 3, V("o_siaj"))
    set_sym(m3s, 1, 4, E2_ssx); set_sym(m3s, 1, 5, V("m_sy"))
    set_sym(m3s, 2, 2, V("m_q2")); set_sym(m3s, 2, 3, V("o_qiaj")); set_sym(m3s, 2, 4, E2_sqx); set_sym(m3s, 2, 5, V("m_yq"))
    set_sym(m3s, 3, 3, V("m_u2")); set_sym(m3s, 3, 4, V("m_uz")); set_sym(m3s, 3, 5, V("m_uy"))
    set_sym(m3s, 4, 4, V("m_z2")); set_sym(m3s, 4, 5, V("m_zy"))
    set_sym(m3s, 5, 5, V("m_y2"))
    add_blk("M_3body_star", 6, m3s)

    mcov = [[{}]*4 for _ in range(4)]
    set_sym(mcov, 0, 0, S([("d_1", 1), ("o_x2", 1), ("m_1", F(-1, 9))]))
    set_sym(mcov, 0, 1, S([("o_xa", 1), ("m_1", F(-1, 9))]))
    set_sym(mcov, 0, 2, S([("o_xa", 1), ("m_s", F(-1, 9))]))
    set_sym(mcov, 0, 3, S([("d_s", 1), ("o_x2s", 1), ("m_1", F(-1, 9))]))
    set_sym(mcov, 1, 1, S([("o_a2", 1), ("m_u2", -1)]))
    set_sym(mcov, 1, 2, S([("o_aiaj", 1), ("o_siaj", F(-1, 3))]))
    set_sym(mcov, 1, 3, S([("o_xsjaj", 1), ("m_uz", -1)]))
    set_sym(mcov, 2, 2, S([("o_a2", 1), ("m_s2", F(-1, 9))]))
    set_sym(mcov, 2, 3, S([("o_xsiaj", 1), ("d_s2", F(-1, 3)), ("o_xsisj", F(-1, 3))]))
    set_sym(mcov, 3, 3, S([("d_s2", 1), ("o_x2s2", 1), ("m_z2", -1)]))
    add_blk("M_3body_cov", 4, mcov)

    mcovw = [[{}]*3 for _ in range(3)]
    set_sym(mcovw, 0, 0, S([("d_1", 1), ("o_x2", 1), ("m_1", F(-1, 9))]))
    set_sym(mcovw, 0, 1, S([("o_xa", 1), ("m_1", F(-1, 9))]))
    set_sym(mcovw, 0, 2, S([("d_s2", F(1, 3)), ("d_q2", F(1, 3)), ("o_xw", 1), ("o_w", F(-1, 3))]))
    set_sym(mcovw, 1, 1, S([("o_a2", 1), ("m_u2", -1)]))
    set_sym(mcovw, 1, 2, S([("o_aw", 1), ("m_uy", -1)]))
    set_sym(mcovw, 2, 2, S([("d_t2", 1), ("o_w2", 1), ("m_y2", -1)]))
    add_blk("M_3body_cov_w", 3, mcovw)

    g1b = [[{}]*5 for _ in range(5)]
    set_sym(g1b, 0, 0, V("m_1", 3)); set_sym(g1b, 0, 1, V("m_1", 1)); set_sym(g1b, 0, 2, V("m_s", 1))
    set_sym(g1b, 0, 3, V("m_s", 3)); set_sym(g1b, 0, 4, V("m_s", 3))
    set_sym(g1b, 1, 1, V("m_1", 1)); set_sym(g1b, 1, 3, V("m_1", 1)); set_sym(g1b, 1, 4, V("m_1", 1))
    set_sym(g1b, 2, 2, S([("m_s2", F(1, 2)), ("m_q2", F(1, 2))]))
    set_sym(g1b, 2, 3, V("o_siaj", 3)); set_sym(g1b, 2, 4, expr_scale(E2_w, 3))
    set_sym(g1b, 3, 3, expr_scale(E2_ssx, 9)); set_sym(g1b, 3, 4, expr_scale(E2_sa, 9))
    set_sym(g1b, 4, 4, expr_scale(E2_w, 9))
    add_blk("G_1body", 5, g1b)

    # 6. Operator eigenvalue bounds & Failure Constraints 1-6
    g_lo = Paij - (Psj - Pqj) * F(1, 2) * P1mx
    g_hi = (Psj + Pqj) * F(1, 2) * P1mx - Paij
    g_lo_ji = Paji - (Psi - Pqi) * F(1, 2) * P1mx
    g_hi_ji = (Psi + Pqi) * F(1, 2) * P1mx - Paji

    for nm, pt in [("1", P1), ("x", Px), ("1mx", P1mx), ("si", Psi), ("sj", Psj),
                   ("qi", Pqi), ("qj", Pqj), ("si_m_qi", Psi - Pqi), ("sj_m_qj", Psj - Pqj),
                   ("aij", Paij), ("aji", Paji)]:
        add_scalar(f"op_glo_{nm}", (g_lo * pt).expect_off())
        add_scalar(f"op_ghi_{nm}", (g_hi * pt).expect_off())
    add_scalar("op_glo_ghi", (g_lo * g_hi).expect_off())

    c_hi = (1 + 2 * v) / 3
    c_lo = (1 - v) / 3
    h_ij = Psj * c_hi - Psi * c_lo
    h_ji = Psi * c_hi - Psj * c_lo
    g1_ij = h_ij - Paij
    g1_ji = h_ji - Paji
    g1_sym = g1_ij + g1_ji

    add_off_gram("C1_loc_1x", bx2, g1_sym)
    for nm, pt in [("1", P1), ("x", Px), ("1mx", P1mx), ("x1mx", Px * P1mx),
                   ("si", Psi), ("sj", Psj), ("qi", Pqi), ("qj", Pqj),
                   ("si_m_qi", Psi - Pqi), ("sj_m_qj", Psj - Pqj),
                   ("aij", Paij), ("aji", Paji), ("g1_ji", g1_ji), ("g_lo", g_lo), ("g_hi", g_hi)]:
        add_scalar(f"C1_{nm}", (g1_ij * pt).expect_off())

    for nm, pt in [("xsi", Px * Psi), ("xsj", Px * Psj), ("xqi", Px * Pqi), ("xqj", Px * Pqj),
                   ("xaij", Px * Paij), ("xaji", Px * Paji),
                   ("x2si", Px * Px * Psi), ("x2sj", Px * Px * Psj),
                   ("x2qi", Px * Px * Pqi), ("x2qj", Px * Px * Pqj),
                   ("x2aij", Px * Px * Paij), ("x2aji", Px * Px * Paji),
                   ("1mx_si", P1mx * Psi), ("1mx_sj", P1mx * Psj),
                   ("1mx_aij", P1mx * Paij), ("1mx_aji", P1mx * Paji),
                   ("x_g1ji", Px * g1_ji), ("1mx_g1ji", P1mx * g1_ji), ("x2_g1ji", Px * Px * g1_ji),
                   ("x_glo", Px * g_lo), ("x_ghi", Px * g_hi),
                   ("1mx_glo", P1mx * g_lo), ("1mx_ghi", P1mx * g_hi)]:
        add_scalar(f"C1x_{nm}", (g1_ij * pt).expect_off())
    add_off_gram("C1_prod_loc_1x", bx2, g1_ij * g1_ji)

    for nm, pt in [("xsi", Px * Psi), ("xsj", Px * Psj), ("xqi", Px * Pqi), ("xqj", Px * Pqj),
                   ("xaij", Px * Paij), ("xaji", Px * Paji),
                   ("1mx_si", P1mx * Psi), ("1mx_sj", P1mx * Psj),
                   ("1mx_qi", P1mx * Pqi), ("1mx_qj", P1mx * Pqj),
                   ("1mx_aij", P1mx * Paij), ("1mx_aji", P1mx * Paji)]:
        add_scalar(f"opx_glo_{nm}", (g_lo * pt).expect_off())
        add_scalar(f"opx_ghi_{nm}", (g_hi * pt).expect_off())
    add_scalar("op_glo_glo_ji", (g_lo * g_lo_ji).expect_off())
    add_scalar("op_ghi_ghi_ji", (g_hi * g_hi_ji).expect_off())
    add_scalar("op_glo_ghi_ji", (g_lo * g_hi_ji).expect_off())

    s_min = (1 - v) / (2 * v)
    s_max = (1 + 2 * v) / (1 - v)
    add_blk("L1_s_ge_smin", 3, sym_mat(3, lambda r, c: S([(g_s[r][c], 1), (g_1sq[r][c], -s_min)])))
    add_blk("L1_s_le_smax", 3, sym_mat(3, lambda r, c: S([(g_1sq[r][c], s_max), (g_s[r][c], -1)])))
    add_scalar("C1_blow_1", S([("m_s", 2 * v / 3), ("d_s", -v), ("m_1", -(1 - v) / 3)]))
    add_scalar("C1_blow_s", S([("m_s2", 2 * v / 3), ("d_s2", -v), ("m_s", -(1 - v) / 3)]))
    add_scalar("C1_blow_q", S([("m_sq", 2 * v / 3), ("d_sq", -v), ("m_q", -(1 - v) / 3)]))

    Ps_lo_i, Ps_hi_i = Psi - P1 * s_min, P1 * s_max - Psi
    Ps_lo_j, Ps_hi_j = Psj - P1 * s_min, P1 * s_max - Psj
    add_off_gram("C1_loc_sbox_ii", bx2, Ps_lo_i * Ps_hi_i)
    add_off_gram("C1_loc_sbox_lo", bx2, Ps_lo_i * Ps_lo_j)
    add_off_gram("C1_loc_sbox_hi", bx2, Ps_hi_i * Ps_hi_j)
    add_off_gram("C1_loc_sbox_lh", bx2, Ps_lo_i * Ps_hi_j)
    add_off_gram("Lo_qiqj_1x",      bx2, Pqi * Pqj)
    add_off_gram("Lo_qi_smqj_1x",   bx2, Pqi * (Psj - Pqj))
    add_off_gram("Lo_smqi_smqj_1x", bx2, (Psi - Pqi) * (Psj - Pqj))

    g2_ij = h_ij * h_ji + (h_ij - h_ji) * Paij - Psj * Paij + (Psj * Psj - Pqj * Pqj) * F(1, 4) * P1mx
    add_scalar("C2_1",   g2_ij.expect_off())
    add_scalar("C2_x",   (Px * g2_ij).expect_off())
    add_scalar("C2_1mx", (P1mx * g2_ij).expect_off())
    add_off_gram("C2_loc_1x",     bx2, g2_ij)
    add_off_gram("C2_loc_1mx_1x", bx2, P1mx * g2_ij)
    add_off_gram("C1_loc_aji_1x",  bx2, g1_ij * Paji)
    add_off_gram("C1_loc_aij_1x",  bx2, g1_ij * Paij)
    add_off_gram("C1_loc_si_1x",   bx2, g1_ij * Psi)
    add_off_gram("C1_loc_sj_1x",   bx2, g1_ij * Psj)
    add_off_gram("C1_loc_qi_1x",   bx2, g1_ij * Pqi)
    add_off_gram("C1_loc_qj_1x",   bx2, g1_ij * Pqj)
    add_off_gram("C1_loc_smqi_1x", bx2, g1_ij * (Psi - Pqi))
    add_off_gram("C1_loc_smqj_1x", bx2, g1_ij * (Psj - Pqj))

    g3_ij = (Ps_p * Ps_p) * P1mx * (v * v) - Pa_p * Pa_p
    add_scalar("C3_1",   g3_ij.expect_off())
    add_scalar("C3_x",   (Px * g3_ij).expect_off())
    add_scalar("C3_1mx", (P1mx * g3_ij).expect_off())
    add_off_gram("C3_loc_1x",     bx2, g3_ij)
    add_off_gram("C3_loc_1mx_1x", bx2, P1mx * g3_ij)

    m00, m01, m11 = Ps_p * P1mx * v, Pa_p, Ps_p * v
    for tag, tw in [("1x", P1), ("x", Px), ("1mx", P1mx)]:
        m4 = [[{}]*4 for _ in range(4)]
        for a in range(2):
            for b in range(a, 2):
                w = tw * bx2[a] * bx2[b]
                set_sym(m4, 2*a,   2*b,   (w * m00).expect_off())
                set_sym(m4, 2*a,   2*b+1, (w * m01).expect_off())
                set_sym(m4, 2*a+1, 2*b,   (w * m01).expect_off())
                set_sym(m4, 2*a+1, 2*b+1, (w * m11).expect_off())
        add_blk(f"C3_LMI_4x4_{tag}", 4, m4)
    for tag, wt in [("1mx", P1mx), ("x1mx", Px * P1mx), ("sp", Ps_p), ("qp", Pq_p),
                    ("ap", Pa_p), ("sp_m_qp", Ps_p - Pq_p), ("g1sym", g1_sym),
                    ("x_sp", Px * Ps_p), ("1mx_sp", P1mx * Ps_p),
                    ("x_ap", Px * Pa_p), ("1mx_ap", P1mx * Pa_p),
                    ("x_g1sym", Px * g1_sym), ("1mx_g1sym", P1mx * g1_sym)]:
        m2 = [[(wt * m00).expect_off(), (wt * m01).expect_off()],
              [(wt * m01).expect_off(), (wt * m11).expect_off()]]
        add_blk(f"C3_LMI_{tag}", 2, m2)

    g4_ij = (Pw * 2 - (Psi * Psi + Pqi * Pqi + Psj * Psj + Pqj * Pqj) * F(1, 2)
             + (Ps_m * Ps_m) * ((1 + 2 * v * v) / 3) + (Psi * Psj) * (2 * v * v))
    add_off_gram("C4_loc_1x",     bx2, g4_ij)
    add_off_gram("C4_loc_x_1x",   bx2, Px * g4_ij)
    add_off_gram("C4_loc_1mx_1x", bx2, P1mx * g4_ij)
    add_scalar("C4_1mx",  (P1mx * g4_ij).expect_off())
    add_scalar("C4_x1mx", (Px * P1mx * g4_ij).expect_off())

    add_scalar("C1_bup0_u", S([("m_1", c_hi / 3), ("o_siaj", -c_lo), ("m_u2", -1)]))
    add_scalar("C1_bup0_z", S([("m_1", c_hi / 3), ("d_s2", -c_lo), ("o_xsisj", -c_lo), ("m_uz", -1)]))
    add_scalar("C1_bup0_y", S([("d_s2", c_hi / 2), ("d_q2", c_hi / 2), ("o_w", c_hi), ("m_sy", -c_lo), ("m_uy", -1)]))

    # Constraint 5 with certified rational lower bound K3_lo <= K3
    K3_lo = exact_k3_lower_bound(24)
    rho_min_lo = 1 - v / K3_lo
    add_scalar("C5_planted_line", S([("o_xa", 3), ("m_1", -rho_min_lo)]))

    # Constraint 6 (exact rational u_iso = 757/1000)
    q_min = (u_iso_frac - v) / (1 - u_iso_frac)
    add_scalar("C6_weighted_polar", S([("m_q", 1), ("m_1", -q_min)]))

    return var_names, equalities, blocks, s_max, K3_lo


def check_psd_exact_ldlt(Z, dim):
    """Exact rational LDL^T PSD check with symmetric pivoting.
    Returns (is_psd, min_pivot_float)."""
    A = [[Z[r][c] for c in range(dim)] for r in range(dim)]
    min_piv = float("inf")
    for k in range(dim):
        # Diagonal pivoting: choose largest diagonal entry among remaining rows
        piv = max(range(k, dim), key=lambda i: A[i][i])
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            for r in range(dim):
                A[r][k], A[r][piv] = A[r][piv], A[r][k]
        d = A[k][k]
        if d < 0:
            return False, float(d)
        min_piv = min(min_piv, float(d))
        if d == 0:
            # Remaining off-diagonal entries in row/col k must be 0
            for i in range(k + 1, dim):
                if A[i][k] != 0:
                    return False, -abs(float(A[i][k]))
            continue
        for i in range(k + 1, dim):
            f = A[i][k] / d
            for j in range(i, dim):
                nv = A[i][j] - f * A[k][j]
                A[i][j] = nv
                A[j][i] = nv
    return True, min_piv


def a_priori_moment_bounds(var_names, s_max):
    """Exact sound upper bounds |y_k| <= M_k for any real qutrit contact tuple satisfying C1..C6.
    Uses: 0 <= x_ij <= 1, 0 <= q_i <= s_i <= s_max, 0 <= a_ij <= s_max, 0 <= t_i, w_ij <= s_max^2,
          0 < pi_i <= 1/3, 0 <= u_i, z_i <= s_max/3, 0 <= y_i <= s_max^2.
    """
    S1 = s_max
    S2 = s_max * s_max
    S3 = S2 * s_max
    S4 = S2 * S2
    bounds = {}
    for nm in var_names:
        if nm == "m_1": bounds[nm] = Fraction(1)
        elif nm in ("m_s", "m_q"): bounds[nm] = S1
        elif nm in ("m_s2", "m_sq", "m_q2"): bounds[nm] = S2
        elif nm in ("m_s3", "m_s2q", "m_sq2", "m_q3"): bounds[nm] = S3
        elif nm == "d_1": bounds[nm] = Fraction(1, 3)
        elif nm in ("d_s", "d_q"): bounds[nm] = S1 / 3
        elif nm in ("d_s2", "d_sq", "d_q2"): bounds[nm] = S2 / 3
        elif nm == "d_t2": bounds[nm] = S4 / 3
        elif nm in ("m_u2", "m_uz", "m_z2"): bounds[nm] = S2
        elif nm in ("m_uy", "m_zy", "m_sy", "m_yq"): bounds[nm] = S3
        elif nm == "m_y2": bounds[nm] = S4
        elif nm in ("o_1", "o_x", "o_x2", "o_x3", "o_x4"): bounds[nm] = Fraction(1)
        elif nm in ("o_s", "o_q", "o_a", "o_xs", "o_xq", "o_xa",
                    "o_x2s", "o_x2q", "o_x2a", "o_x3s", "o_x3q", "o_x3a", "o_x4s"):
            bounds[nm] = S1
        elif nm in ("o_w", "o_xw", "o_x2w", "o_x3w"): bounds[nm] = S2
        elif nm in ("o_sw", "o_qw", "o_aw"): bounds[nm] = S3
        elif nm == "o_w2": bounds[nm] = S4
        else:
            # All remaining o_* degree-2 terms in (s, q, a)
            bounds[nm] = S2
    return bounds


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 -IS verify_flag_sos.py <certificate.json>")
        sys.exit(1)

    cert_path = sys.argv[1]
    with open(cert_path, "r") as f:
        cert = json.load(f)

    v_frac = Fraction(str(cert["v"]))
    u_iso_frac = Fraction(str(cert.get("u_iso", "0.757")))
    print(f"Verifying dual SOS certificate at exact rational v = {v_frac} ({float(v_frac):.12f})")
    print(f"Using exact rational u_iso = {u_iso_frac}")

    var_names, equalities, blocks, s_max, K3_lo = build_exact_model(v_frac, u_iso_frac)
    print(f"Independently reconstructed model: {len(var_names)} vars, {len(equalities)} equalities, {len(blocks)} PSD blocks")
    print(f"Certified K3_lo = {float(K3_lo):.15f} <= (1+sqrt(2/3))/2 (exact rational check passed)")

    # 1. Parse and verify every dual Gram matrix Z_b >= 0 via exact rational LDL^T
    # Use small rational diagonal shift delta_Z = 10^-13 if needed so exact LDL^T is strictly PD.
    delta_Z = Fraction(1, 10**13)
    Z_map = {}
    shifted_blocks = 0
    global_min_piv = float("inf")

    for b_entry in cert["psd_blocks"]:
        bname = b_entry["name"]
        dim = b_entry["dim"]
        if bname not in blocks:
            raise ValueError(f"Unknown PSD block in certificate: {bname}")
        exp_dim, _ = blocks[bname]
        if dim != exp_dim:
            raise ValueError(f"Dimension mismatch for {bname}: {dim} vs {exp_dim}")

        raw = b_entry["Z"]
        # Symmetrize in exact Fraction (limit denominator to 10^12 for fast exact arithmetic)
        Z = [[Fraction(0)] * dim for _ in range(dim)]
        for r in range(dim):
            for c in range(r, dim):
                avg = (Fraction(str(raw[r][c])) + Fraction(str(raw[c][r]))) / 2
                val = avg.limit_denominator(10**15)
                Z[r][c] = val
                Z[c][r] = val

        ok, min_piv = check_psd_exact_ldlt(Z, dim)
        if not ok:
            # Apply minimal rational diagonal shift to absorb JSON decimal rounding
            for shift_exp in (14, 13, 12, 11):
                sh = Fraction(1, 10**shift_exp)
                Z_try = [[Z[r][c] + (sh if r == c else 0) for c in range(dim)] for r in range(dim)]
                ok, min_piv = check_psd_exact_ldlt(Z_try, dim)
                if ok:
                    Z = Z_try
                    shifted_blocks += 1
                    break
            if not ok:
                print(f"[FAIL] PSD block {bname} (dim={dim}) failed exact LDL^T even after +1e-11 shift (min_piv={min_piv:.3e})")
                sys.exit(2)
        global_min_piv = min(global_min_piv, min_piv)
        Z_map[bname] = Z

    print(f"[OK] All {len(Z_map)} dual Gram matrices certified PSD via exact rational LDL^T "
          f"(shifted={shifted_blocks}, min_pivot={global_min_piv:.3e})")

    # 2. Accumulate exact rational gradient g_k = sum_b <A_{b,k}, Z_b>
    g = {nm: Fraction(0) for nm in var_names}
    for bname, Z in Z_map.items():
        dim, mat = blocks[bname]
        for r in range(dim):
            for c in range(dim):
                zrc = Z[r][c]
                if zrc == 0: continue
                for nm, coeff in mat[r][c].items():
                    g[nm] += zrc * coeff

    # 3. Parse equality multipliers lambda (limit denominator to 10^12)
    eq_lams = {}
    for eq_entry in cert["equalities"]:
        eq_lams[eq_entry["name"]] = Fraction(str(eq_entry["lambda"])).limit_denominator(10**15)

    # 4. Compute exact residual r_k = g_k + (E^T lambda)_k and separation = lambda^T d
    r = dict(g)
    sep = Fraction(0)
    for ename, lhs, rhs in equalities:
        lam = eq_lams.get(ename, Fraction(0))
        sep += lam * rhs
        for nm, coeff in lhs.items():
            r[nm] += lam * coeff

    max_res = max(abs(val) for val in r.values())
    worst_var = max(r.keys(), key=lambda k: abs(r[k]))

    # 5. Compute exact a priori error budget sum_k |r_k| M_k
    bounds = a_priori_moment_bounds(var_names, s_max)
    err_budget = sum(abs(r[nm]) * bounds[nm] for nm in var_names)
    net_margin = sep - err_budget

    print(f"Exact rational separation (lambda^T d)      = {float(sep):.10e}")
    print(f"Exact rational max coeff residual max|r_k|  = {float(max_res):.10e} (at {worst_var})")
    print(f"Exact rational a priori error budget        = {float(err_budget):.10e} (s_max={float(s_max):.4f})")
    print(f"Exact rational CERTIFIED NET MARGIN         = {float(net_margin):.10e}")

    if net_margin > 0:
        print(f"\n[VERIFIED] Exact rational proof of infeasibility PASSED at v = {float(v_frac):.9f}!")
        print(f"           For every qutrit contact tuple (n <= 9), 0 <= sum <F_b, Z_b> <= -{float(net_margin):.6e} < 0.")
        sys.exit(0)
    else:
        print("\n[FAIL] Net margin is NOT strictly positive!")
        sys.exit(3)


if __name__ == "__main__":
    main()
