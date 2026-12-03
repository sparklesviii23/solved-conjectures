#!/usr/bin/env python3
"""
Independent, zero-dependency Python 3 contact-tuple generator and soundness
validation suite for the d=3 Qutrit Hesse Flag-SOS SDP engine.

Runnable under: python3 -IS test_real_tuples.py
Exports:        real_moments.json (next to this script)
"""

import cmath
import json
import math
import os
import random
import sys

TOL = 1e-12
K3 = 0.5 * (1.0 + math.sqrt(2.0 / 3.0))
U_ISO = 0.757
V_ALL = [0.55, 0.60, 0.67, 0.75, 0.793128]
V_TABLE = [0.60, 0.67, 0.75, 0.793128]


# =============================================================================
# 3x3 Complex Linear Algebra (Pure Python Standard Library)
# =============================================================================

def mat_zero():
    return [[0j, 0j, 0j], [0j, 0j, 0j], [0j, 0j, 0j]]


def mat_eye():
    return [
        [1.0 + 0j, 0j, 0j],
        [0j, 1.0 + 0j, 0j],
        [0j, 0j, 1.0 + 0j],
    ]


def mat_add(A, B):
    return [[A[r][c] + B[r][c] for c in range(3)] for r in range(3)]


def mat_sub(A, B):
    return [[A[r][c] - B[r][c] for c in range(3)] for r in range(3)]


def mat_scale(s, A):
    return [[s * A[r][c] for c in range(3)] for r in range(3)]


def mat_mul(A, B):
    return [
        [
            A[r][0] * B[0][c] + A[r][1] * B[1][c] + A[r][2] * B[2][c]
            for c in range(3)
        ]
        for r in range(3)
    ]


def mat_dagger(A):
    return [[A[c][r].conjugate() for c in range(3)] for r in range(3)]


def mat_hermitize(A):
    return [[0.5 * (A[r][c] + A[c][r].conjugate()) for c in range(3)] for r in range(3)]


def mat_trace(A):
    return A[0][0] + A[1][1] + A[2][2]


def mat_trace_prod(A, B):
    total = 0j
    for r in range(3):
        for c in range(3):
            total += A[r][c] * B[c][r]
    return total


def mat_frob_sq(A):
    return sum((A[r][c].real ** 2 + A[r][c].imag ** 2) for r in range(3) for c in range(3))


def mat_frob(A):
    return math.sqrt(mat_frob_sq(A))


def vec_norm(v):
    return math.sqrt(sum(x.real ** 2 + x.imag ** 2 for x in v))


def vec_normalize(v):
    nrm = vec_norm(v)
    if nrm == 0.0:
        raise ValueError("Cannot normalize zero vector")
    return [x / nrm for x in v]


def vec_inner(u, v):
    return sum(a.conjugate() * b for a, b in zip(u, v))


def vec_outer(u, v):
    return [[u[r] * v[c].conjugate() for c in range(3)] for r in range(3)]


def mat_vec(A, v):
    return [
        A[r][0] * v[0] + A[r][1] * v[1] + A[r][2] * v[2]
        for r in range(3)
    ]


def proj_from_ket(psi):
    u = vec_normalize(psi)
    return vec_outer(u, u)


def hermitian_eigs_3x3(H):
    """
    Exact eigenvalues (sorted ascending) of a 3x3 Hermitian matrix via
    complex Jacobi rotations — achieves full ~1e-16 precision even at
    exact repeated eigenvalues (unlike Cardano/acos).
    """
    A = [[complex(H[r][c]) for c in range(3)] for r in range(3)]
    for _ in range(50):
        # Find largest off-diagonal entry (p < q)
        p, q, max_off = 0, 1, 0.0
        for r in range(3):
            for c in range(r + 1, 3):
                val = abs(A[r][c])
                if val > max_off:
                    max_off = val
                    p, q = r, c
        if max_off <= 1e-16:
            break
        apq = A[p][q]
        phase = apq / max_off  # |phase| = 1, so phase^* * apq = max_off (real > 0)
        app = A[p][p].real
        aqq = A[q][q].real
        tau = (aqq - app) / (2.0 * max_off)
        if tau >= 0.0:
            t = 1.0 / (tau + math.hypot(1.0, tau))
        else:
            t = -1.0 / (-tau + math.hypot(1.0, tau))
        c = 1.0 / math.hypot(1.0, t)
        s = t * c
        # Unitary G on (p, q): G_pp = c, G_pq = s*phase, G_qp = -s*phase^*, G_qq = c
        # Update A <- G^dagger A G
        # First rows: R <- G^dagger A
        sp = s * phase
        spc = sp.conjugate()
        row_p = [c * A[p][k] - sp * A[q][k] for k in range(3)]
        row_q = [spc * A[p][k] + c * A[q][k] for k in range(3)]
        A[p] = row_p
        A[q] = row_q
        # Then cols: A <- R G
        col_p = [c * A[k][p] - spc * A[k][q] for k in range(3)]
        col_q = [sp * A[k][p] + c * A[k][q] for k in range(3)]
        for k in range(3):
            A[k][p] = col_p[k]
            A[k][q] = col_q[k]
        A[p][q] = 0j
        A[q][p] = 0j
    return sorted([A[0][0].real, A[1][1].real, A[2][2].real])


