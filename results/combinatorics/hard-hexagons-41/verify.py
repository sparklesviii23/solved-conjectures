"""Reconstruct the counts from modular data and optionally repeat the enumerations."""
from math import gcd, isqrt, prod
from pathlib import Path
import hashlib
import os
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
LIMIT = 2 ** 64
def rows(path):
    return [tuple(map(int, line.split())) for line in (ROOT / path).read_text().splitlines()]


def read_pairs(path, n, length):
    data = rows(path)
    assert len(data) == length and all(a == n for a, p, x in data)
    return [(p, x) for a, p, x in data]


def certified_moduli(moduli):
    assert len(moduli) == len(set(moduli))
    for p in moduli:
        assert 2 < p < 2 ** 31 and p % 2 == 1
        assert all(p % d != 0 for d in range(3, isqrt(p) + 1, 2))
    return moduli


def reconstruct(pairs, bound):
    certified_moduli([p for p, x in pairs])
    res, mod = 0, 1
    for p, a in pairs:
        assert 0 <= a < p and gcd(p, mod) == 1
        res += mod * ((a - res) * pow(mod, -1, p) % p)
        mod *= p
    assert 0 <= res <= bound < mod
    assert all(res % p == a for p, a in pairs)
    return res, mod


def triangle_strip(h, w):
    """The first h rows of a triangular grid restricted to its first w columns."""
    masks, v = [0], [1]
    for i in range(1, h + 1):
        next_masks = [m for m in range(1 << min(i, w)) if m & (m >> 1) == 0]
        v = [sum(x for x, a in zip(v, masks) if (a | a << 1) & b == 0) for b in next_masks]
        masks = next_masks
    return sum(v)


def triangle_bound(n):
    return prod(triangle_strip(n - c, 10) for c in range(0, n, 10))


def triangle():
    data = rows('triangle41.txt')
    assert len(data) == 42 * 15
    groups = [data[i:i + 42] for i in range(0, len(data), 42)]
    for g in groups:
        assert [(u, q) for u, q, r in g] == [(u, g[0][1]) for u in range(42)]
    f = [1, 2]
    for n in range(2, 42):
        f.append(f[-1] + f[-2])
    values = {}
    last = 1
    for n in range(42):
        pairs = [(g[n][1], g[n][2]) for g in groups]
        bound = last * f[n]
        last, m = reconstruct(pairs, bound)
        values[n] = last
    assert values[0] == 1
    print(f'Triangle side 41. Bound {bound.bit_length()} bits, product {m.bit_length()} bits.')
    print(last)
    return last, pairs, str(values[40]) + ' * ' + str(f[41]), values


def check_lean(symbol, pairs, expected, bound):
    text = (ROOT / 'Proof.lean').read_text()
    block = text.split(f'def {symbol}Residues : Ledger := [', 1)[1].split(']', 1)[0]
    assert [(int(p), int(a)) for p, a in re.findall(r'\((\d+), (\d+)\)', block)] == pairs
    assert text.split(f'def {symbol}Count : Nat :=', 1)[1].split()[0] == str(expected)
    assert f'theorem {symbol}Unique (x : Nat) (bound : x ≤ {bound})' in text
    assert (ROOT / 'count.txt').read_text() == str(expected) + '\n'


def scan_check(path, model, side, expected):
    tag, n, x = (ROOT / path).read_text().split()
    assert model == tag and side == int(n) and int(x) == expected % LIMIT
    print(f'{model} side {side} frontier scan agrees modulo 2^64 at {x}.')


def second(side, howmany, primary, bound, expected):
    pairs = read_pairs(f'second{side}.txt', side, howmany)
    assert set(p for p, x in primary).isdisjoint(p for p, x in pairs)
    certified_moduli([p for p, x in pairs])
    mod = prod(p for p, x in pairs)
    ans = sum(x * (mod // p) * pow(mod // p, -1, p) for p, x in pairs) % mod
    assert 0 <= ans <= bound < mod
    assert all(ans % p == x for p, x in pairs)
    assert ans == expected
    print(f'Side {side} separately reconstructed from {howmany} fresh primes, product {mod.bit_length()} bits.')
    return pairs


def digest(values):
    lines = ''.join(f'{n} {values[n]}\n' for n in range(41))
    return hashlib.sha256(lines.encode('ascii')).hexdigest()


def check_anchors(values):
    assert digest(values) == '8ecea000905794c1b38f0f34f20de025da27562484199a093a3bd91fee5bfbce'
    print('Reference A027740(0..40) reproduced exactly.')
def replay(tp, t2, smoke=False):
    cxx = os.environ.get('CXX', 'c++')
    workers = os.environ.get('THREADS', '4')
    assert 1 <= int(workers) <= 16
    with tempfile.TemporaryDirectory() as name:
        d = Path(name)
        for prog in ['triangle', 'scan', 'scanmod']:
            source = 'scan' if prog == 'scanmod' else prog
            flags = ['-DMODULAR'] if prog == 'scanmod' else []
            subprocess.run([cxx, '-O3', '-std=c++17', '-pthread', *flags, ROOT / (source + '.cpp'),
                            '-o', d / prog], check=True)

        def run(binary, args, pairs=()):
            command = [d / binary, *args, workers, *[str(p) for p, a in pairs]]
            return subprocess.check_output(command)

        # Check the recursion and both sweep variants against direct row tests.
        for n in range(10, 14):
            for model, value in [('triangle', triangle_strip(n, n))]:
                p = 2147483647
                line = f'{n} {p} {value % p}'
                assert run(model, [str(n)], [(p, 0)]).decode().splitlines()[-1] == line
                assert run('scanmod', [model, str(n)], [(p, 0)]).decode().strip() == line
                assert run('scan', [model, str(n)]).decode().strip() == f'{model} {n} {value % LIMIT}'
        print('The transfer and both frontier variants agree with direct tests at sides 10 through 13.')
        if smoke:
            return

        for file, binary, args, pairs in [
            ('triangle41.txt', 'triangle', ['41'], tp),
            ('scan41.txt', 'scan', ['triangle', '41'], ()),
            ('second41.txt', 'scanmod', ['triangle', '41'], t2),
        ]:
            assert run(binary, args, pairs) == (ROOT / file).read_bytes(), file
            print(f'Recomputed {file}.', flush=True)


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if sys.argv[1:] not in ([], ['--smoke'], ['--full']):
        raise SystemExit('Usage: python3 -I verify.py [--smoke|--full]')
    t, tp, tb, values = triangle()
    check_lean('triangle', tp, t, tb)
    scan_check('scan41.txt', 'triangle', 41, t)
    t2 = second(41, 15, tp, triangle_bound(41), t)
    check_anchors(values)
    if sys.argv[1:]:
        replay(tp, t2, smoke=sys.argv[1] == '--smoke')
    else:
        print('Saved ledgers checked. Use --full for a complete regeneration.')


if __name__ == '__main__':
    main()
