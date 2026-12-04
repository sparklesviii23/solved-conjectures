"""Independent re-implementation of the construction and its verification.

Usage:  python3 check_construction.py [NMAX] [NRANDOM] [SEED]

The script
  1. generates every admissible target of length <= NMAX from a grammar and,
     for small lengths, compares the grammar with a brute-force filter of all
     dot-brackets;
  2. builds the word of Section 3 from the face tree (rules R1 and R2);
  3. checks compatibility, local distinctness and the ranked-separation
     condition directly on the word and the target;
  4. counts all maximum compatible structures with the exact counter
     count_optima (C source in the same folder);
  5. repeats 3-4 on random admissible targets with many length-two helices;
  6. replays the worked examples, the window/parity family and the mutation
     controls of Sections 7 and 9.
Only the Python standard library and a C compiler are needed.
"""
import itertools
import os
import random
import subprocess
import sys
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
COMP = {'A': 'U', 'U': 'A', 'G': 'C', 'C': 'G'}
OMEGA = {'G': 1, 'C': -1, 'A': 0, 'U': 0}
CHI = {'A': 1, 'U': -1, 'G': 0, 'C': 0}


# ---------------------------------------------------------------- face tree
def face_tree(db):
    """Return (pairs, parent, children, marked, dot_face)."""
    stack, pairs, partner = [], [], {}
    for i, c in enumerate(db):
        if c == '(':
            stack.append(i)
        elif c == ')':
            if not stack:
                raise ValueError('unbalanced')
            j = stack.pop()
            pairs.append((j, i))
            partner[j] = i
        elif c != '.':
            raise ValueError('bad character')
    if stack:
        raise ValueError('unbalanced')
    pairs.sort()
    # Face of an arc is identified by its left endpoint; the root is -1.
    parent, children, marked, dot_face = {}, {-1: []}, {-1: False}, {}
    cur = [-1]
    for i, c in enumerate(db):
        if c == '(':
            parent[i] = cur[-1]
            children[cur[-1]].append(i)
            children[i] = []
            marked[i] = False
            cur.append(i)
        elif c == ')':
            cur.pop()
        else:
            marked[cur[-1]] = True
            dot_face[i] = cur[-1]
    return pairs, partner, parent, children, marked, dot_face


def admissible(db):
    """Independent classifier: motif bounds and no maximal helix of length one."""
    pairs, partner, parent, children, marked, _ = face_tree(db)
    for v, kids in children.items():
        deg = len(kids) + (v != -1)
        if deg > 4 or (marked[v] and deg > 2):
            return False
    # stacked(a, b): (i, j) and (i + 1, j - 1) are both arcs.
    def stacked_above(i):  # some arc (i - 1, j + 1) exists
        return (i - 1) in partner and partner[i - 1] == partner[i] + 1
    def stacked_below(i):  # arc (i + 1, j - 1) exists
        return (i + 1) in partner and partner[i + 1] == partner[i] - 1
    for i in partner:
        if not stacked_above(i) and not stacked_below(i):
            return False
    return True


def short_helix_count(db):
    _, partner, *_ = face_tree(db)
    count = 0
    for i in partner:
        if (i - 1) in partner and partner[i - 1] == partner[i] + 1:
            continue  # not the head of its helix
        length, k = 1, i
        while (k + 1) in partner and partner[k + 1] == partner[k] - 1:
            length += 1
            k += 1
        count += length == 2
    return count


# ------------------------------------------------------------- construction
def construct(db):
    """Rules R1 (root) and R2 (nonroot faces) of Section 3."""
    pairs, partner, parent, children, marked, _ = face_tree(db)
    w = ['A'] * len(db)
    direction = {}
    order = [-1]
    for v in order:
        kids = children[v]
        for k, a in enumerate(kids):
            if v == -1:
                letter = 'GCAU'[k]
                direction[a] = 'C' if letter == 'C' else 'G'
            else:
                letter = (direction[v] + 'AU')[k]
                direction[a] = direction[v]
            w[a] = letter
            w[partner[a]] = COMP[letter]
            order.append(a)
    return ''.join(w)


# ------------------------------------------------------------------- checks
def heights(w):
    """eta[i] = number of G minus C strictly before position i."""
    eta, h = [], 0
    for c in w:
        eta.append(h)
        h += OMEGA[c]
    return eta


def locally_distinct(db, w):
    pairs, partner, parent, children, marked, _ = face_tree(db)
    for v, kids in children.items():
        out = [w[a] for a in kids]
        if v != -1:
            out.append(w[partner[v]])
        if len(set(out)) != len(out):
            return False
    return True


