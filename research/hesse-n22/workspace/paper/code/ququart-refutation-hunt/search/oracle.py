"""Column generation for projective simulability (numerical, dimensions 3 and 4)."""
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

import numpy as np
from scipy.optimize import linprog


@dataclass
class Separation:
    detected_support: float
    support_majorant: float
    bases: np.ndarray
    labels: np.ndarray
    scores: np.ndarray
    patterns_screened: int
    patterns_optimized: int


@dataclass
class Result:
    visibility: float
    witness: np.ndarray
    detected_support: float
    support_majorant: float
    support_offset: float
    status: str
    iterations: int
    primal_residual: float
    weights: np.ndarray
    bases: np.ndarray
    labels: np.ndarray
    history: list

    @property
    def support_estimate(self):
        if self.status == 'projective':
            return 1.
        return self.detected_support - self.support_offset

    @property
    def majorant_visibility(self):
        if self.status == 'projective':
            return 1.
        return self.support_majorant - self.support_offset


def outer(vectors):
    return vectors[..., :, None] * vectors[..., None, :].conj()


def haar(rng, count, d):
    shape = (count, d, d)
    basis, triangular = np.linalg.qr(rng.normal(size=shape) + 1j * rng.normal(size=shape))
    diagonal = np.diagonal(triangular, axis1=-2, axis2=-1)
    return basis * (diagonal / abs(diagonal))[:, None, :]


def encode(matrices):
    d = matrices.shape[-1]
    i, j = np.triu_indices(d, 1)
    upper = np.sqrt(2) * matrices[..., i, j]
    return np.concatenate((matrices.diagonal(axis1=-2, axis2=-1).real, upper.real, upper.imag), axis=-1)


def decode(coords, d):
    i, j = np.triu_indices(d, 1)
    matrices = np.zeros((*coords.shape[:-1], d, d), dtype=complex)
    matrices[..., np.arange(d), np.arange(d)] = coords[..., :d]
    matrices[..., i, j] = (coords[..., d:d + len(i)] + 1j * coords[..., d + len(i):]) / np.sqrt(2)
    matrices[..., j, i] = matrices[..., i, j].conj()
    return matrices


def column_vectors(bases, labels, n):
    count, d, _ = bases.shape
    parts = encode(outer(bases.swapaxes(-1, -2)))
    columns = np.zeros((count, n, d * d))
    np.add.at(columns, (np.arange(count)[:, None], labels), parts)
    return columns[:, :-1].reshape(count, (n - 1) * d * d)


def assign(witness, bases):
    by_column = np.einsum('bik,aij,bjk->bak', bases.conj(), witness, bases, optimize=True).real
    return by_column.argmax(axis=1)


def scores(witness, bases, labels):
    return np.einsum('bik,bkij,bjk->b', bases.conj(), witness[labels], bases, optimize=True).real


def ascend(witness, bases, labels, sweeps, reassign=False):
    """Maximize each two-column rotation exactly, in simultaneous batches."""
    bases = np.array(bases, copy=True)
    d = bases.shape[-1]
    choices = tuple(combinations(range(d), 2))
    for sweep in range(sweeps):
        if reassign:
            labels = assign(witness, bases)
        if sweep == 0 or reassign:
            differences = [witness[labels[:, i]] - witness[labels[:, j]] for i, j in choices]
        for (i, j), difference in zip(choices, differences):
            left, right = bases[:, :, i].copy(), bases[:, :, j].copy()
            dleft = np.einsum('bij,bj->bi', difference, left)
            dright = np.einsum('bij,bj->bi', difference, right)
            delta = (np.einsum('bi,bi->b', left.conj(), dleft)
                     - np.einsum('bi,bi->b', right.conj(), dright)).real
            cross = np.einsum('bi,bi->b', right.conj(), dleft)
            magnitude = abs(cross)
            phase = np.ones_like(cross)
            np.divide(cross, magnitude, out=phase, where=magnitude > 0)
            angle = .5 * np.arctan2(2 * magnitude, delta)
            cos = np.cos(angle)[:, None]
            sin = (phase * np.sin(angle))[:, None]
            bases[:, :, i] = cos * left + sin * right
            bases[:, :, j] = -sin.conj() * left + cos * right
    if reassign:
        labels = assign(witness, bases)
    return bases, labels