def lmax_2x2_on_perp(B, psi):
    """Exact max eigenvalue of B restricted to psi^perp via 2x2 Hermitian formula."""
    u1, u2 = orth_basis_perp(psi)
    Bu1 = mat_vec(B, u1)
    Bu2 = mat_vec(B, u2)
    h11 = vec_inner(u1, Bu1).real
    h22 = vec_inner(u2, Bu2).real
    h12 = vec_inner(u1, Bu2)
    half_tr = 0.5 * (h11 + h22)
    half_diff = 0.5 * (h11 - h22)
    rad = math.hypot(half_diff, abs(h12))
    return half_tr + rad


def orth_basis_perp(psi):
    """Return an orthonormal basis (u1, u2) for psi^perp in C^3."""
    e_vecs = [
        [1.0 + 0j, 0j, 0j],
        [0j, 1.0 + 0j, 0j],
        [0j, 0j, 1.0 + 0j],
    ]
    overlaps = [abs(vec_inner(psi, e)) for e in e_vecs]
    idx_order = sorted(range(3), key=lambda k: overlaps[k])
    basis = [vec_normalize(psi)]
    for idx in idx_order:
        v = list(e_vecs[idx])
        for _ in range(2):
            for b in basis:
                ov = vec_inner(b, v)
                v = [v[k] - ov * b[k] for k in range(3)]
        if vec_norm(v) > 1e-8:
            basis.append(vec_normalize(v))
        if len(basis) == 3:
            break
    assert len(basis) == 3
    return basis[1], basis[2]


def bloch_ket_in_e1e2(nx, ny, nz):
    """Unit ket in span{e1, e2} with qubit Bloch vector (nx, ny, nz)."""
    nrm = math.sqrt(nx * nx + ny * ny + nz * nz)
    nx, ny, nz = nx / nrm, ny / nrm, nz / nrm
    cos_half = math.sqrt(max(0.0, 0.5 * (1.0 + nz)))
    sin_half = math.sqrt(max(0.0, 0.5 * (1.0 - nz)))
    phi = math.atan2(ny, nx)
    return [complex(cos_half, 0.0), sin_half * cmath.exp(1j * phi), 0j]


def cross_matrix(n):
    """Skew-symmetric cross-product matrix [n]_x for real 3-vector n."""
    nx, ny, nz = n
    return [
        [0j, complex(-nz, 0.0), complex(ny, 0.0)],
        [complex(nz, 0.0), 0j, complex(-nx, 0.0)],
        [complex(-ny, 0.0), complex(nx, 0.0), 0j],
    ]


def normalize_costs(c_list, A_list):
    """Rescale A_i by a common positive scalar so sum_i (c_i/3) Tr(A_i) = 1."""
    pi_list = [c / 3.0 for c in c_list]
    s_raw = [mat_trace(A).real for A in A_list]
    mean_s = sum(pi * s for pi, s in zip(pi_list, s_raw))
    if mean_s <= 0.0:
        raise ValueError("Non-positive mean trace in normalize_costs")
    scale = 1.0 / mean_s
    return [mat_scale(scale, A) for A in A_list]


# =============================================================================
# Contact Tuple Constructors
# =============================================================================

def build_hesse_sic(alpha=None):
    """
    Qutrit Hesse SIC (n = 9), c_i = 1/3.
    alpha is None -> isotropic A_i = (I - P_i)/2.
    alpha in {0.5, 0.8, 1.0} -> anisotropic on P_i^perp using missing basis R_i.
    """
    w = cmath.exp(2j * math.pi / 3.0)
    inv_sqrt2 = 1.0 / math.sqrt(2.0)
    e_vecs = [
        [1.0 + 0j, 0j, 0j],
        [0j, 1.0 + 0j, 0j],
        [0j, 0j, 1.0 + 0j],
    ]
    psis = []
    missing_idx = []
    for k in range(3):
        wk = w ** k
        psis.append([0j, complex(inv_sqrt2), -wk * inv_sqrt2])
        missing_idx.append(0)
    for k in range(3):
        wk = w ** k
        psis.append([-wk * inv_sqrt2, 0j, complex(inv_sqrt2)])
        missing_idx.append(1)
    for k in range(3):
        wk = w ** k
        psis.append([complex(inv_sqrt2), -wk * inv_sqrt2, 0j])
        missing_idx.append(2)

    c_list = [1.0 / 3.0] * 9
    I3 = mat_eye()
    A_list = []
    for psi, m_idx in zip(psis, missing_idx):
        P = proj_from_ket(psi)
        if alpha is None:
            A = mat_scale(0.5, mat_sub(I3, P))
        else:
            R = proj_from_ket(e_vecs[m_idx])
            Q_rem = mat_sub(mat_sub(I3, P), R)
            A = mat_add(
                mat_scale(0.5 * (1.0 + alpha), R),
                mat_scale(0.5 * (1.0 - alpha), Q_rem),
            )
        A_list.append(mat_hermitize(A))

    A_list = normalize_costs(c_list, A_list)
    name = "hesse_sic_iso" if alpha is None else f"hesse_sic_aniso_a{alpha:.1f}"
    return {
        "name": name,
        "family": "hesse_sic",
        "params": {"alpha": 0.0 if alpha is None else alpha},
        "c": c_list,
        "psis": psis,
        "A": A_list,
    }


