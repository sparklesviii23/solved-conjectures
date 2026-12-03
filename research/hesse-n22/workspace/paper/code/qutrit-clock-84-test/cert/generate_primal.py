"""Produce candidate rational records for independent verification.

The numerical fit requires NumPy and SciPy. Neither is used by the verifier.
"""

import argparse
from fractions import Fraction
import gzip
from itertools import combinations
import json
from pathlib import Path

import numpy as np
from scipy.linalg import qr, schur
from scipy.optimize import linprog
from scipy.sparse import lil_matrix

from verify_primal import F, final_bounds, frame_certificate, verify_data


DENOM = 10**14
TRIPLES = list(combinations(range(9), 3))


def coords(A):
    return np.array([A[0, 0].real, A[1, 1].real, A[2, 2].real,
                     A[0, 1].real, A[0, 1].imag, A[0, 2].real, A[0, 2].imag,
                     A[1, 2].real, A[1, 2].imag])


def quantize(array):
    return np.rint(np.stack((array.real, array.imag), axis=-1)*DENOM).astype(np.int64).tolist()


def simplex(values):
    values = np.maximum(values, 0)
    if not np.sum(values):
        return [DENOM]+[0]*(len(values)-1)
    quotas = values * (DENOM / np.sum(values))
    counts = np.floor(quotas).astype(np.int64)
    order = np.argsort(quotas - counts)
    deficit = int(DENOM - np.sum(counts))
    if deficit > 0:
        counts[order[-deficit:]] += 1
    if deficit < 0:
        positive = [index for index in order if counts[index] > 0]
        counts[positive[:-deficit]] -= 1
    assert np.sum(counts) == DENOM and np.all(counts >= 0)
    return counts.tolist()


def clocks(P, cutoff, real_frame):
    omega = (-1 + 1j*np.sqrt(3))/2
    I = np.eye(3)
    result = []
    for triple in TRIPLES:
        i, j, k = triple
        C = P[i] + omega.conjugate()*P[j] + omega*P[k]
        L, values, Rh = np.linalg.svd(C)
        U = L @ Rh
        triangular, vectors = schur(U, output="complex")
        eigenvalues = np.diag(triangular)
        if real_frame:
            for j, z in enumerate(vectors.T):
                peak = z[np.argmax(np.abs(z))]
                aligned = z*np.conjugate(peak)/np.abs(peak)
                vectors[:,j] = aligned.real
        gap = min(abs(a-b) for a, b in combinations(eigenvalues, 2))
        sigma = values[-1]
        if min(gap, sigma) < cutoff:
            continue
        phases = [1, -1, 1j, -1j]
        phase = max(range(4), key=lambda j: min(abs(eigenvalues+phases[j])))
        scaled = U/phases[phase]
        S = np.linalg.solve((scaled+I).T, (scaled-I).T).T
        S = (S-S.conj().T)/2
        result.append({
            "triple": list(triple),
            "phase": phase,
            "cayley": quantize(S),
            "sigma": str(Fraction(int(sigma*0.5*10**13), 10**13)),
            "vectors": quantize(vectors.T[:2]),
            "eigenvalues": quantize(eigenvalues),
            "cols": [coords(np.outer(z, z.conj())) for z in vectors.T],
            "stability": min(gap, sigma),
        })
    return result


def contrast_location(name, P):
    if "near-singular" not in name.lower():
        return None
    omega = np.exp(2j*np.pi/3)
    contrasts = [P[i] + omega.conj()*P[j] + omega*P[k] for i, j, k in TRIPLES]
    _, values, Rh = np.linalg.svd(contrasts)
    k = np.argmin(values[:,-1])
    least_value = values[k,-1]
    threshold = 10.0**(-np.floor(-np.log10(2*least_value)))
    if "full-rank" not in name.lower():
        threshold = max(threshold, 1e-7)
    return {
        "triple": list(TRIPLES[k]),
        "direction": quantize(Rh[k,-1,:].conj()),
        "threshold": str(threshold),
        "full_rank": "full-rank" in name.lower(),
    }


def fit(P, data):
    n = len(data)
    I = np.eye(3)
    A = lil_matrix((73+3*n, 28*n+1))
    rhs = np.zeros(A.shape[0])
    A[0, :28*n:28] = 1
    rhs[0] = 1
    for i in range(8):
        rows = slice(1+9*i, 10+9*i)
        A[rows, -1] = -coords(P[i]/3-I/9)[:, None]
        rhs[rows] = coords(I/9)
        for b, row in enumerate(data):
            for j in range(3):
                A[rows, b*28+1+9*j+i] = row["cols"][j][:, None]
    for b in range(n):
        for j in range(3):
            ix = 73+3*b+j
            A[ix, 28*b] = -1
            A[ix, 28*b+1+9*j:28*b+10+9*j] = 1
    objective = np.zeros(A.shape[1])
    objective[-1] = -1
    lp = linprog(objective, A_eq=A.tocsc(), b_eq=rhs,
                 bounds=[(0, None)]*(A.shape[1]-1)+[(0, 1)], method="highs",
                 options={"primal_feasibility_tolerance":1e-10,
                          "dual_feasibility_tolerance":1e-10})
    if not lp.success:
        raise RuntimeError(lp.message)
    return lp.x[-1], lp.x[:-1].reshape((n, 28))


