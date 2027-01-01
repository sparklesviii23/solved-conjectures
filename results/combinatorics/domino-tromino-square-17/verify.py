"""Independent direct checks, integer reconstruction and optional complete replay."""
from functools import lru_cache
from math import gcd, prod
import os
from pathlib import Path
import re
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
SIDE = 17
BOUND = 3 ** 289
MAIN = 'transfer'
START = 0


def rows(file):
    return [tuple(map(int, line.split())) for line in (ROOT / file).read_text().splitlines()]


def direct(n):
    tiles = []
    for i in range(n*n):
        for j in range(i):
            if abs(i//n-j//n) + abs(i%n-j%n) == 1:
                tiles.append((1 << i) | (1 << j))
    for i in range(n-1):
        for j in range(n-1):
            cells = [(i+x)*n+j+y for x in (0, 1) for y in (0, 1)]
            square = sum(1 << cell for cell in cells)
            tiles.append(square)
            tiles.extend(square ^ (1 << cell) for cell in cells)

    @lru_cache(None)
    def visit(mask):
        if not mask:
            return 1
        bit = mask & -mask
        return sum(visit(mask ^ t) for t in tiles if t & bit and t & mask == t)

    return visit((1 << (n*n)) - 1)


def verify_data():
    known = dict(rows('previous.txt'))
    assert list(known) == list(range(START, SIDE))
    for n in range(START, 5):
        assert direct(n) == known[n], n
    print('Direct enumeration agrees through side four.')
    value = int((ROOT / 'count.txt').read_text())
    lean = (ROOT / 'Proof.lean').read_text()
    assert f'def count : Nat := {value}\n' in lean
    used = 1
    for name, file in [('primary', 'residues.txt'), ('independent', 'independent.txt')]:
        table = rows(file)
        for n, p, a in table:
            assert n == SIDE and 2 ** 59 < p < 2 ** 62 and 0 <= a < p
            assert gcd(p, used) == 1
            used *= p
        span = prod(p for n, p, a in table)
        result = sum(a * (span // p) * pow(span // p, -1, p) for n, p, a in table) % span
        assert 0 < result == value <= BOUND < span
        assert all(value % p == a for n, p, a in table)
        block = lean.split(f'def {name}Residues : Ledger := [', 1)[1].split(']', 1)[0]
        assert [(int(p), int(a)) for p, a in re.findall(r'\((\d+), (\d+)\)', block)] == [
            (p, a) for n, p, a in table]
        print(f'{name} has {len(table)} coprime moduli with {span.bit_length()}-bit product.')
    assert rows('check.txt') == [(SIDE, value % (1 << 64))]
    print(f'{value} ({len(str(value))} digits)')
    print(f'Bound has {BOUND.bit_length()} bits. Residue modulo 2^64 is {value % (1 << 64)}.')
    return known


def repeat(known):
    with TemporaryDirectory() as tmp:
        for name, file in [(MAIN, 'residues.txt'), ('independent', 'independent.txt')]:
            exe = Path(tmp) / name
            check_call([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                        ROOT / (name + '.cpp'), '-o', exe])
            moduli = [str(p) for n, p, a in rows(file)]
            for n, x in known.items():
                if n < 1:
                    continue
                args = [exe, str(n)]
                if name == MAIN:
                    args.append(moduli[0])
                    expected = [n, int(moduli[0]), x % int(moduli[0])]
                else:
                    expected = [n, x % (1 << 64)]
                assert list(map(int, check_output(args).split())) == expected, n
            print(f'{name} agrees with the earlier terms at sides 1 through {SIDE-1}.')
            assert check_output([exe, str(SIDE), *moduli]) == (ROOT / file).read_bytes()
            print(f'Recomputed {file}.', flush=True)
            if name == 'independent':
                assert check_output([exe, str(SIDE)]) == (ROOT / 'check.txt').read_bytes()
                print('Recomputed check.txt.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if sys.argv[1:] not in ([], ['--full']):
        raise SystemExit('Usage: python3 -I verify.py [--full]')
    data = verify_data()
    if sys.argv[1:]:
        repeat(data)
