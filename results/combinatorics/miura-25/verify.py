"""Check both modular reconstructions and optionally repeat the transfers."""
from math import gcd, prod
import os
from pathlib import Path
import re
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
BOUND = 2 ** 624


def brute(n):
    cells = [0]

    def fill():
        i = len(cells)
        if i == n * n:
            return 1
        total = 0
        for color in range(3):
            if (i % n and color == cells[-1]) or (i >= n and color == cells[-n]):
                continue
            cells.append(color)
            total += fill()
            cells.pop()
        return total

    return fill()


def rows(file):
    return [tuple(map(int, line.split())) for line in (ROOT / file).read_text().splitlines()]


def check():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if sys.argv[1:] not in ([], ['--full']):
        raise SystemExit('Usage: python3 -I verify.py [--full]')
    full = bool(sys.argv[1:])
    previous = dict(rows('previous.txt'))
    assert set(previous) == set(range(1, 25))
    for n in range(1, 5):
        assert brute(n) == previous[n]
    print('Direct coloring enumeration agrees at sides 1 through 4.')
    wanted = int((ROOT / 'count.txt').read_text())
    lean = (ROOT / 'Proof.lean').read_text()
    assert f'def count : Nat := {wanted}\n' in lean
    used = 1
    with TemporaryDirectory() as tmp:
        for name, bits, size in [('fold', 31, 21), ('direct', 63, 10)]:
            path = ROOT / (name + '.txt')
            data = rows(path)
            assert len(data) == size
            block = lean.split(f'def {name}Residues : Ledger := [', 1)[1].split(']', 1)[0]
            assert [(int(p), int(r)) for p, r in re.findall(r'\((\d+), (\d+)\)', block)] == [
                (p, r) for n, p, r in data]
            for n, p, r in data:
                assert n == 25 and 1 < p < 2 ** bits and 0 <= r < p and gcd(used, p) == 1
                used *= p
            modulus = prod(p for n, p, r in data)
            value = sum(r * (modulus // p) * pow(modulus // p, -1, p) for n, p, r in data) % modulus
            assert value == wanted and 0 < value <= BOUND < modulus
            assert all(value % p == r for n, p, r in data)
            print(f'{name} has {size} coprime moduli with {modulus.bit_length()}-bit product.')
            if full:
                exe = Path(tmp) / name
                check_call([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                            ROOT / (name + '.cpp'), '-o', exe])
                p = data[0][1]
                for n in range(1, 25):
                    assert list(map(int, check_output([exe, str(n), str(p)]).split())) == [
                        n, p, previous[n] % p]
                print(f'Sides 1 through 24 agree modulo {p}.')
                assert check_output([exe, '25', *[str(p) for _, p, _ in data]]) == path.read_bytes()
                print(f'Recomputed {name}.txt', flush=True)
    print(f'{wanted} ({len(str(wanted))} digits)')


if __name__ == '__main__':
    check()