def binaries(witness):
    d = witness.shape[-1]
    a, b = np.triu_indices(len(witness), 1)
    eig, vectors = np.linalg.eigh(witness[a] - witness[b])
    trace = np.trace(witness, axis1=-2, axis2=-1).real
    arrays = [np.broadcast_to(np.eye(d), (len(trace), d, d))]
    labels = [np.broadcast_to(np.arange(len(trace))[:, None], (len(trace), d))]
    values = [trace]
    for k in range(1, d):
        arrays.append(vectors)
        labels.append(np.where(np.arange(d)[None, :] >= d - k, a[:, None], b[:, None]))
        values.append(trace[b] + eig[:, -k:].sum(axis=1))
    return np.concatenate(arrays), np.concatenate(labels), np.concatenate(values)


@lru_cache(maxsize=None)
def many_label_patterns(n, d):
    patterns = [p for p in combinations_with_replacement(range(n), d) if len(set(p)) >= 3]
    return np.asarray(patterns, dtype=int).reshape(-1, d)


def pattern_bound(witness, labels):
    """Sum contrast Ky Fan bounds over distinct labels, minimizing over references."""
    n, d, _ = witness.shape
    eig = np.linalg.eigvalsh(witness[None, :] - witness[:, None])
    ky_fan = np.concatenate((np.zeros((n, n, 1)), np.cumsum(eig[..., ::-1], axis=-1)), axis=-1)
    multiplicity = np.sum(labels[:, :, None] == labels[:, None, :], axis=-1)
    first_occurrence = np.ones_like(labels, dtype=bool)
    first_occurrence[:, 1:] = labels[:, 1:] != labels[:, :-1]
    total = np.sum(ky_fan[:, labels, multiplicity] * first_occurrence[None, :], axis=-1)
    trace = np.trace(witness, axis1=-2, axis2=-1).real
    return np.min(total + trace[:, None], axis=0)


def polar_starts(witness, labels, rng, restarts):
    rays = np.linalg.eigh(witness)[1][:, :, -1]
    left, _, right = np.linalg.svd(rays[labels].swapaxes(-1, -2))
    d = labels.shape[-1]
    bases = [left @ right]
    for start in range(1, restarts):
        if start == 1:
            bases.append(haar(rng, len(labels), d))
        else:
            jitter = rng.normal(size=bases[0].shape) + 1j * rng.normal(size=bases[0].shape)
            left, _, right = np.linalg.svd(bases[0] + jitter * (.16 + (start % 4) * .18))
            bases.append(left @ right)
    return np.concatenate(bases), np.tile(labels, (restarts, 1))


