#!/usr/bin/env python3
"""Exact terminal-arc reduction and independent verification on actual legal positions.
Run: python3 terminal.py. Optional extra: python3 terminal.py --large
All locations and increments are in ordinary additive coordinates modulo p.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from random import Random
import sys


def reach(x, adjacency):
    seen = {x}
    todo = [x]
    while todo:
        for y in adjacency[todo.pop()]:
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def match(inc):
    owner = {}
    def augment(c, seen):
        for y in inc[c]:
            if y not in seen:
                seen.add(y)
                if y not in owner or augment(owner[y], seen):
                    owner[y] = c
                    return True
        return False
    return all(augment(c, set()) for c in sorted(inc, key=lambda c: len(inc[c])))


def impossible_cut(p, S, u, v, d, A):
    # Is every subset I of S containing u too small to pay for A(I) and A(v) - {d}?
    source, sink = -1, -2
    C = len(S) + 1
    residual = defaultdict(dict)
    def arc(i, j, cap):
        residual[i][j] = cap
        residual[j][i] = 0
    labels = set()
    for y in S:
        arc(source, y, C if y == u else 1)
        for c in A[y]:
            labels.add(c)
            arc(y, p+c, C)
    for c in A[v] - {d}:
        labels.add(c)
        arc(source, p+c, C)
    for c in labels:
        arc(p+c, sink, C if c == d else 1)

    def augment(i, seen):
        if i == sink:
            return True
        seen.add(i)
        for j, cap in residual[i].items():
            if cap > 0 and j not in seen and augment(j, seen):
                residual[i][j] -= 1
                residual[j][i] += 1
                return True
        return False
    return all(augment(source, set()) for _ in range(C))


def failure(p, root, e, Q, W):
    # Necessary tests for a Q-only clean path ending with e.
    u, v, d = e
    if u == root:
        return 'direct' if any(y == v and c != d for y, w, c in W) else None
    candidates = [(a,b,c) for a,b,c in Q
                  if a != u and a != v and b != v and c != d]
    fwd, rev = defaultdict(set), defaultdict(set)
    for a,b,c in candidates:
        fwd[a].add(b)
        rev[b].add(a)
    S = reach(root, fwd) & reach(u, rev)
    if u not in S:
        return 'unreachable'
    S.remove(root)
    A = defaultdict(set)
    for a,b,c in W:
        if b not in S and (a in S or a == v):
            A[a].add(c)
    if d in A[u]:
        return 'prior'
    forced = A[u] | (A[v] - {d})
    if not forced:
        return None  # I={u} also witnesses a finite cut of value <=|S|.
    if len(forced) > len(S):
        return 'size'
    if impossible_cut(p, S, u, v, d, A):
        return 'cut'
    src, dst = {c:set() for c in forced}, {c:set() for c in forced}
    for a,b,c in candidates:
        if c in forced and (a in S or a == root) and b in S:
            src[c].add(a)
            dst[c].add(b)
    if not match(src):
        return 'source'
    if not match(dst):
        return 'target'
    return None


def reduce_arcs(p, x, D, Y):
    # D,Y are bitmasks; x is not in Y. Loops are absent since 0 is not in D.
    assert not D & 1 and not Y & (1 << x)
    heads = [y for y in range(p) if (Y >> y) & 1]
    arcs = {(a,b,(b-a)%p) for a in [x]+heads for b in heads
            if (D >> ((b-a)%p)) & 1}
    out = defaultdict(list)
    for e in sorted(arcs):
        out[e[0]].append(e)
    Q, W, L = set(arcs), {}, {}
    stage = 0
    while Q:
        stage += 1
        new = {(a,b,c) for a,b,c in Q
               if not any(g[1] != a and g[2] != c and g not in L
                          for g in out[b])}
        if new:
            for e in new:
                W[e] = stage
            Q.difference_update(new)
            continue
        dead = {}
        for e in Q:
            why = failure(p, x, e, Q, W)
            if why is not None:
                dead[e] = why
        if not dead:
            break
        L.update(dead)
        Q.difference_update(dead)
    return Q, W, L, out


def replay(p, large=False):
    G = (1 << p) - 2
    # Direct minimax does not use the arc graph or its pruning.
    @lru_cache(None)
    def exact(x, D, Y):
        for d in range(1, p):
            y = (x+d) % p
            if (D >> d) & 1 and (Y >> y) & 1:
                if not exact(y, D ^ (1<<d), Y ^ (1<<y)):
                    return True
        return False

    stats, losses = Counter(), Counter()
    def test(x, D, Y):
        Q,W,L,out = reduce_arcs(p,x,D,Y)
        stats['positions'] += 1
        stats['W'] += len(W)
        stats['L'] += len(L)
        losses.update(L.values())
        legal_root = out[x]
        if any(e in W for e in legal_root) or all(e in L for e in legal_root):
            stats['root_decided'] += 1
            if legal_root:
                stats['nontrivial'] += 1
        if any(W.get(e,0)>1 for e in legal_root):
            stats['secondary'] += 1

        @lru_cache(None)
        def check(a,D1,Y1):
            stats['prefix_boards'] += 1
            legal = [e for e in out[a] if D1 & (1<<e[2]) and Y1 & (1<<e[1])]
            def child(e):
                return e[1], D1 ^ (1<<e[2]), Y1 ^ (1<<e[1])
            winning = [e for e in legal if e in W]
            if winning:
                j = min(W[e] for e in winning)
                for e in winning:
                    if W[e] == j:
                        assert not exact(*child(e))
                        stats['verified_win_arcs'] += 1
                value = True
            else:
                for e in legal:
                    if e in L:
                        assert exact(*child(e))
                        stats['verified_loss_arcs'] += 1
                # Evaluate every eligible path even if one choice already wins.
                choices = [check(*child(e)) for e in legal if e in Q]
                value = any(not z for z in choices)
            assert value == exact(a,D1,Y1)
            return value
        check(x,D,Y)

    if not large:
        # All reachable boards with initial increment 1 and at most 6 remaining.
        # Every nonzero opening is equivalent under scaling.
        seen = set()
        def collect(x,D,Y):
            key = x,D,Y
            if key in seen:
                return
            seen.add(key)
            if D.bit_count() <= 6:
                test(x,D,Y)
            for d in range(1,p):
                y = (x+d) % p
                if (D>>d)&1 and (Y>>y)&1:
                    collect(y,D^(1<<d),Y^(1<<y))
        collect(1,G^2,G^2)
    else:
        # Actual played paths, one independently sampled late board per trial.
        rng = Random(131071+p)
        for _ in range(1000):
            x,D,Y = 1,G^2,G^2
            r = rng.randint(4,9)
            while D.bit_count()>r:
                options = [d for d in range(1,p)
                           if (D>>d)&1 and (Y>>((x+d)%p))&1]
                if not options:
                    break
                d = rng.choice(options)
                x=(x+d)%p
                D ^= 1<<d
                Y ^= 1<<x
            test(x,D,Y)
    print(p, dict(sorted(stats.items())), dict(sorted(losses.items())), flush=True)


if __name__=='__main__':
    for p in (7, 11):
        replay(p)
    if '--large' in sys.argv:
        for p in (13,17,23,29,37,47,67):
            replay(p, True)