def solve_exact_flagged_tet_params():
    """
    Exact algebraic exposing parameters for the flagged qubit tetrahedron at
    v_tet = 0.7984522044713641...
    Maximizes q(S) = g012(S) / (2(S + 1)) where:
      c = 1/2 + 1/(2 sqrt(3)), D = c + 1, B = S - c < 0,
      g012(S) = 1 + B + 1/(6B).
    """
    r3 = 1.0 - math.sqrt(8.0) / 3.0
    c_const = 0.5 + 1.0 / (2.0 * math.sqrt(3.0))
    D = c_const + 1.0
    B_opt = (2.0 - math.sqrt(4.0 + 24.0 * (D - 1.0) * D)) / (12.0 * (D - 1.0))
    S_opt = B_opt + c_const
    g_opt = 1.0 + B_opt + 1.0 / (6.0 * B_opt)
    q_opt = 0.5 * g_opt / (S_opt + 1.0)
    v_tet = 1.0 - 3.0 * q_opt
    f_min = (3.0 * q_opt - r3) / v_tet
    f_max = (S_opt * (1.0 - 4.0 * q_opt) - q_opt) / v_tet
    f_b1 = 0.5 * (f_min + f_max)
    z_b1 = S_opt - f_b1
    return v_tet, v_tet * f_b1, v_tet * z_b1


def build_flagged_tetrahedron(mode="iso"):
    """
    Flagged qubit tetrahedron (n = 5):
      psi_0 = e_3, c_0 = 1.
      psi_1..4 = qubit tetrahedron in span{e_1, e_2}, c_i = 1/2.
    Modes:
      - 'iso': equal-trace isotropic A_i = (I - P_i)/2
      - 'aniso_z1_f0625': A_0 = 1.0 Q, A_i = v_tet (Q - P_i) + 0.0625 P_0 (rescaled)
      - 'exposing_vtet': exact exposing (f, z) at v_tet = 0.7984522044713641...
    """
    psi0 = [0j, 0j, 1.0 + 0j]
    inv_sqrt3 = 1.0 / math.sqrt(3.0)
    bloch_vecs = [
        (inv_sqrt3, inv_sqrt3, inv_sqrt3),
        (inv_sqrt3, -inv_sqrt3, -inv_sqrt3),
        (-inv_sqrt3, inv_sqrt3, -inv_sqrt3),
        (-inv_sqrt3, -inv_sqrt3, inv_sqrt3),
    ]
    psis = [psi0] + [bloch_ket_in_e1e2(*b) for b in bloch_vecs]
    c_list = [1.0, 0.5, 0.5, 0.5, 0.5]
    I3 = mat_eye()
    P_list = [proj_from_ket(psi) for psi in psis]
    P0 = P_list[0]
    Q = mat_sub(I3, P0)

    v_tet, f_exact, z_exact = solve_exact_flagged_tet_params()
    if mode == "iso":
        A_list = [mat_scale(0.5, mat_sub(I3, P)) for P in P_list]
        name = "flagged_tet_iso"
        params = {"mode": "iso"}
    elif mode == "aniso_z1_f0625":
        z_val, f_val = 1.0, 0.0625
        A0 = mat_scale(z_val, Q)
        A_rest = [
            mat_add(mat_scale(v_tet, mat_sub(Q, P)), mat_scale(f_val, P0))
            for P in P_list[1:]
        ]
        A_list = [A0] + A_rest
        name = "flagged_tet_aniso_z1_f0625"
        params = {"mode": mode, "v_tet": v_tet, "z_raw": z_val, "f_raw": f_val}
    elif mode == "exposing_vtet":
        A0 = mat_scale(z_exact, Q)
        A_rest = [
            mat_add(mat_scale(v_tet, mat_sub(Q, P)), mat_scale(f_exact, P0))
            for P in P_list[1:]
        ]
        A_list = [A0] + A_rest
        name = "flagged_tet_exposing_vtet"
        params = {"mode": mode, "v_tet": v_tet, "z_raw": z_exact, "f_raw": f_exact}
    else:
        raise ValueError(f"Unknown mode: {mode}")

    A_list = [mat_hermitize(A) for A in normalize_costs(c_list, A_list)]
    return {
        "name": name,
        "family": "flagged_tetrahedron",
        "params": params,
        "c": c_list,
        "psis": psis,
        "A": A_list,
    }


def build_real_tetrahedral_complex_cost(alpha):
    """
    Real tetrahedral complex-cost family (n = 4):
      n_i in R^3 tetrahedral unit vectors, c_i = 3/4,
      B_i = (I - n_i n_i^T + i alpha [n_i]_x) / 2, s_i = 1.
    """
    inv_sqrt3 = 1.0 / math.sqrt(3.0)
    normals = [
        (inv_sqrt3, inv_sqrt3, inv_sqrt3),
        (inv_sqrt3, -inv_sqrt3, -inv_sqrt3),
        (-inv_sqrt3, inv_sqrt3, -inv_sqrt3),
        (-inv_sqrt3, -inv_sqrt3, inv_sqrt3),
    ]
    psis = [[complex(x, 0.0) for x in n] for n in normals]
    c_list = [0.75] * 4
    I3 = mat_eye()
    A_list = []
    for n, psi in zip(normals, psis):
        P = proj_from_ket(psi)
        C = cross_matrix(n)
        B = mat_scale(0.5, mat_add(mat_sub(I3, P), mat_scale(1j * alpha, C)))
        A_list.append(mat_hermitize(B))

    A_list = normalize_costs(c_list, A_list)
    return {
        "name": f"real_tet_a{alpha:.1f}",
        "family": "real_tetrahedral_complex_cost",
        "params": {"alpha": alpha},
        "c": c_list,
        "psis": psis,
        "A": A_list,
    }


