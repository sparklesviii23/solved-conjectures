"""Cross-check opening orbits, small games and rejection of damaged proofs."""
import functools
from pathlib import Path
import re
import subprocess
import sys


def require(test):
    if not test:
        raise ValueError('failed cross-check')


def hand_game(width):
    cells = [(r, c) for r in range(5) for c in range(width)]
    closed = [sum(1 << j for j, (a, b) in enumerate(cells)
                  if abs(r-a) + abs(c-b) <= 1) for r, c in cells]

    @functools.lru_cache(None)
    def winning(s):
        return any(not winning(s & ~nb) for i, nb in enumerate(closed) if s >> i & 1)

    return 'N' if winning((1 << len(cells)) - 1) else 'P'


def table():
    text = Path('replies.txt').read_text()
    entries = re.findall(r'first=\((\d+),(\d+)\) reply=\((\d+),(\d+)\) value=0', text)
    rows = [tuple(map(int, row)) for row in entries]
    require([(r, c) for r, c, _, _ in rows] ==
            [(r, c) for r in range(1, 4) for c in range(1, 9)])
    tex = Path('paper.tex').read_text().split('backslash c')[1].split('bottomrule')[0]
    printed = [tuple(map(int, pair)) for pair in re.findall(r'\((\d+),(\d+)\)', tex)]
    require(printed == [(x, y) for _, _, x, y in rows])
    replies = {(r, c): (x, y) for r, c, x, y in rows}
    for r in range(1, 6):
        for c in range(1, 17):
            x, y = replies[min(r, 6-r), min(c, 17-c)]
            if r > 3:
                x = 6-x
            if c > 8:
                y = 17-y
            require(1 <= x <= 5 and 1 <= y <= 16 and abs(x-r)+abs(y-c)>1)
    print('Printed reply table agrees with all 24 certified pairs. All 80 reflections are legal.')


def small(generator, checker):
    for w in range(1, 7):
        result = hand_game(w)
        p = subprocess.run([generator,str(w),'18'], check=True, capture_output=True)
        args = [checker, str(w), result]
        subprocess.run(args, input=p.stdout, check=True, capture_output=True)
        for broken in (p.stdout[:-1],p.stdout+b'\0'):
            require(subprocess.run(args, input=broken, capture_output=True).returncode != 0)
    print('Ordinary minimax and certificate checks agree at widths 1 through 6.')
    print('All truncated and extended test streams rejected.')


if __name__ == '__main__':
    table()
    small(*sys.argv[1:])
