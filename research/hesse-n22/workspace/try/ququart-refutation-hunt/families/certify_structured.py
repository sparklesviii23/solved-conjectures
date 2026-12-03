"""Certify structured samples with rational simulators and transported exact witnesses."""

from fractions import Fraction as F
import gzip
import json
from pathlib import Path
import sys

FOLDER = Path(__file__).resolve().parent
sys.path.insert(0, str(FOLDER))
sys.path.insert(0, str(FOLDER.parent / 'cert'))
from exact_candidate import verify_candidate
from tetra_landmarks import Interval
from rational_frame import frame_effects
from verify_structure import verify_surrogate


OMEGA_REAL = (1, F(-1, 2), F(-1, 2))
OMEGA_IMAG = (0, Interval(3).sqrt()/2, -Interval(3).sqrt()/2)
HESSE_LO = F('.78233002283305')
HESSE_HI = F('.78233002283306')


def matrix_trace(e):
    return sum(e[i][i][0] for i in range(4))


def hesse_singular():
    def poly(x):
        return 8*x**6 - 24*x**4 + 18*x**2 - 3

    lo, hi = F('.48368'), F('.48370')
    assert poly(lo) < 0 < poly(hi) and 0 < lo < hi < F(1, 2)
    assert 36 - 96*hi**2 > 0  # Hence derivative positive across the bracket.
    for _ in range(64):
        mid = (lo + hi) / 2
        if poly(mid) < 0:
            lo = mid
        else:
            hi = mid
    return Interval(lo, hi)


def hesse_dual(effects):
    singular = hesse_singular()
    shift = F(-17, 25)
    trace_w = 1 + singular + 4*shift
    white = 0
    pure = 0
    for label, effect in enumerate(effects[:9]):
        k, p = divmod(label, 3)
        i, j = (k + 1) % 3, (k + 2) % 3
        real, imag = effect[i][j]
        overlap = (effect[i][i][0] + effect[j][j][0]) / 2
        overlap += -OMEGA_REAL[p]*real + OMEGA_IMAG[p]*imag
        pure += overlap + singular*effect[3][3][0] + shift*matrix_trace(effect)
        white += trace_w*matrix_trace(effect)/4
    cap = 3*trace_w/4 + (9-3*singular)/4 * Interval(HESSE_LO, HESSE_HI)
    return cap, white, pure - white


def tetra_dual(effects, doubled):
    x = 1 / Interval(3).sqrt()
    h = (1 - x*x).sqrt()
    k = 6 - 2*(1 - x)
    linear = 2*k - 4*h*h
    q = (linear - (linear*linear - 4*k*k*x*x).sqrt()) / (2*k*k)
    p = 2*q
    g = (1 - x + h/(1 - 2*p).sqrt())/2
    t = 2*(1 - 3*q) + 2*p*g
    shift = 0 if doubled else F(-4, 5)
    cap = 2*t if doubled else t + 2*shift
    trace_w = 1 + 2*g + 4*shift
    root = Interval(2).sqrt()/3
    white = 0
    pure = 0
    for label, effect in enumerate(effects[:8 if doubled else 4]):
        block, ray = divmod(label, 4)
        i, j = 2*block, 2*block+1
        if ray == 0:
            overlap = effect[i][i][0]
        else:
            real, imag = effect[i][j]
            overlap = (effect[i][i][0] + 2*effect[j][j][0]) / 3
            overlap += 2*root*(OMEGA_REAL[ray-1]*real - OMEGA_IMAG[ray-1]*imag)
        leakage = matrix_trace(effect) - effect[i][i][0] - effect[j][j][0]
        pure += overlap + g*leakage + shift*matrix_trace(effect)
        white += trace_w*matrix_trace(effect)/4
    return cap, white, pure - white