def ranked_separation(db, w):
    """Check the condition of Theorem 2 with rank |t|, directly from the word.

    Returns (holds, number of equal-height dot/U pairs examined)."""
    eta = heights(w)
    paired = [c != '.' for c in db]
    dots = [i for i, c in enumerate(db) if c == '.']
    us = [i for i, c in enumerate(w) if c == 'U']
    # prefix[t][k] = sum of CHI over target-paired positions < k at height t
    prefix = {}
    for t in set(eta):
        row, s = [0], 0
        for k, c in enumerate(w):
            if paired[k] and eta[k] == t:
                s += CHI[c]
            row.append(s)
        prefix[t] = row
    examined = 0
    for d in dots:
        for u in us:
            if eta[d] != eta[u]:
                continue
            examined += 1
            i, j = min(d, u), max(d, u)
            r = abs(eta[d])
            # interior score at t: positions i+1 .. j-1
            if not any(prefix[t][j] - prefix[t][i + 1]
                       for t in prefix if abs(t) < r):
                return False, examined
    return True, examined


def run_counter(words):
    exe = os.path.join(HERE, 'count_optima')
    src = os.path.join(HERE, 'count_optima.c')
    if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
        subprocess.run(['cc', '-O2', '-o', exe, src], check=True)
    out = subprocess.run([exe], input='\n'.join(words) + '\n', capture_output=True,
                         text=True, check=True).stdout.split('\n')
    return [tuple(map(int, line.split())) for line in out if line]