def separate(witness, *, seed=0, restarts=3, sweeps=16, max_patterns=384,
             random_bases=128, incumbent=None, starts=None):
    """Search every binary exactly, and Givens-optimize promising higher patterns.

    Pattern pruning uses an upper bound in exact arithmetic. Returned evaluations
    use floating point. A missed direction can make detected_support too small.
    """
    rng = np.random.default_rng(seed)
    n, d, _ = witness.shape
    bases, labels, values = binaries(witness)
    all_bases, all_labels, all_values = [bases], [labels], [values]
    greedy_starts = haar(rng, random_bases, d)
    if starts is not None:
        greedy_starts = np.concatenate((greedy_starts, starts))
    if len(greedy_starts):
        greedy, greedy_labels = ascend(witness, greedy_starts, None, sweeps, reassign=True)
        all_bases.append(greedy)
        all_labels.append(greedy_labels)
        all_values.append(scores(witness, greedy, greedy_labels))
    labels = many_label_patterns(n, d)
    upper = pattern_bound(witness, labels)
    seen = max(max(part) for part in all_values)
    cutoff = seen if incumbent is None else incumbent
    eligible = np.flatnonzero(upper > cutoff - 1e-10)
    order = eligible[np.argsort(upper[eligible])[::-1]]
    if max_patterns is not None:
        order = order[:max_patterns]
    if len(order):
        pattern_bases, pattern_labels = polar_starts(witness, labels[order], rng, restarts)
        pattern_bases, pattern_labels = ascend(witness, pattern_bases, pattern_labels, sweeps)
        all_bases.append(pattern_bases)
        all_labels.append(pattern_labels)
        all_values.append(scores(witness, pattern_bases, pattern_labels))
    # When no known upper bound is tight, this value can be very loose.
    return Separation(max(max(part) for part in all_values), max(max(values), np.max(upper, initial=-np.inf)),
                      np.concatenate(all_bases), np.concatenate(all_labels), np.concatenate(all_values),
                      len(labels) - len(eligible), len(order))


def initial_columns(effects):
    n, d, _ = effects.shape
    bases, labels, _ = binaries(effects)
    coordinate = np.eye(d, dtype=complex)
    directions = [*coordinate]
    for i, j in combinations(range(d), 2):
        directions.append((coordinate[i] + coordinate[j]) / np.sqrt(2))
        directions.append((coordinate[i] + 1j * coordinate[j]) / np.sqrt(2))
    extra_bases, extra_labels = [bases], [labels]
    for ray in directions:
        basis = np.linalg.svd(ray.conj()[None, :], full_matrices=True)[2].conj().T
        for a in range(n - 1):
            for swap in (False, True):
                left, right = (a, n - 1) if not swap else (n - 1, a)
                extra_bases.append(basis[None])
                extra_labels.append(np.asarray([[left] + [right] * (d - 1)]))
    return np.concatenate(extra_bases), np.concatenate(extra_labels)