def build_case(name, rays, cutoff, exact_hesse=False, exact_center=None):
    rays = np.array(rays, dtype=complex)
    rays /= np.linalg.norm(rays, axis=1)[:, None]
    P = [np.outer(z,z.conj()) for z in rays]
    real_frame = not np.any(rays.imag)
    axes = [0, 1, 2, 3, 5, 7] if real_frame else list(range(9))
    library = clocks(P, cutoff, real_frame)
    h, x = fit(P, library)
    if h <= .75:
        raise ValueError("fit yields {}".format(h))

    # Stronger clocks for the inverse used in the local correction.
    eligible = [(i, j, vec) for i, row in enumerate(library)
                if row["stability"] >= max(0.025, cutoff) for j, vec in enumerate(row["cols"])]
    _, _, pivots = qr(np.array([vec[axes] for _, _, vec in eligible]).T, pivoting=True)
    chosen = [(eligible[p][0], eligible[p][1]) for p in pivots[:len(axes)]]
    retained = [i for i in range(len(library)) if x[i,0] > 1e-13 or any(i == b for b, _ in chosen)]
    weights = simplex(x[retained,0])
    rows = []
    for i, weight in zip(retained, weights):
        row = {key: value for key, value in library[i].items() if key not in ["cols", "stability"]}
        row["weight"] = weight
        row["responses"] = ([simplex(vector) for vector in x[i,1:].reshape((3,9))]
                            if weight > 0 else [[DENOM]+[0]*8 for _ in range(3)])
        rows.append(row)

    data = {
        "name": name,
        "exact_hesse": exact_hesse,
        "real": bool(real_frame),
        "binary_radius": "1/100" if real_frame else None,
        "denom": DENOM,
        "rays": quantize(rays),
        "visibility": str(Fraction(int(h*10**11), 10**11)),
        "reserve": [(retained.index(b), j) for b, j in chosen],
        "clocks": rows,
    }
    location = contrast_location(name, P)
    if location:
        data["contrast_location"] = location
    print(f"{name}: numerical restricted fit {h:.12f}, cutoff {cutoff}, {len(rows)} bases", flush=True)
    if exact_center:
        data.update(rays=exact_center["rays"], rays_denom=exact_center.get("rays_denom", exact_center["denom"]),
                    center_radius=exact_center["center_radius"])
        P_exact, center_error = frame_certificate(data)
    else:
        for exponent in range(14, 5, -1):
            data["center_radius"] = "1e-{}".format(exponent)
            try:
                P_exact, center_error = frame_certificate(data)
                break
            except AssertionError:
                continue
        else:
            raise ValueError("Could not enclose a true Parseval center")
    for margin in (1e-6, 1e-5, 1e-4, 1e-3, 0.005, 0.01, 0.02, 0.05):
        data["center_visibility"] = str(Fraction(int((h-margin)*10**6), 10**6))
        try:
            final_bounds(data, P_exact, center_error, F(0), F(data["center_visibility"]))
            break
        except AssertionError:
            if margin == 0.05:
                raise
    for exponent in range(2, 17):
        data["ball_radius"] = "1e-{}".format(exponent)
        try:
            final_bounds(data, P_exact, center_error, F(data["ball_radius"]), F(3, 4))
            verify_data(data)
            return data
        except AssertionError:
            if exponent == 16:
                raise
    raise ValueError("Could not certify a ball")


def hesse():
    omega = np.exp(2j*np.pi/3)
    return np.array([np.roll([0, 1, -omega**k], j) for j in range(3) for k in range(3)])


def load_rays(path):
    data = json.loads(path.read_text())
    if isinstance(data, dict):
        data = data.get("rays", data.get("rays_ri"))
    array = np.array(data)
    if array.ndim == 3 and array.shape[-1] == 2:
        array = array[...,0] + 1j*array[...,1]
    return array if array.shape == (9,3) else array.T


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", nargs="+", help="hesse, or NAME=PATH to encoded ray array")
    parser.add_argument("--cutoff", default=0.002, type=float)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("primal.json.gz"))
    args = parser.parse_args()
    cases = []
    for item in args.inputs:
        if item == "hesse":
            cases.append(build_case("Hesse SIC", hesse(), args.cutoff, exact_hesse=True))
        else:
            name, path = item.split("=", 1)
            source = Path(path)
            if source.suffix == ".gz":
                center = json.loads(gzip.decompress(source.read_bytes()))
                tokens = np.array(center["rays"])
                nominal_rays = (tokens[...,0] + 1j*tokens[...,1])/center.get("rays_denom", center["denom"])
                cases.append(build_case(name, nominal_rays, args.cutoff, exact_center=center))
            else:
                cases.append(build_case(name, load_rays(source), args.cutoff))
    args.output.write_bytes(gzip.compress(json.dumps(cases, separators=(",", ":")).encode(), mtime=0))


if __name__ == "__main__":
    main()
