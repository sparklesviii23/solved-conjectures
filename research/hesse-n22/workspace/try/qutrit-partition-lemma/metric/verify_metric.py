"""Rational residual proof for the eta=1/5, power-one matrix metric."""
from fractions import Fraction as F
import gzip
import importlib.util
import json
from pathlib import Path


def explicit_core():
    try:
        import verify_triple_specific
        return verify_triple_specific
    except ModuleNotFoundError as error:
        if error.name != "verify_triple_specific":
            raise
    path = Path(__file__).resolve().parents[1] / "explicit/verify_triple_specific.py"
    spec = importlib.util.spec_from_file_location("verify_triple_specific", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BASE = explicit_core()
R = BASE.R
I, ZERO, NOISE = BASE.I, BASE.ZERO, BASE.NOISE
TRIPLES = BASE.TRIPLES


def approx_polar(frame, roots, eps):
    X0 = []
    ray_error = []
    denominator = 10**34
    for row in frame["rays"]:
        ray = R.from_tokens(row, frame["rays_denom"])
        sq_norm = R.inner(ray, ray).re
        length = R.sqrt_down(sq_norm, denom=denominator)
        BASE.require(length > F(1, 2), "ray normalization")
        X0.append([z / length for z in ray])
        ray_error.append(2 * eps + F(2, denominator))
    b = F(1, 12000)
    proposal_denom = 10**32
    BASE.require(len(roots) == len(TRIPLES), "metric root count")
    centers = []
    error_max = F(0)
    for triple, encoded in zip(TRIPLES, roots):
        X = [X0[i] for i in triple]
        perturbation = sum(ray_error[i] for i in triple)
        BASE.require(R.frob_up(X) < 2, "nominal ray norm")
        B = BASE.decode(encoded, proposal_denom)
        R.positive_definite(R.sub(B, R.scale(b, I)))
        residual = R.frob_up(R.sub(R.dot(X, R.dagger(X)), R.dot(B, B))) + 4 * perturbation
        unitary_error = residual / b**2 + perturbation / b
        local_error = (2 + unitary_error) * unitary_error + F(3, proposal_denom)
        error_max = max(error_max, local_error)
        centers.append([
            BASE.sphere_round([[a * b.conj() for b in u] for a in u], proposal_denom)
            for u in R.dot(R.invert(B), X)
        ])
    return centers, error_max


def project_triple(matrices):
    traceless = [R.sub(A, R.scale(R.trace(A).re / 3, I)) for A in matrices]
    mean = R.scale(F(1, 3), R.matrix_sum(traceless))
    return [R.sub(A, mean) for A in traceless]


def tuple_norm(matrices):
    return R.sqrt_up(sum(z.abs2() for A in matrices for row in A for z in row))


def verify():
    path = Path(__file__).with_name("metric-certificate.json.gz")
    data = json.loads(gzip.decompress(__loader__.get_data(str(path))))
    frame = data["frame"]
    P0, eps_P = R.frame_certificate(frame)
    m0 = BASE.masses_of(P0, eps_P)
    eps_m = 100000 * eps_P
    polar, eps_polar = approx_polar(frame, data["roots"], eps_P)
    BASE.require(eps_polar < F(1, 10**12), "metric polar enclosure")

    denominator = 10**13
    BASE.require(len(data["potentials"]) == 8 and len(data["slots"]) == 252,
                 "metric proposal dimensions")
    Y = [BASE.decode(row, denominator) for row in data["potentials"]] + [ZERO]
    BASE.require(all(R.trace(A).re == 0 for A in Y), "metric potential trace")
    X = [
        BASE.locally_normalize([BASE.decode(A, denominator) for A in data["slots"][3*j:3*j+3]])
        for j in range(84)
    ]

    local_residual = F(0)
    for triple, block, P in zip(TRIPLES, X, polar):
        stationarity = []
        for i, candidate, projector in zip(triple, block, P):
            R.positive_definite(candidate)
            Q = R.add(R.scale(F(4, 5), projector), R.scale(F(1, 5), NOISE))
            G = R.add(R.scale(15, I), R.scale(F(15, 13) - 15, projector))
            H = R.sub(candidate, Q)
            BASE.require(R.frob_up(H) < 3, "metric proposal correction norm")
            stationarity.append(R.sub(R.dot(R.dot(G, H), G), Y[i]))
        local_residual = max(local_residual, tuple_norm(project_triple(stationarity)))

    # The Frobenius error in each stationarity term is at most
    # [225*(4/5) + (15+16)*14*3] eps_polar <= 1500 eps_polar.
    # Three terms, followed by orthogonal projection, cost < 3000 eps_polar.
    local_residual += 3000 * eps_polar

    marginal_residual = F(0)
    for i in range(8):
        computed = R.matrix_sum(
            R.scale(m0[T], row[T.index(i)]) for T, row in zip(TRIPLES, X) if i in T
        )
        target = R.add(R.scale(F(3, 4), P0[i]), R.scale(F(1, 4), NOISE))
        marginal_residual = max(marginal_residual, R.frob_up(R.sub(computed, target)))
    marginal_residual += 28 * eps_m + 2 * eps_P

    laplacian_bound = R.inf_norm(BASE.inverse_laplacian(m0))
    eta = 80 * eps_m * laplacian_bound
    BASE.require(eta < F(1, 2), "metric pinned Laplacian inverse enclosure")
    exact_inverse_bound = laplacian_bound / (1 - eta)
    error = local_residual + 675 * exact_inverse_bound * (marginal_residual + local_residual)
    BASE.require(error < F(1, 10000), "metric solution enclosure")
    floor = F(1, 125)
    for block in X:
        for A in block:
            R.positive_definite(R.sub(A, R.scale(floor + error, I)))
    print("matrix metric: eta=1/5, power 1 gives exact two-pair normalized PSD slack > 1/125")
    print("matrix metric: certified solution enclosure radius < 1/10000")


if __name__ == "__main__":
    verify()