def build_coordinate_pvm(aniso=False):
    """
    Coordinate PVM (n = 3): e_1, e_2, e_3 with c_i = 1.
    """
    psis = [
        [1.0 + 0j, 0j, 0j],
        [0j, 1.0 + 0j, 0j],
        [0j, 0j, 1.0 + 0j],
    ]
    c_list = [1.0, 1.0, 1.0]
    I3 = mat_eye()
    P_list = [proj_from_ket(psi) for psi in psis]
    if not aniso:
        A_list = [mat_scale(0.5, mat_sub(I3, P)) for P in P_list]
        name = "coord_pvm_iso"
        params = {"aniso": False}
    else:
        s_vals = [1.5, 1.0, 0.5]
        A_list = []
        for idx in range(3):
            j1 = (idx + 1) % 3
            j2 = (idx + 2) % 3
            B = mat_add(mat_scale(0.85, P_list[j1]), mat_scale(0.15, P_list[j2]))
            A_list.append(mat_scale(s_vals[idx], B))
        name = "coord_pvm_aniso"
        params = {"aniso": True, "s": s_vals, "lmax": 0.85}

    A_list = [mat_hermitize(A) for A in normalize_costs(c_list, A_list)]
    return {
        "name": name,
        "family": "coordinate_pvm",
        "params": params,
        "c": c_list,
        "psis": psis,
        "A": A_list,
    }


def build_rare_label_stress(eps):
    """
    Rare-label rho -> 1/2 stress family (n = 4, eps in {0.01, 0.001}):
      Label 0: c_0 = eps, psi_0 = e_1, A_0 = |e_2><e_2| (trace 1).
      Labels 1,2: c_1 = c_2 = (2 - eps)/2, p = (1 - eps)/(2 - eps),
                  psi_{1,2} = (sqrt(p), +- sqrt(1 - p), 0),
                  A_j = eps^2 (I_3 - P_j)/2.
      Label 3: c_3 = 1, psi_3 = e_3, A_3 = eps^2 (I_3 - P_3)/2.
      Rescaled so sum pi_i s_i = 1.
    """
    p = (1.0 - eps) / (2.0 - eps)
    sp = math.sqrt(p)
    sq = math.sqrt(1.0 - p)
    psis = [
        [1.0 + 0j, 0j, 0j],
        [complex(sp, 0.0), complex(sq, 0.0), 0j],
        [complex(sp, 0.0), complex(-sq, 0.0), 0j],
        [0j, 0j, 1.0 + 0j],
    ]
    c_list = [eps, 0.5 * (2.0 - eps), 0.5 * (2.0 - eps), 1.0]
    I3 = mat_eye()
    P_list = [proj_from_ket(psi) for psi in psis]
    e2_proj = proj_from_ket([0j, 1.0 + 0j, 0j])
    A0 = e2_proj
    A1 = mat_scale(0.5 * (eps ** 2), mat_sub(I3, P_list[1]))
    A2 = mat_scale(0.5 * (eps ** 2), mat_sub(I3, P_list[2]))
    A3 = mat_scale(0.5 * (eps ** 2), mat_sub(I3, P_list[3]))
    A_list = [mat_hermitize(A) for A in normalize_costs(c_list, [A0, A1, A2, A3])]
    return {
        "name": f"rare_label_eps{eps}",
        "family": "rare_label_stress",
        "params": {"eps": eps, "p": p},
        "c": c_list,
        "psis": psis,
        "A": A_list,
    }


