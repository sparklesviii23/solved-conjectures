#!/usr/bin/env python3
"""Self-tests for rnadesign.py.  Run: python3 test_rnadesign.py [--quick]

T1  counters: Python-left vs C-right vs brute-force enumeration (random words).
T2  exhaustive: every dot-bracket with n <= NMAX in K_3 is designed and the
    design is verified by exact counting (both counters).
T3  soundness of 'proved non-separable': brute force over all 3^p colourings on
    small targets (any class) agrees with the branch-and-bound verdict.
T4  mutated controls: the verifier rejects broken designs.
T5  input validation.
"""
import itertools
import random
import sys

import rnadesign as R

QUICK = '--quick' in sys.argv


def all_dotbrackets(n):
    """All balanced dot-brackets of length n."""
    def rec(i, open_, cur):
        if i == n:
            if open_ == 0:
                yield ''.join(cur)
            return
        rem = n - i
        if open_ < rem:
            cur.append('(')
            yield from rec(i + 1, open_ + 1, cur)
            cur.pop()
        cur.append('.')
        yield from rec(i + 1, open_, cur)
        cur.pop()
        if open_:
            cur.append(')')
            yield from rec(i + 1, open_ - 1, cur)
            cur.pop()
    yield from rec(0, 0, [])


def t1():
    rng = random.Random(1)
    for trial in range(300 if QUICK else 1500):
        n = rng.randint(0, 13)
        w = ''.join(rng.choice('ACGU') for _ in range(n))
        S = R.all_structures(w)
        mx = max(len(s) for s in S)
        cnt = sum(1 for s in S if len(s) == mx)
        assert len(set(S)) == len(S), 'brute force produced duplicates'
        exp = (mx, min(cnt, 2))
        assert R.fold_count_py(w) == exp, (w, R.fold_count_py(w), exp)
        if n:
            assert R.fold_count_c(w) == exp, (w, R.fold_count_c(w), exp)
    print('T1 ok: counters agree with brute force')


def t2():
    nmax = 14 if QUICK else 18
    total = inclass = 0
    for n in range(1, nmax + 1):
        for db in all_dotbrackets(n):
            total += 1
            t = R.Target(db)
            if not t.classify(3)['in_class']:
                continue
            inclass += 1
            r = R.design(db)
            assert r['status'] == 'designed', (db, r)
            v = r['verification']
            assert v['verified'] is True and set(v['counters']) == {'python_left', 'c_right'}, (db, v)
            if n <= 12:  # brute force: target is the unique maximum
                S = R.all_structures(r['sequence'])
                mx = max(len(s) for s in S)
                tops = [s for s in S if len(s) == mx]
                assert len(tops) == 1 and sorted(tops[0]) == sorted(t.pairs), db
    print('T2 ok: all %d K_3 targets among %d dot-brackets (n<=%d) designed and verified'
          % (inclass, total, nmax))


def brute_separable(t):
    nodes = t.preorder
    for cols in itertools.product((R.B, R.W, R.G), repeat=len(nodes)):
        col = dict(zip(nodes, cols))
        ok, _ = R.check_colouring_raw(t.db, {v: R.CNAME[c] for v, c in col.items()})
        if ok:
            return True
    return False


def t3():
    nmax = 12 if QUICK else 14
    checked = nonsep = 0
    for n in range(1, nmax + 1):
        for db in all_dotbrackets(n):
            t = R.Target(db)
            if len(t.pairs) > 7:
                continue
            col, info = R.find_separated(t)
            truth = brute_separable(t)
            assert (col is not None) == truth, (db, info, truth)
            assert col is not None or info['proved'], (db, info)
            checked += 1
            nonsep += not truth
    print('T3 ok: B&B verdict = brute force on %d targets (%d non-separable)' % (checked, nonsep))


def t4():
    db = '((.))((.))((.))'
    r = R.design(db)
    w = r['sequence']
    assert R.verify_design(w, db)['verified']
    # control 1: incompatible
    bad = 'A' + w[1:]
    assert R.verify_design(bad, db)['verified'] is False
    # control 2: all stems GC/CG in one orientation -> ties
    tie = 'GGACC' * 3
    rep = R.verify_design(tie, db)
    assert rep['verified'] is False, rep
    # control 3: improper colouring caught by the raw checker
    t = R.Target(db)
    allg = {v: 'G' for v in t.preorder}
    assert not R.check_colouring_raw(db, allg)[0]
    print('T4 ok: mutated controls rejected (tie example: %s)' % rep['reason'])


def t5():
    for bad in ('', '(()', '())', '((a))', '[[..]]', '  '):
        try:
            R.Target(bad)
        except R.InputError:
            continue
        raise AssertionError('accepted invalid input %r' % bad)
    assert R.design('(.)')['status'] == 'rejected'
    print('T5 ok: invalid inputs rejected')


if __name__ == '__main__':
    t5(); t4(); t1(); t3(); t2()
    print('ALL TESTS PASSED')