def upper_bound(effects, family):
    if family == 'flag-hesse':
        cap, white, slope = hesse_dual(effects)
    elif family in {'tetra-plus-tetra', 'doubly-flagged-tetra'}:
        cap, white, slope = tetra_dual(effects, family == 'tetra-plus-tetra')
    else:
        raise ValueError(f'No rigorous roof available for family {family}')
    assert slope.lo > 0
    raw_upper = ((cap - white) / slope).hi
    denominator = 10**7
    return F(-(-raw_upper*denominator//1), denominator)


def strict_exclusion_radius(effects, simulated_visibility):
    """Radius in max effect norm certified by the universal 1/4 simulator."""
    v = F('.782330023')
    assert HESSE_HI < v < simulated_visibility
    minimum = min(map(matrix_trace, effects))
    reserve = (1 - v/simulated_visibility)*minimum/4
    factor = 8*v-1
    denominator = 10**12
    radius = F(reserve*denominator//(2*factor), denominator)
    assert 0 < factor*radius < reserve
    return radius


def verify_record(record, path):
    verify_surrogate(path, record=record)
    lower, _ = verify_candidate(record)
    effects, _ = frame_effects(record['chart'], record['chart_denominator'])
    upper = upper_bound(effects, record['family'])
    assert upper == F(record['transported_upper'])
    assert HESSE_HI < lower <= upper <= 1
    radius = strict_exclusion_radius(effects, lower)
    print(f'{record["family"]} / {record["variant"]}: exact [{float(lower):.7f}, {float(upper):.7f}], radius {radius}')
    return lower, upper


def make_certificate(row, source, destination):
    import numpy as np
    from rationalize_primal import convert
    from rational_frame import encode_frame
    from structured_frames import build

    family = row['family']
    variant = row['variant']
    chart_denominator = 100_000_000
    columns = build(family, row['angle'], row['asymmetry'], variant)
    chart = encode_frame(columns, chart_denominator)
    effects, _ = frame_effects(chart, chart_denominator)
    serialized = [[[[str(re), str(im)] for re, im in a_row] for a_row in effect] for effect in effects]
    lp = F(str(row['primal']))
    margin = min(F('.000025'), (lp - HESSE_HI)/4)
    precision = 10_000_000 if lp < F('.7824') else 100_000
    visibility = F((lp - margin)*precision//1, precision)
    scale = visibility/lp
    scale = F(scale*10**9//1, 10**9)
    with np.load(source, allow_pickle=False) as z:
        data = convert(serialized, z['weights'], z['bases'], z['labels'], visibility, scale)
    upper = upper_bound(effects, family)
    data.update({'family': family, 'angle': str(row['angle']), 'asymmetry': str(row['asymmetry']),
                 'variant': variant, 'chart_denominator': chart_denominator, 'chart': chart,
                 'transported_upper': str(upper)})
    verify_record(data, destination)
    with destination.open('xb') as stream:
        stream.write(gzip.compress(json.dumps(data, separators=(',', ':')).encode(), mtime=0))


def main():
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--make', action='store_true')
    parser.add_argument('files', type=Path, nargs='*')
    arguments = parser.parse_args()
    if arguments.make:
        destination = FOLDER / 'exact'
        destination.mkdir(exist_ok=True)
        for file in arguments.files:
            for line in file.read_text().splitlines():
                row = json.loads(line)
                if row['family'] not in {'flag-hesse', 'tetra-plus-tetra', 'doubly-flagged-tetra'}:
                    continue
                if 'candidate' not in row or row['primal'] <= float(HESSE_HI) + .000001:
                    continue
                source = file.parent / 'candidates' / row['candidate']
                path = destination / (source.stem + '.json.gz')
                if not path.exists():
                    make_certificate(row, source, path)
    else:
        files = arguments.files or sorted((FOLDER / 'exact').glob('*.json.gz'))
        assert files
        for path in files:
            verify_record(json.loads(gzip.decompress(path.read_bytes())), path)


if __name__ == '__main__':
    main()