def build_random_parseval_frame(n, instance_idx, rng):
    """
    Exact (machine-precision) random unequal-trace complex Parseval frame in C^3
    with n elements, unequal traces s_i, and random anisotropic PSD costs A_i on P_i^perp.
    """
    while True:
        col_scales = [rng.uniform(0.45, 2.2) for _ in range(n)]
        rows = [
            [
                complex(rng.gauss(0.0, 1.0), rng.gauss(0.0, 1.0)) * col_scales[j]
                for j in range(n)
            ]
            for _ in range(3)
        ]
        ok = True
        for r in range(3):
            for _ in range(2):
                for prev in range(r):
                    ov = sum(rows[prev][j].conjugate() * rows[r][j] for j in range(n))
                    rows[r] = [rows[r][j] - ov * rows[prev][j] for j in range(n)]
            nrm = math.sqrt(sum(x.real ** 2 + x.imag ** 2 for x in rows[r]))
            if nrm < 1e-8:
                ok = False
                break
            rows[r] = [x / nrm for x in rows[r]]
        if not ok:
            continue

        c_list = []
        psis = []
        for j in range(n):
            col = [rows[0][j], rows[1][j], rows[2][j]]
            cj = sum(x.real ** 2 + x.imag ** 2 for x in col)
            c_list.append(cj)
            psis.append([x / math.sqrt(cj) for x in col])

        if min(c_list) > 0.05 and (max(c_list) - min(c_list)) > 0.05:
            break

    s_raw = [rng.uniform(0.3, 2.5) for _ in range(n)]
    A_list = []
    for psi, s_val in zip(psis, s_raw):
        u1, u2 = orth_basis_perp(psi)
        theta = rng.uniform(0.0, 0.5 * math.pi)
        phi = rng.uniform(0.0, 2.0 * math.pi)
        ct, st = math.cos(theta), math.sin(theta)
        ephi = cmath.exp(1j * phi)
        w1 = [ct * u1[k] + st * ephi * u2[k] for k in range(3)]
        w2 = [-st * ephi.conjugate() * u1[k] + ct * u2[k] for k in range(3)]
        lam = rng.uniform(0.55, 0.98)
        B = mat_add(
            mat_scale(lam, vec_outer(w1, w1)),
            mat_scale(1.0 - lam, vec_outer(w2, w2)),
        )
        A_list.append(mat_hermitize(mat_scale(s_val, B)))

    A_list = normalize_costs(c_list, A_list)
    return {
        "name": f"rand_frame_n{n}_{instance_idx}",
        "family": "random_complex_parseval",
        "params": {"n": n, "instance": instance_idx},
        "c": c_list,
        "psis": psis,
        "A": A_list,
    }


# =============================================================================
# Moment Computation, Contraction Verification, and Failure Inequalities
# =============================================================================

