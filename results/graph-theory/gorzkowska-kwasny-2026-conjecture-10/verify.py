"""Construct edge orders, then check every adjacent pair independently."""

from itertools import combinations
from random import Random


def edge(x, y):
    return min(x, y), max(x, y)


def incidence(E):
    I = {}
    for e in sorted(E):
        for v in e:
            I.setdefault(v, []).append(e)
    return I


def pieces(E):
    I = incidence(E)
    seen = set()
    for v in sorted(I):
        if v in seen:
            continue
        queue = [v]
        F = set()
        seen.add(v)
        for u in queue:
            for e in I[u]:
                F.add(e)
                for w in e:
                    if w not in seen:
                        seen.add(w)
                        queue.append(w)
        yield sorted(F)


def walk(E, start):
    I = incidence(E)
    u = start
    out = []
    prev = None
    for _ in E:
        e = next(e for e in I[u] if e != prev)
        out.append(e)
        u = sum(e) - u
        prev = e
    return out


def choose(special, mate):
    owner = {}

    def augment(i, seen):
        for v in sorted(incidence(special[i])):
            e = mate[v]
            if e in seen:
                continue
            seen.add(e)
            if e not in owner or augment(owner[e][0], seen):
                owner[e] = (i, v)
                return True
        return False

    for i in range(len(special)):
        assert augment(i, set())
    return dict(owner.values())


def order(E, color):
    if not E:
        return []
    I = incidence(E)
    c = min(color[e] for e in E)
    M = [e for e in E if color[e] == c]
    mate = {v: e for e in M for v in e}
    H = [e for e in E if color[e] != c]
    Hinc = incidence(H)
    out = []
    special = []
    for F in pieces(H):
        K = incidence(F)
        if len(F) == 1:
            out += F
        elif len({color[e] for e in F}) == 2 and all(len(r) == 2 for r in K.values()):
            if all(v in mate for v in K):
                special.append(F)
            else:
                start = next(v for v in K if v in mate)
                # Put inequalities in the direction determined by matching coverage.
                seq = walk(F, start)
                before = {e: set() for e in F}
                for a, b in zip(seq[-1:] + seq[:-1], seq):
                    v = next(iter(set(a) & set(b)))
                    if v in mate:
                        before[b].add(a)
                    else:
                        before[a].add(b)
                while before:
                    x = next(e for e, t in before.items() if not t)
                    out.append(x)
                    del before[x]
                    for t in before.values():
                        t.discard(x)
        else:
            out += order(F, color)
    centers = choose(special, mate)
    spans = {}
    for i, F in enumerate(special):
        out += walk(F, centers[i])
        for v in incidence(F):
            spans[v] = centers[i]
    for e in M:
        a, b = e
        if b in spans and (a not in spans or spans[b] == b):
            a, b = b, a
        u = sorted(out.index(f) for f in Hinc.get(a, []))
        v = sorted(out.index(f) for f in Hinc.get(b, []))
        if a in spans and spans[a] == a:
            pos = u[0] + 1
            assert not v or pos <= v[0] or pos > v[-1]
        elif a in spans:
            if v:
                assert u[-1] < v[0] or v[-1] < u[0]
                pos = min(u[-1], v[-1]) + 1
            else:
                pos = 0
        elif u and v:
            pos = min(u[0], v[0]) + 1
        else:
            pos = 0
        out.insert(pos, e)

    def palette(x):
        return {color[e] for e in I[x]}

    links = [
        e
        for e in E
        if all(len(I[v]) == 2 for v in e) and palette(e[0]) == palette(e[1])
    ]
    for F in pieces(links):
        K = incidence(F)
        ends = [v for v in K if len(K[v]) == 1]
        if len(ends) != 2:
            raise ValueError("two-colored cycle")
        a, b = ends
        f, g = (next(e for e in I[v] if e not in F) for v in (a, b))
        assert f != g
        if out.index(g) < out.index(f):
            a, b, f, g = b, a, g, f
        out = [e for e in out if e not in F]
        pos = out.index(f) + 1
        out[pos:pos] = walk(F, a)
    return out


def test(color):
    E = sorted(color)
    result = order(E, color)
    assert sorted(result) == E
    words = {}
    for e in result:
        for v in e:
            words.setdefault(v, []).append(color[e])
    assert all(len(w) == len(set(w)) for w in words.values())
    assert all(words[u] != words[v] for u, v in E)


def rings(n, how):
    C = {}
    for base in (0, n):
        for i in range(n):
            C[edge(base + i, base + (i + 1) % n)] = 1 + i % 2
    for i in range(n if how == "all" else n // 2):
        C[i, n + i] = 0
    return C


def enumerate_small(n):
    edges = list(combinations(range(n), 2))

    def visit(i, C, m):
        if i == len(edges):
            if (
                len(incidence(C)) == n
                and len(list(pieces(C))) == 1
                and not (len(C) == n and m == 2)
            ):
                test(C)
                return 1
            return 0
        e = edges[i]
        total = visit(i + 1, C, m)
        blocked = {c for f, c in C.items() if set(f) & set(e)}
        for c in range(m + 1):
            if c in blocked:
                continue
            C[e] = c
            total += visit(i + 1, C, max(m, c + 1))
            del C[e]
        return total

    return visit(0, {}, 0)


def main():
    print(
        "Connected cases on 3 to 5 vertices up to color names",
        sum(enumerate_small(n) for n in range(3, 6)),
    )
    targeted = 0
    for n in range(4, 26, 2):
        for how in ["all", "some"]:
            test(rings(n, how))
            targeted += 1
        test({(i, i + 1): i % 2 for i in range(n)})
        targeted += 1
        if n % 4 == 0:
            C = {edge(i, (i + 1) % n): 1 + i % 2 for i in range(n)}
            C.update({(i, i + n // 2): 0 for i in range(n // 2)})
            test(C)
            targeted += 1
    print("Targeted paths, matched cycles and chords", targeted)
    rng = Random(2060)
    count = 0
    for n in range(3, 14):
        for _ in range(60):
            E = [edge(i, rng.randrange(i)) for i in range(1, n)]
            rate = rng.random()
            E += [
                e
                for e in combinations(range(n), 2)
                if e not in E and rng.random() < rate
            ]
            rng.shuffle(E)
            colors = {}
            for e in E:
                used = {c for f, c in colors.items() if set(e) & set(f)}
                colors[e] = next(c for c in range(2 * n) if c not in used)
            if len(set(colors.values())) == 2 and len(E) == n:
                continue
            test(colors)
            count += 1
    print("Additional connected examples", count)
    for n in (4, 6, 8):
        C = {edge(i, (i + 1) % n): i % 2 for i in range(n)}
        try:
            order(sorted(C), C)
        except ValueError:
            continue
        raise AssertionError("an excluded cycle passed")
    print("Three alternating even cycles rejected")


if __name__ == "__main__":
    main()
