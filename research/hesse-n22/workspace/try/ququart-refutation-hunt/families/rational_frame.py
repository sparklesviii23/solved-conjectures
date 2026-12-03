"""Exact Gaussian-rational Cayley charts for reproducible Parseval surrogates."""

from fractions import Fraction as F

ZERO = (F(0), F(0))
ONE = (F(1), F(0))


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    return x[0] - y[0], x[1] - y[1]


def conj(x):
    return x[0], -x[1]


def mul(x, y):
    return x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]


def div(x, y):
    denominator = y[0]**2 + y[1]**2
    numerator = mul(x, conj(y))
    return numerator[0] / denominator, numerator[1] / denominator


def dot(x, y):
    total = ZERO
    for a, b in zip(x, y):
        total = add(total, mul(a, b))
    return total


def inverse(a):
    n = len(a)
    augmented = [row.copy() + [ONE if i == j else ZERO for j in range(n)]
                 for i, row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if augmented[i][j] != ZERO)
        augmented[j], augmented[pivot] = augmented[pivot], augmented[j]
        row = augmented[j]
        scale = row[j]
        augmented[j] = row = [div(v, scale) for v in row]
        for i in range(n):
            if i == j:
                continue
            scale = augmented[i][j]
            if scale != ZERO:
                augmented[i] = [sub(a, mul(scale, b)) for a, b in zip(augmented[i], row)]
    return [row[n:] for row in augmented]


def cayley(chart, denominator):
    """Decode U = (I-K)^-1(I+K), with K explicitly skew-Hermitian."""
    n = len(chart)
    assert n and type(denominator) is int and denominator > 0
    assert all(len(row) == n for row in chart)
    k = [[tuple(F(v, denominator) for v in z) for z in row] for row in chart]
    assert all(add(k[i][j], conj(k[j][i])) == ZERO for i in range(n) for j in range(n))
    minus = [[sub(ONE if i == j else ZERO, k[i][j]) for j in range(n)] for i in range(n)]
    # Since (I-K)^-1(I+K) = 2(I-K)^-1 - I, no large matrix product is needed.
    return [[sub(add(v, v), ONE if i == j else ZERO) for j, v in enumerate(row)]
            for i, row in enumerate(inverse(minus))]


def frame_effects(chart, denominator):
    unitary = cayley(chart, denominator)
    rays = [[conj(v) for v in row[:4]] for row in unitary]
    return [[[mul(a, conj(b)) for b in ray] for a in ray] for ray in rays], rays


def rational_chart(u, denominator):
    """Encode a numerical unitary after moving its irrelevant global phase."""
    import numpy as np

    identity = np.eye(len(u))
    phases = np.exp(2j * np.pi * np.arange(64) / 64)
    trial = phases[:, None, None] * u
    phase_index = np.argmax(np.linalg.svd(trial + identity, compute_uv=False)[:, -1])
    u = trial[phase_index]
    k = np.linalg.solve(u + identity, u - identity)
    k = (k - k.conj().T) / 2
    real = np.rint(denominator * k.real).astype(np.int64).tolist()
    imag = np.rint(denominator * k.imag).astype(np.int64).tolist()
    # Encode only one triangle, then enforce skew-adjointness exactly.
    for i in range(len(u)):
        real[i][i] = 0
        for j in range(i):
            real[i][j] = -real[j][i]
            imag[i][j] = imag[j][i]
    return [[[a, b] for a, b in zip(row_a, row_b)] for row_a, row_b in zip(real, imag)]


def encode_frame(columns, denominator):
    import numpy as np

    isometry = columns.conj().T
    completion = np.linalg.qr(isometry, mode='complete')[0]
    unitary = np.column_stack((isometry, completion[:, 4:]))
    return rational_chart(unitary, denominator)


def main():
    import argparse
    import json
    from pathlib import Path

    from structured_frames import build

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('family')
    parser.add_argument('angle', type=float)
    parser.add_argument('asymmetry', type=float)
    parser.add_argument('variant', type=int)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    denominator = 100_000_000
    chart = encode_frame(build(args.family, args.angle, args.asymmetry, args.variant), denominator)
    e, _ = frame_effects(chart, denominator)
    record = {'family': [args.family, args.angle, args.asymmetry, args.variant],
              'chart_denominator': denominator, 'chart': chart,
              'effects': [[[[str(re), str(im)] for re, im in row] for row in effect] for effect in e]}
    with args.output.open('x') as stream:
        json.dump(record, stream, separators=(',', ':'))
        stream.write('\n')


if __name__ == '__main__':
    main()