def evaluate_tuple(spec):
    name = spec["name"]
    c_list = spec["c"]
    psis = [vec_normalize(psi) for psi in spec["psis"]]
    A_list = spec["A"]
    n = len(c_list)

    I3 = mat_eye()
    I3_over_3 = mat_scale(1.0 / 3.0, I3)

    P_list = [proj_from_ket(psi) for psi in psis]
    pi_list = [c / 3.0 for c in c_list]
    s_list = [mat_trace(A).real for A in A_list]
    mu_list = [pi * s for pi, s in zip(pi_list, s_list)]
    B_list = [mat_scale(1.0 / s, A) for A, s in zip(A_list, s_list)]
    A2_list = [mat_mul(A, A) for A in A_list]
    B2_list = [mat_mul(B, B) for B in B_list]

    # --- Basic Parseval / Orthogonality / PSD Checks ---
    sum_cP = mat_zero()
    for c, P in zip(c_list, P_list):
        sum_cP = mat_add(sum_cP, mat_scale(c, P))
    parseval_err = mat_frob(mat_sub(sum_cP, I3))
    orth_err = max(mat_frob(mat_mul(A, P)) for A, P in zip(A_list, P_list))
    herm_err = max(mat_frob(mat_sub(A, mat_dagger(A))) for A in A_list)
    norm_err = abs(sum(mu_list) - 1.0)
    sum_pi_err = abs(sum(pi_list) - 1.0)

    eigs_A = [hermitian_eigs_3x3(A) for A in A_list]
    eigs_B = [hermitian_eigs_3x3(B) for B in B_list]
    min_eig_A = min(ev[0] for ev in eigs_A)
    lmax_B_list = [ev[2] for ev in eigs_B]
    lmax_crosscheck_err = max(
        abs(lmax - lmax_2x2_on_perp(B, psi))
        for B, psi, lmax in zip(B_list, psis, lmax_B_list)
    )

    # --- 1-body moments ---
    TrB2_list = [mat_trace(B2).real for B2 in B2_list]
    TrA2_list = [mat_trace(A2).real for A2 in A2_list]

    E_pi_s = sum(pi * s for pi, s in zip(pi_list, s_list))
    E_pi_s2 = sum(pi * (s ** 2) for pi, s in zip(pi_list, s_list))
    E_pi_c = sum(pi * c for pi, c in zip(pi_list, c_list))
    E_mu_c = sum(mu * c for mu, c in zip(mu_list, c_list))
    E_pi_TrB2 = sum(pi * tb2 for pi, tb2 in zip(pi_list, TrB2_list))
    E_mu_TrB2 = sum(mu * tb2 for mu, tb2 in zip(mu_list, TrB2_list))
    E_mu_lmaxB = sum(mu * lm for mu, lm in zip(mu_list, lmax_B_list))
    E_pi_s2TrB2 = sum(pi * (s ** 2) * tb2 for pi, s, tb2 in zip(pi_list, s_list, TrB2_list))
    E_pi_TrA2 = sum(pi * ta2 for pi, ta2 in zip(pi_list, TrA2_list))
    s2TrB2_vs_TrA2_err = abs(E_pi_s2TrB2 - E_pi_TrA2)

    # --- Pair matrices (2-body) ---
    x_mat = [[0.0] * n for _ in range(n)]
    a_mat = [[0.0] * n for _ in range(n)]
    e_mat = [[0.0] * n for _ in range(n)]
    q_mat = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            x_mat[i][j] = mat_trace_prod(P_list[i], P_list[j]).real
            a_mat[i][j] = mat_trace_prod(P_list[i], A_list[j]).real
            e_mat[i][j] = mat_trace_prod(P_list[i], A2_list[j]).real
            q_mat[i][j] = mat_trace_prod(B_list[i], B_list[j]).real

    E_pipi_x = 0.0
    F_2 = 0.0
    F_3 = 0.0
    E_pipi_a = 0.0
    E_pipi_e = 0.0
    E_pipi_xa = 0.0
    E_pipi_q = 0.0
    E_mumu_q = 0.0
    for i in range(n):
        for j in range(n):
            w_pp = pi_list[i] * pi_list[j]
            w_mm = mu_list[i] * mu_list[j]
            xij = x_mat[i][j]
            aij = a_mat[i][j]
            eij = e_mat[i][j]
            qij = q_mat[i][j]
            E_pipi_x += w_pp * xij
            F_2 += w_pp * (xij ** 2)
            F_3 += w_pp * (xij ** 3)
            E_pipi_a += w_pp * aij
            E_pipi_e += w_pp * eij
            E_pipi_xa += w_pp * xij * aij
            E_pipi_q += w_pp * qij
            E_mumu_q += w_mm * qij
    rho = 3.0 * E_pipi_xa

    # --- 3-body moments & partial contractions ---
    PP = [[mat_mul(P_list[i], P_list[j]) for j in range(n)] for i in range(n)]
    PA = [[mat_mul(P_list[i], A_list[j]) for j in range(n)] for i in range(n)]
    AA = [[mat_mul(A_list[i], A_list[j]) for j in range(n)] for i in range(n)]

    E_3_PPP = 0j
    E_3_PPA = 0j
    E_3_PAP = 0j
    E_3_PAA = 0j
    E_3_AAA = 0j

    max_partial_PPP_err = 0.0
    max_partial_PAP_err = 0.0
    max_partial_PAA_err = 0.0

    for i in range(n):
        for j in range(n):
            s_ppp = 0j
            s_pap = 0j
            for k in range(n):
                w3 = pi_list[i] * pi_list[j] * pi_list[k]
                t_ppp = mat_trace_prod(PP[i][j], P_list[k])
                t_ppa = mat_trace_prod(PP[i][j], A_list[k])
                t_pap = mat_trace_prod(PA[i][j], P_list[k])
                t_paa = mat_trace_prod(P_list[i], AA[j][k])
                t_aaa = mat_trace_prod(AA[i][j], A_list[k])

                E_3_PPP += w3 * t_ppp
                E_3_PPA += w3 * t_ppa
                E_3_PAP += w3 * t_pap
                E_3_PAA += w3 * t_paa
                E_3_AAA += w3 * t_aaa

                s_ppp += pi_list[k] * t_ppp
                s_pap += pi_list[k] * t_pap

            max_partial_PPP_err = max(max_partial_PPP_err, abs(s_ppp - x_mat[i][j] / 3.0))
            max_partial_PAP_err = max(max_partial_PAP_err, abs(s_pap - a_mat[i][j] / 3.0))

    for j in range(n):
        for k in range(n):
            s_paa = 0j
            for i in range(n):
                s_paa += pi_list[i] * mat_trace_prod(P_list[i], AA[j][k])
            expected = (s_list[j] * s_list[k] * q_mat[j][k]) / 3.0
            max_partial_PAA_err = max(max_partial_PAA_err, abs(s_paa - expected) / max(1.0, abs(expected)))

    # --- Exact Parseval Contraction Identities ---
    contractions = {
        "parseval_F": parseval_err,
        "orth_AP_F": orth_err,
        "herm_A_F": herm_err,
        "norm_sum_mu": norm_err,
        "sum_pi": sum_pi_err,
        "min_eig_A": min_eig_A,
        "lmax_2x2_crosscheck": lmax_crosscheck_err,
        "s2TrB2_vs_TrA2": s2TrB2_vs_TrA2_err,
        "id_E_pipi_x_eq_1_3": abs(E_pipi_x - 1.0 / 3.0),
        "id_E_pipi_a_eq_1_3": abs(E_pipi_a - 1.0 / 3.0),
        "id_E_pipi_e_eq_TrA2_3": abs(E_pipi_e - E_pi_s2TrB2 / 3.0),
        "id_E_3_PPP_eq_1_9": abs(E_3_PPP.real - 1.0 / 9.0),
        "id_E_3_PPP_imag": abs(E_3_PPP.imag),
        "id_E_3_PPA_eq_1_9": abs(E_3_PPA.real - 1.0 / 9.0),
        "id_E_3_PPA_imag": abs(E_3_PPA.imag),
        "id_E_3_PAP_eq_1_9": abs(E_3_PAP.real - 1.0 / 9.0),
        "id_E_3_PAP_imag": abs(E_3_PAP.imag),
        "id_E_3_PAA_eq_mumu_q_3": abs(E_3_PAA.real - E_mumu_q / 3.0),
        "id_E_3_PAA_imag": abs(E_3_PAA.imag),
        "id_E_3_AAA_imag": abs(E_3_AAA.imag),
        "id_partial_PPP": max_partial_PPP_err,
        "id_partial_PAP": max_partial_PAP_err,
        "id_partial_PAA": max_partial_PAA_err,
    }
    max_identity_err = max(
        v_err for k_err, v_err in contractions.items() if k_err != "min_eig_A"
    )
    assert max_identity_err < TOL, (
        f"[{name}] Contraction/Parseval identity failed: max_err={max_identity_err:.3e}, "
        f"details={contractions}"
    )
    assert min_eig_A >= -TOL, f"[{name}] PSD check failed: min_eig_A={min_eig_A:.3e}"

    # --- Precompute traceless cost matrices s_i (B_i - I/3) for Ky Fan Frobenius ---
    M_traceless = [
        mat_scale(s_list[i], mat_sub(B_list[i], I3_over_3)) for i in range(n)
    ]
    kf_frob_sq_mat = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                kf_frob_sq_mat[i][j] = mat_frob_sq(mat_sub(M_traceless[j], M_traceless[i]))

    # --- Evaluate all 6 failure inequalities at each v in V_ALL ---
    failures_by_v = {}
    for v in V_ALL:
        v_key = f"{v:.6g}" if v != 0.793128 else "0.793128"
        c_hi = (1.0 + 2.0 * v) / 3.0
        c_lo = (1.0 - v) / 3.0

        vals_allj = []
        vals_tilt = []
        vals_bin = []
        vals_kf = []

        for i in range(n):
            si = s_list[i]
            for j in range(n):
                if i == j:
                    continue
                sj = s_list[j]
                xij = x_mat[i][j]
                aij = a_mat[i][j]
                aji = a_mat[j][i]
                eij = e_mat[i][j]

                hij = c_hi * sj - c_lo * si
                hji = c_hi * si - c_lo * sj

                vals_allj.append(aij - hij)
                vals_tilt.append((eij - aij * aij) - (hij - aij) * (hji + aij))
                vals_bin.append((aij + aji) ** 2 - (v ** 2) * ((si + sj) ** 2) * (1.0 - xij))
                kf_rhs = (v ** 2) * (2.0 * si * sj + (2.0 / 3.0) * ((si - sj) ** 2))
                vals_kf.append(kf_frob_sq_mat[i][j] - kf_rhs)

        pl_rhs = 1.0 - v / K3
        pl_margin = rho - pl_rhs

        wp_rhs = (1.0 - v) / (2.0 * (1.0 - U_ISO))
        wp_margin = E_mu_lmaxB - wp_rhs

        failures_by_v[v_key] = {
            "v": v,
            "all_j": {
                "min": min(vals_allj),
                "max": max(vals_allj),
                "pass": max(vals_allj) <= TOL,
            },
            "two_plane_tilt": {
                "min": min(vals_tilt),
                "max": max(vals_tilt),
                "pass": max(vals_tilt) <= TOL,
            },
            "binary_spread": {
                "min": min(vals_bin),
                "max": max(vals_bin),
                "pass": max(vals_bin) <= TOL,
            },
            "ky_fan_frob": {
                "min": min(vals_kf),
                "max": max(vals_kf),
                "pass": max(vals_kf) <= TOL,
            },
            "planted_line": {
                "lhs_rho": rho,
                "rhs": pl_rhs,
                "margin": pl_margin,
                "pass": pl_margin >= -TOL,
            },
            "weighted_polar": {
                "lhs_E_mu_lmaxB": E_mu_lmaxB,
                "rhs": wp_rhs,
                "margin": wp_margin,
                "pass": wp_margin >= -TOL,
            },
        }

    return {
        "name": name,
        "family": spec["family"],
        "params": spec["params"],
        "n": n,
        "weights_c": c_list,
        "weights_pi": pi_list,
        "traces_s": s_list,
        "weights_mu": mu_list,
        "verification": {
            "all_passed": True,
            "max_identity_err": max_identity_err,
            "min_eig_A": min_eig_A,
            "details": contractions,
        },
        "moments_0body": {
            "n": n,
            "sum_c": sum(c_list),
            "sum_pi": sum(pi_list),
            "sum_mu": sum(mu_list),
        },
        "moments_1body": {
            "E_pi_s": E_pi_s,
            "E_pi_s2": E_pi_s2,
            "E_pi_c": E_pi_c,
            "E_mu_c": E_mu_c,
            "E_pi_TrB2": E_pi_TrB2,
            "E_mu_TrB2": E_mu_TrB2,
            "E_mu_lmaxB": E_mu_lmaxB,
            "E_pi_s2TrB2": E_pi_s2TrB2,
        },
        "moments_2body": {
            "E_pipi_x": E_pipi_x,
            "F_2": F_2,
            "F_3": F_3,
            "E_pipi_a": E_pipi_a,
            "E_pipi_e": E_pipi_e,
            "rho": rho,
            "E_pipi_q": E_pipi_q,
            "E_mumu_q": E_mumu_q,
        },
        "moments_3body": {
            "E_3_ReTrPPP": E_3_PPP.real,
            "E_3_TrPPA": E_3_PPA.real,
            "E_3_ReTrPAP": E_3_PAP.real,
            "E_3_TrPAA": E_3_PAA.real,
            "E_3_TrAAA": E_3_AAA.real,
        },
        "failure_inequalities": failures_by_v,
    }


