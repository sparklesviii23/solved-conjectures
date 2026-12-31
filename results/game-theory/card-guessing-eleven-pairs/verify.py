"""Audit two sets of integer results against explicit small deck trees."""
from fractions import Fraction
from itertools import permutations
from math import factorial
from pathlib import Path
import re
import sys


def require(test, message):
    if not test:
        raise ValueError(message)


def parse(path):
    rows = {}
    for line in Path(path).read_text().splitlines():
        match = re.fullmatch(
            r'n[= ] *(\d+) total[= ](\d+) words[= ](\d+) optimum[= ]([0-9/]+)'
            r'(?: decimal=[0-9.]+ states=\d+)?', line)
        require(match, 'Unrecognized score row')
        n, total, words = map(int, match.groups()[:3])
        require(n not in rows and words == factorial(2*n) // (2**n), 'Bad deck count')
        require(str(Fraction(total, words)) == match.group(4), 'Bad fraction')
        rows[n] = (total, words)
    require(set(rows) == set(range(1, 12)), 'Incomplete range')
    return rows


def explicit(n):
    # A bit identifies an entire label word. Each guess splits the surviving
    # word indices by whether the next position carries that label.
    words = sorted(set(permutations(list(range(n))*2)))
    masks = [[0]*n for _ in range(2*n)]
    for j, word in enumerate(words):
        for i, label in enumerate(word):
            masks[i][label] |= 1 << j

    def score(i, subset):
        if not subset or i == 2*n:
            return 0
        best = 0
        # The first guess can be fixed by symmetry of the label names.
        for mask in (masks[i] if i else masks[0][:1]):
            hits = subset & mask
            total = hits.bit_count() + score(i+1, hits) + score(i+1, subset ^ hits)
            best = max(best, total)
        return best

    result = score(0, (1 << len(words))-1), len(words)
    return result


if __name__ == '__main__':
    rows = parse(sys.argv[1])
    require(rows == parse(sys.argv[2]), 'Solver disagreement')
    print('Both computations agree on integer totals and deck counts for n=1..11.')
    for n in range(1, 5):
        require(explicit(n) == rows[n], 'Explicit word tree disagreement')
        print('Explicit tree matched', n, 'pairs over', rows[n][1], 'words.')
    numerator, denominator = rows[11]
    result = Fraction(numerator, denominator)
    require(result == Fraction(137912544707079557, 45735706696680000), 'Root mismatch')
    print('Exact expected score at eleven pairs', result)
