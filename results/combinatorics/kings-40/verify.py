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
# OEIS A063443, b-file entry 39. This is the conflicting reference value.
SQUARE_39 = int(
    '178737701777208369636475922087529631824014137336493888057946049096467456806012424201056291095'
    '8713299595156373833804811243046354038613956027350288297065093730246386339284349042836177429342269'
)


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


def king_strip(w, h):
    """Direct pair testing on a strip of width w."""
    masks = [i for i in range(1 << w) if i & (i >> 1) == 0]
    pairs = [[i for i, a in enumerate(masks) if a & (b | (b >> 1) | (b << 1)) == 0] for b in masks]
    v = [1] * len(masks)
    for _ in range(h - 1):
        v = [sum(v[i] for i in sub) for sub in pairs]
    return sum(v)


def king_bound(n):
    return king_strip(10, n) ** (n // 10) * king_strip(n % 10, n)


def kings():
    pairs = read_pairs('kings40.txt', 40, 24)
    strip = king_strip(10, 40)
    v, m = reconstruct(pairs, strip ** 4)
    print(f'10 x 40 king strip {strip}')
    print(f'King board 40 x 40. Bound {(strip ** 4).bit_length()} bits, product {m.bit_length()} bits.')
    print(v)
    return v, pairs, str(strip) + ' ^ 4'


def check_lean(symbol, pairs, expected, bound):
    text = (ROOT / 'Proof.lean').read_text()
    block = text.split(f'def {symbol}Residues : Ledger := [', 1)[1].split(']', 1)[0]
    assert [(int(p), int(a)) for p, a in re.findall(r'\((\d+), (\d+)\)', block)] == pairs
    assert text.split(f'def {symbol}Count : Nat :=', 1)[1].split()[0] == str(expected)
    assert f'theorem {symbol}Unique (x : Nat) (bound : x ≤ {bound})' in text
    if symbol != 'earlier':
        assert (ROOT / 'count.txt').read_text() == str(expected) + '\n'
    else:
        assert text.split('def conflictingEntry : Nat :=', 1)[1].split()[0] == str(SQUARE_39)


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


def check_anchors():
    data = rows('anchors40.txt')
    groups = {n: [(p, a) for j, p, a in data if j == n] for n in range(8, 40) if n != 38}
    assert [n for n, p, a in data] == [n for n in groups for _ in groups[n]]
    groups[38] = read_pairs('kings38.txt', 38, 22)
    # A tiling of side d corresponds to a king board of side d - 1.
    tilings = {0: 1, 1: 1}
    for n in range(1, 8):
        tilings[n + 1] = king_strip(n, n)
    for n, pairs in groups.items():
        tilings[n + 1], m = reconstruct(pairs, king_bound(n))
    # A245013 b-file indices 2*d*(d+1), reindexed by d.
    assert digest(tilings) == 'b05d3764d1ae9062a4f10a1b4bbcb702f07c3da24104099db2a68f84a23ee620'
    print('Reference A245013 diagonal 0..40 reproduced exactly.')
    print('Side 39 tilings, equivalent to king board 38 x 38')
    print(tilings[39])
    bound = f'{king_strip(10, 38)} ^ 3 * {king_strip(8, 38)}'
    check_lean('earlier', groups[38], tilings[39], bound)
    scan_check('scan38.txt', 'kings', 38, tilings[39])
    assert tilings[39] != SQUARE_39 and tilings[39] % 2147483647 == 598615054
    assert SQUARE_39 % 2147483647 == 952836178
    tilings[39] = SQUARE_39
    assert digest(tilings) == '60a6814583722264c81298bbe8c37e5b4367630cc57702da82bdb057db4d4d8f'
    print('Reference A063443(0..40) agrees except for index 39.')
    return groups


def replay(kp, k2, groups, smoke=False):
    cxx = os.environ.get('CXX', 'c++')
    workers = os.environ.get('THREADS', '4')
    assert 1 <= int(workers) <= 16
    with tempfile.TemporaryDirectory() as name:
        d = Path(name)
        for prog in ['kings', 'scan', 'scanmod']:
            source = 'scan' if prog == 'scanmod' else prog
            flags = ['-DMODULAR'] if prog == 'scanmod' else []
            subprocess.run([cxx, '-O3', '-std=c++17', '-pthread', *flags, ROOT / (source + '.cpp'),
                            '-o', d / prog], check=True)

        def run(binary, args, pairs=()):
            command = [d / binary, *args, workers, *[str(p) for p, a in pairs]]
            return subprocess.check_output(command)

        # Check the recursion and both sweep variants against direct row tests.
        for n in range(10, 14):
            for model, value in [('kings', king_strip(n, n))]:
                p = 2147483647
                line = f'{n} {p} {value % p}'
                assert run(model, [str(n)], [(p, 0)]).decode().splitlines()[-1] == line
                assert run('scanmod', [model, str(n)], [(p, 0)]).decode().strip() == line
                assert run('scan', [model, str(n)]).decode().strip() == f'{model} {n} {value % LIMIT}'
        print('The transfer and both frontier variants agree with direct tests at sides 10 through 13.')
        if smoke:
            return

        for file, binary, args, pairs in [
            ('kings40.txt', 'kings', ['40'], kp),
            ('scan40.txt', 'scan', ['kings', '40'], ()),
            ('scan38.txt', 'scan', ['kings', '38'], ()),
            ('second40.txt', 'scanmod', ['kings', '40'], k2),
            ('kings38.txt', 'kings', ['38'], groups[38]),
        ]:
            assert run(binary, args, pairs) == (ROOT / file).read_bytes(), file
            print(f'Recomputed {file}.', flush=True)
        controls = b''.join(run('kings', [str(n)], ps) for n, ps in groups.items() if n != 38)
        assert controls == (ROOT / 'anchors40.txt').read_bytes()
        print('Recomputed all earlier king controls.')


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    if sys.argv[1:] not in ([], ['--smoke'], ['--full']):
        raise SystemExit('Usage: python3 -I verify.py [--smoke|--full]')
    k, kp, kb = kings()
    check_lean('kings', kp, k, kb)
    scan_check('scan40.txt', 'kings', 40, k)
    k2 = second(40, 25, kp, king_bound(40), k)
    groups = check_anchors()
    if sys.argv[1:]:
        replay(kp, k2, groups, smoke=sys.argv[1] == '--smoke')
    else:
        print('Saved ledgers checked. Use --full for a complete regeneration.')


if __name__ == '__main__':
    main()