def generate_all_tuples():
    tuples = []
    # 1. Qutrit Hesse SIC (n = 9): isotropic + anisotropic (0.5, 0.8, 1.0)
    tuples.append(build_hesse_sic(alpha=None))
    for alpha in [0.5, 0.8, 1.0]:
        tuples.append(build_hesse_sic(alpha=alpha))

    # 2. Flagged qubit tetrahedron (n = 5): equal-trace iso, z=1/f=0.0625, exact exposing v_tet
    tuples.append(build_flagged_tetrahedron(mode="iso"))
    tuples.append(build_flagged_tetrahedron(mode="aniso_z1_f0625"))
    tuples.append(build_flagged_tetrahedron(mode="exposing_vtet"))

    # 3. Real tetrahedral complex-cost family (n = 4): alpha in {0.0, 0.3, 0.5, 0.7, 1.0}
    for alpha in [0.0, 0.3, 0.5, 0.7, 1.0]:
        tuples.append(build_real_tetrahedral_complex_cost(alpha))

    # 4. Coordinate PVM (n = 3): isotropic + anisotropic
    tuples.append(build_coordinate_pvm(aniso=False))
    tuples.append(build_coordinate_pvm(aniso=True))

    # 5. Rare-label rho -> 1/2 stress family (n = 4): eps = 0.01, 0.001
    for eps in [0.01, 0.001]:
        tuples.append(build_rare_label_stress(eps))

    # 6. 12 random unequal-trace complex Parseval frames (n = 4..9, two per n)
    rng = random.Random(20261129)
    for n in [4, 5, 6, 7, 8, 9]:
        for inst in [1, 2]:
            tuples.append(build_random_parseval_frame(n, inst, rng))

    return tuples