# ----------------------------------------------------------------- grammar
@lru_cache(None)
def components(n):
    """Admissible nonroot subtrees: a maximal helix and its terminal face."""
    out = []
    for h in range(2, n // 2 + 1):
        inner = n - 2 * h
        for body in end_faces(inner):
            out.append('(' * h + body + ')' * h)
    return tuple(out)


@lru_cache(None)
def end_faces(m):
    """Contents of a nonroot face that ends a helix, of length m."""
    out = []
    if m == 0:
        out.append('')                         # unmarked, no child
    else:
        out.append('.' * m)                    # marked, no child
    for size in range(4, m):                   # marked, one child, >= 1 dot
        for x in components(size):
            for left in range(m - size + 1):
                out.append('.' * left + x + '.' * (m - size - left))
    for k in (2, 3):                           # unmarked, two or three children
        out.extend(forests(m, k))
    return tuple(out)


@lru_cache(None)
def forests(m, k):
    if k == 0:
        return ('',) if m == 0 else ()
    return tuple(x + y for size in range(4, m + 1) for x in components(size)
                 for y in forests(m - size, k - 1))


def targets(n):
    for k in range(5):                         # unmarked root
        yield from forests(n, k)
    for ndots in range(1, n + 1):              # marked root, <= 2 children
        rest = n - ndots
        if rest == 0:
            yield '.' * n
        for x in components(rest) if rest else ():
            for a in range(ndots + 1):
                yield '.' * a + x + '.' * (ndots - a)
        for size in range(4, rest - 3):
            for x in components(size):
                for y in components(rest - size):
                    for a in range(ndots + 1):
                        for b in range(ndots - a + 1):
                            yield '.' * a + x + '.' * b + y + '.' * (ndots - a - b)


def all_dotbrackets(n):
    def rec(i, depth, acc):
        if n - i < depth:
            return
        if i == n:
            yield ''.join(acc)
            return
        for c in '.()':
            if c == ')' and depth == 0:
                continue
            acc.append(c)
            yield from rec(i + 1, depth + (c == '(') - (c == ')'), acc)
            acc.pop()
    yield from rec(0, 0, [])


# ---------------------------------------------------------- random targets
def random_component(rng, depth):
    h = rng.choice([2, 2, 2, 2, 3, 4, 5])
    kind = rng.choice(['empty', 'dots'] if depth == 0 else
                      ['empty', 'dots', 'one', 'two', 'three', 'two', 'three'])
    if kind == 'empty':
        body = ''
    elif kind == 'dots':
        body = '.' * rng.randint(1, 3)
    elif kind == 'one':
        x = random_component(rng, depth - 1)
        a, b = rng.randint(0, 2), rng.randint(0, 2)
        if a + b == 0:
            a = 1
        body = '.' * a + x + '.' * b
    else:
        k = 2 if kind == 'two' else 3
        body = ''.join(random_component(rng, depth - 1) for _ in range(k))
    return '(' * h + body + ')' * h


def random_target(rng, depth):
    if rng.random() < 0.5:
        return ''.join(random_component(rng, depth) for _ in range(rng.randint(1, 4)))
    k = rng.randint(0, 2)
    parts = [random_component(rng, depth) for _ in range(k)]
    gaps = ['.' * rng.randint(0, 2) for _ in range(k + 1)]
    if not any(gaps):
        gaps[0] = '.'
    return ''.join(g + p for g, p in itertools.zip_longest(gaps, parts, fillvalue=''))


# -------------------------------------------------------------------- main
def verify_batch(dbs):
    words = [construct(db) for db in dbs]
    counts = run_counter([w if w else '' for w in words])
    collisions = 0
    for db, w, (best, number) in zip(dbs, words, counts):
        p = db.count('(')
        assert all(w[j] == COMP[w[i]] for i, j in face_tree(db)[0]), db
        assert all(w[i] == 'A' for i, c in enumerate(db) if c == '.'), db
        assert locally_distinct(db, w), db
        ok, examined = ranked_separation(db, w)
        assert ok, (db, w)
        collisions += examined > 0
        assert (best, number) == (p, 1), (db, w, best, number)
    return collisions


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    nrand = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 20261204
    total = 0
    cumulative = {}
    for n in range(nmax + 1):
        data = list(targets(n))
        assert len(data) == len(set(data)), n
        if n <= 14:
            brute = {s for s in all_dotbrackets(n) if admissible(s)}
            assert brute == set(data), n
        assert all(admissible(s) for s in data)
        if data:
            verify_batch(data)
        total += len(data)
        cumulative[n] = total
    print('exhaustive: lengths 0..%d, %d admissible targets, all uniquely designed'
          % (nmax, total))
    print('  cumulative counts:', {k: cumulative[k] for k in (12, 14, 16, 18, 20, 22) if k in cumulative})
    print('  grammar equals brute-force filter for n <=', min(nmax, 14))
    rng = random.Random(seed)
    dbs = []
    while len(dbs) < nrand:
        db = random_target(rng, rng.randint(2, 5))
        if admissible(db) and len(db) <= 400:
            dbs.append(db)
    coll = verify_batch(dbs)
    print('random: %d targets, lengths %d..%d, up to %d length-two helices, '
          '%d with an equal-height dot/U pair; all uniquely designed'
          % (len(dbs), min(map(len, dbs)), max(map(len, dbs)),
             max(map(short_helix_count, dbs)), coll))

    # Worked example of Section 7.
    ex = '(())(())((((.))))(((((())(())))))'
    w = construct(ex)
    assert w == 'GGCCCCGGAGGGACCCUUGGGGGCCAGCUCCCA'
    eta = heights(w)
    assert (eta[12], w[12], ex[12]) == (3, 'A', '.')
    assert (eta[28], w[28], ex[28]) == (3, 'U', ')')
    assert run_counter([w]) == [(16, 1)]
    print('worked example: word', w, 'unique optimum with 16 pairs')

    # Window/parity family: T_L = S_3(P B_L F_L).
    S = lambda m, x: '(' * m + x + ')' * m
    P = S(3, '')
    for L in range(3, 21):
        for order in ('BF', 'FB'):
            B, F = S(L, '.'), S(L, P + P)
            body = P + (B + F if order == 'BF' else F + B)
            db = S(3, body)
            w = construct(db)
            eta = heights(w)
            d = db.index('.')
            # the U that closes the gray (second) child of F
            u = [i for i, c in enumerate(w) if c == 'U' and eta[i] == L + 2]
            assert eta[d] == L + 2 and u, (L, order)
            i, j = min(d, u[0]), max(d, u[0])
            score = {}
            for k in range(i + 1, j):
                if db[k] != '.' and abs(eta[k]) < L + 2:
                    score[eta[k]] = score.get(eta[k], 0) + CHI[w[k]]
            nonzero = {t: s for t, s in score.items() if s}
            assert set(nonzero) == {3} and abs(nonzero[3]) == 2, (L, order, nonzero)
            assert short_helix_count(db) == 0 and admissible(db)
            assert run_counter([w])[0] == (db.count('('), 1)
    print('window/parity family: L = 3..20, both orders, only level 3 separates, '
          'difference 2, all uniquely designed')

    # Mutation controls.
    controls = {
        'repeated root letters on ((.))((.))((.))': 'GGACC' * 3,
        'construction forced on (.)(.)(.)': construct('(.)(.)(.)'),
        'C-head continued by G on (())(())': 'GGCC' + 'CGCG',
        'gray head below a marked face on ((.(())))': 'GGAAGCUCC',
    }
    for name, word in controls.items():
        best, number = run_counter([word])[0]
        print('control:', name, word, 'max', best, 'optima', number)
        assert number >= 2


if __name__ == '__main__':
    main()
