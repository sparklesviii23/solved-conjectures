"""Build and run the complete verification with a C++20 compiler and Python 3.10+."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import platform
import shlex
import subprocess
import tempfile


def combine(lines):
    counts = {}
    for line in lines:
        tok = line.split()
        assert len(tok) == 16 and (tok[0], tok[2]) == ('Group', 'part')
        g = int(tok[1])
        part, modulus = map(int, tok[3].split('/'))
        nodes = tuple(map(int, tok[4:]))
        assert 0 <= g <= 6 and 0 <= part < modulus and nodes[11] == 0
        assert (g, part) not in counts
        counts[g, part] = (modulus, nodes)
    results = []
    for group in range(7):
        total, first = counts[group, 0]
        s = list(first)
        for part in range(1, total):
            size, row = counts[group, part]
            assert size == total and first[:5] == row[:5]
            for i in range(5, 12):
                s[i] += row[i]
        assert sum(g == group for g, _ in counts) == total
        results.append(tuple(s))
    return results


def check_upper():
    # Build the span over F2 directly and classify every vertex by
    # distance. The enumeration does not read the C++ witness.
    code = {0}
    for v in (0b00010001001, 0b00101010101, 0b01001101011, 0b10001001000):
        code |= {x ^ v for x in code}
    assert len(code) == 16 and max(code) < 2048
    hist = [0]*12
    for x in range(2048):
        hist[min((x ^ c).bit_count() for c in code)] += 1
    assert sum(hist[:4]) == 2048 and hist[3] > 0
    return hist[:4]


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('Nearest-centre counts at distances 0 through 3', *check_upper())
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=min(4, os.cpu_count() or 1),
                        help='parallel search processes (default at most four)')
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error('The job count must be positive')
    source = Path(__file__).resolve().with_name('verify.cpp')
    compiler = shlex.split(os.environ.get('CXX', 'c++'))
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / 'verify')
        options = ['-std=c++20', '-O3']
        if platform.machine().lower() in {'arm64', 'aarch64'}:
            options.append('-mcpu=native')
        elif platform.machine().lower() in {'x86_64', 'amd64'}:
            options.append('-march=native')
        subprocess.run(compiler + options + [str(source), '-o', exe], check=True)

        def task(x):
            group, part, modulus = x
            out = subprocess.check_output([exe, str(group), str(part), str(modulus)], text=True)
            witness, result = out.splitlines()
            assert witness == '16 centers, covering radius 3'
            assert result.startswith(f'Group {group} part {part}/{modulus} ')
            return result

        jobs = [(g, i, m) for g,m in enumerate([1,1,1,1,1,7,56]) for i in range(m)]
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            totals = combine(pool.map(task, jobs))
    for group, row in enumerate(totals):
        print('Group', group, *row)
    print('K_2(11,3) = 16')


if __name__ == '__main__':
    main()