def format_pass_code(fdict):
    """6-char compact code: P = PASS (inequality holds), . = FAIL (violated)."""
    keys = [
        "all_j",
        "two_plane_tilt",
        "binary_spread",
        "ky_fan_frob",
        "planted_line",
        "weighted_polar",
    ]
    return "".join("P" if fdict[k]["pass"] else "." for k in keys)


def main():
    specs = generate_all_tuples()
    results = [evaluate_tuple(spec) for spec in specs]

    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "real_moments.json")
    payload = {
        "metadata": {
            "d": 3,
            "num_tuples": len(results),
            "tol": TOL,
            "K_3": K3,
            "u_iso": U_ISO,
            "v_grid": V_ALL,
            "inequality_order": [
                "all_j",
                "two_plane_tilt",
                "binary_spread",
                "ky_fan_frob",
                "planted_line",
                "weighted_polar",
            ],
            "note": (
                "pass=True means the failure inequality holds (that basis family fails to "
                "certify simulability at v); pass=False means violated (certified ruled out at v)."
            ),
        },
        "tuples": results,
    }
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)

    global_max_err = max(r["verification"]["max_identity_err"] for r in results)
    global_min_eig = min(r["verification"]["min_eig_A"] for r in results)

    print("=" * 116)
    print(f"REAL CONTACT-TUPLE SOUNDNESS SUITE (d = 3, {len(results)} tuples, pure stdlib python3 -IS)")
    print(f"ALL Parseval, Orthogonality, PSD & 0/1/2/3-body Contraction Checks PASSED (< {TOL:.0e})")
    print(f"  Global max Parseval/contraction error : {global_max_err:.3e}")
    print(f"  Global min eigenvalue of A_i          : {global_min_eig:.3e}")
    print(f"  Exported JSON                         : {out_path}")
    print("=" * 116)
    print("Failure-inequality 6-bit code [1:all-j, 2:2-plane-tilt, 3:bin-spread, 4:KyFan-Frob, 5:planted-line, 6:wt-polar]")
    print("  P = inequality holds (survives / fails to be simulated), . = inequality violated (ruled out at v)")
    print("-" * 116)
    hdr = (
        f"{'Tuple':<27} {'n':>2} {'max_err':>9} {'m1':>6} {'rho':>7} {'lmax':>6} "
        f"{'F2':>6} {'v=0.60':>8} {'v=0.67':>8} {'v=0.75':>8} {'v=.7931':>8}"
    )
    print(hdr)
    print("-" * 116)
    for r in results:
        m1 = r["moments_1body"]["E_mu_c"]
        rho = r["moments_2body"]["rho"]
        lmax = r["moments_1body"]["E_mu_lmaxB"]
        f2 = r["moments_2body"]["F_2"]
        merr = r["verification"]["max_identity_err"]
        c60 = format_pass_code(r["failure_inequalities"]["0.6"])
        c67 = format_pass_code(r["failure_inequalities"]["0.67"])
        c75 = format_pass_code(r["failure_inequalities"]["0.75"])
        c79 = format_pass_code(r["failure_inequalities"]["0.793128"])
        print(
            f"{r['name']:<27} {r['n']:>2d} {merr:>9.2e} {m1:>6.3f} {rho:>7.4f} {lmax:>6.3f} "
            f"{f2:>6.3f} {c60:>8} {c67:>8} {c75:>8} {c79:>8}"
        )
    print("-" * 116)

    print("Tuples surviving ALL 6 failure inequalities simultaneously:")
    for v in V_ALL:
        v_key = f"{v:.6g}" if v != 0.793128 else "0.793128"
        survivors = [
            r["name"]
            for r in results
            if format_pass_code(r["failure_inequalities"][v_key]) == "PPPPPP"
        ]
        print(f"  v = {v_key:<8} : {len(survivors):>2d} / {len(results)}  {survivors}")


if __name__ == "__main__":
    main()