def warm_columns(effects, seed=0):
    """Provide diverse plausible higher-label strategies before the first LP."""
    n, d, _ = effects.shape
    rng = np.random.default_rng(seed)
    traces = np.trace(effects, axis1=-2, axis2=-1).real
    normalized = effects / np.maximum(traces, 1e-12)[:, None, None]
    sets = np.asarray(tuple(combinations(range(n), d))).reshape(-1, d)
    parts = [initial_columns(effects)]
    if len(sets):
        bases, labels = polar_starts(normalized, sets, rng, 1)
        parts.append((bases, labels))
    patterns = many_label_patterns(n, d)
    if len(patterns):
        dedup = np.arange(len(patterns))
        if len(patterns) > 1800:
            dedup = rng.choice(dedup, size=1800, replace=False)
        bases, labels = polar_starts(normalized, patterns[dedup], rng, 2)
        parts.append(ascend(normalized, bases, labels, 12))
        shape = (max(len(patterns), 128) // 2, n)
        random_offsets = rng.normal(scale=.12, size=shape)
        bases = haar(rng, len(random_offsets), d)
        # Encode a distribution of per-label scalar shifts by choosing the
        # fixed label tuple before optimizing the associated basis.
        score = np.einsum('bik,aij,bjk->bak', bases.conj(), normalized, bases, optimize=True).real
        labels = (score + random_offsets[..., None]).argmax(axis=1)
        parts.append(ascend(normalized, bases, labels, 8))
    return tuple(np.concatenate([p[i] for p in parts]) for i in range(2))


def solve(effects, *, seed=0, max_iterations=40, restarts=3, sweeps=16,
          tolerance=2e-7, max_patterns=384, random_bases=128, cuts_per_iter=240,
          initial=None, progress=None, warm=True, stop_above=None):
    """Solve the restricted primal and separate iteratively using actual projective bases.

    .visibility is a numerical restricted-primal value. .support_estimate uses
    the largest support found, which is not a certified upper bound. The
    floating-point analytic .majorant_visibility can be loose. The returned
    weights, bases and labels represent the active primal solution.
    """
    effects = np.asarray(effects, dtype=complex)
    if effects.ndim != 3 or effects.shape[1] != effects.shape[2]:
        raise ValueError('effects must have shape (n, d, d)')
    n, d, _ = effects.shape
    if n < 2 or d not in (3, 4) or max_iterations < 1:
        raise ValueError('requires at least two labels, d in {3,4}, and one iteration')
    if (np.max(abs(effects - effects.conj().swapaxes(-1, -2))) > 1e-9
            or np.max(abs(effects.sum(axis=0) - np.eye(d))) > 1e-9
            or np.min(np.linalg.eigvalsh(effects)) < -1e-9):
        raise ValueError('effects must be positive Hermitian and sum to identity')
    noise = np.trace(effects, axis1=-2, axis2=-1).real[:, None, None] * np.eye(d) / d
    base = encode(noise[:-1]).ravel()
    direction = encode(effects[:-1] - noise[:-1]).ravel()
    bases, labels = warm_columns(effects, seed) if warm else initial_columns(effects)
    if initial is not None:
        trial_bases, trial_labels = initial
        bases = np.concatenate((bases, trial_bases))
        labels = np.concatenate((labels, trial_labels))
    columns = column_vectors(bases, labels, n)
    keys = {tuple(np.rint(v * 1e9).astype(np.int64)) for v in columns}
    target = np.r_[base, 1.]
    direction = np.r_[direction, 0.]
    history = []
    status = 'iteration_limit'
    for iteration in range(1, max_iterations + 1):
        eq = np.column_stack((np.vstack((columns.T, np.ones(len(columns)))), -direction))
        cost = np.zeros(len(columns) + 1)
        cost[-1] = -1
        lp = linprog(cost, A_eq=eq, b_eq=target, bounds=[(0, None)] * len(columns) + [(0, 1)],
                     method='highs-ds', options={'dual_feasibility_tolerance': 1e-9,
                                                 'primal_feasibility_tolerance': 1e-9})
        if not lp.success:
            raise RuntimeError(lp.message)
        positive = lp.x[:-1] > 0
        visibility = lp.x[-1]
        witness = decode(np.r_[lp.eqlin.marginals[:-1], np.zeros(d * d)].reshape(n, d * d), d)
        offset = float(lp.eqlin.marginals[:-1] @ base)
        cut_level = -lp.eqlin.marginals[-1]
        if visibility >= 1 - 1e-10:
            separation = Separation(cut_level, cut_level, bases[:0], labels[:0], np.empty(0), 0, 0)
            status = 'projective'
        else:
            separation = separate(witness, seed=np.random.SeedSequence([seed, iteration]), restarts=restarts,
                                  sweeps=sweeps, max_patterns=max_patterns, random_bases=random_bases,
                                  incumbent=cut_level, starts=bases[positive])
            visited = separation.patterns_screened + separation.patterns_optimized
            if (separation.detected_support <= cut_level + tolerance
                    and visited < len(many_label_patterns(n, d))):
                separation = separate(witness, seed=np.random.SeedSequence([seed, iteration, 1]),
                                      restarts=restarts, sweeps=sweeps, max_patterns=None,
                                      random_bases=random_bases, incumbent=cut_level, starts=bases[positive])
        record = dict(iteration=iteration, primal=float(visibility), detected_gap=float(separation.detected_support - cut_level),
                      majorant_gap=float(separation.support_majorant - cut_level), columns=len(columns),
                      optimized=separation.patterns_optimized, screened=separation.patterns_screened)
        history.append(record)
        if progress is not None:
            progress(record)
        result = Result(visibility, witness, separation.detected_support, separation.support_majorant, offset,
                        status, iteration, float(np.max(abs(eq @ lp.x - target))), lp.x[:-1][positive],
                        bases[positive], labels[positive], history)
        if status == 'projective':
            break
        if stop_above is not None and visibility >= stop_above:
            result.status = 'target_cleared_numerically'
            break
        if separation.detected_support <= cut_level + tolerance:
            if separation.support_majorant <= cut_level + tolerance:
                result.status = 'majorant_tolerance'
            else:
                result.status = 'no_detected_cut'
            break
        if iteration == max_iterations:
            break
        order = np.argsort(separation.scores)[::-1]
        order = order[separation.scores[order] > cut_level + tolerance]
        cut_bases, cut_labels = separation.bases[order], separation.labels[order]
        cut_columns = column_vectors(cut_bases, cut_labels, n)
        keep = []
        for i, vector in enumerate(cut_columns):
            key = tuple(np.rint(vector * 1e9).astype(np.int64))
            if key in keys:
                continue
            keys.add(key)
            keep.append(i)
            if len(keep) == cuts_per_iter:
                break
        if not keep:
            result.status = 'duplicate_cuts'
            break
        bases = np.concatenate((bases, cut_bases[keep]))
        labels = np.concatenate((labels, cut_labels[keep]))
        columns = np.concatenate((columns, cut_columns[keep]))
    return result


def solve_moments(effects, moments, *, initial=None, seed=0, iterations=35,
                  restarts=4, sweeps=28, tolerance=1e-8):
    """Solve a symmetry-quotient LP using caller-proved complete moment coordinates.

    If moments are incomplete, the primal describes a projection of the hull.
    The caller must establish that equality of moments fixes the twirled POVM.
    """
    n, d, _ = effects.shape
    whitenoise = np.trace(effects, axis1=-2, axis2=-1).real[:, None, None] * np.eye(d) / d
    base = np.einsum('qaij,aji->q', moments, whitenoise).real
    direction = np.einsum('qaij,aji->q', moments, effects - whitenoise).real
    bases, labels = initial_columns(effects)
    if initial is not None:
        bases = np.concatenate((bases, initial[0]))
        labels = np.concatenate((labels, initial[1]))

    def projected(basis_pool, label_pool):
        return np.vstack([scores(m, basis_pool, label_pool) for m in moments]).T

    columns = projected(bases, labels)
    history = []
    for step in range(1, iterations + 1):
        system = np.column_stack((np.vstack((columns.T, np.ones(len(columns)))), -np.r_[direction, 0]))
        obj = np.r_[np.zeros(len(columns)), -1]
        lp = linprog(obj, A_eq=system, b_eq=np.r_[base, 1], bounds=[(0, None)] * len(columns) + [(0, 1)],
                     method='highs-ds', options={'dual_feasibility_tolerance': 1e-9,
                                                 'primal_feasibility_tolerance': 1e-9})
        if not lp.success:
            raise RuntimeError(lp.message)
        level = -lp.eqlin.marginals[-1]
        witness = np.einsum('q,qaij->aij', lp.eqlin.marginals[:-1], moments)
        offset = float(lp.eqlin.marginals[:-1] @ base)
        found = separate(witness, seed=np.random.SeedSequence([seed, step]), restarts=restarts,
                         sweeps=sweeps, max_patterns=None, incumbent=level, starts=bases[lp.x[:-1] > 0])
        gap = found.detected_support - level
        history.append(dict(iteration=step, primal=float(lp.x[-1]), detected_crossing=found.detected_support - offset,
                            detected_gap=gap, optimized=found.patterns_optimized, screened=found.patterns_screened))
        if gap <= tolerance:
            break
        order = np.argsort(found.scores)[::-1]
        order = order[found.scores[order] > level + tolerance][:192]
        bases = np.concatenate((bases, found.bases[order]))
        labels = np.concatenate((labels, found.labels[order]))
        columns = np.concatenate((columns, projected(found.bases[order], found.labels[order])))
    return history
