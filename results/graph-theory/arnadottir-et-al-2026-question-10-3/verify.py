"""Small exact point-and-cell tests. Points have numbers 0, ..., n-1."""
from itertools import product, permutations


def image(g, B):
    return frozenset(g[x] for x in B)


def compose(g, h):
    return tuple(g[x] for x in h)


def transports(n, blocks, d):
    """Enumerate the point automorphisms taking 0 to d."""
    points = set(range(n))
    stars = [[B for B in blocks if x in B] for x in range(n)]
    adj = [set.union(*map(set, star)) - {x} for x, star in enumerate(stars)]

    def extend(f):
        if len(f) == n:
            p = tuple(f[x] for x in range(n))
            assert all(image(p, B) in blocks for B in blocks)
            yield p
            return
        unused = points - f.keys()
        def priority(x):
            return len(adj[x] & f.keys()), -x
        x = max(unused, key=priority)
        allowed = points - set(f.values())
        for a, b in f.items():
            if a in adj[x]:
                allowed &= adj[b]
            else:
                allowed -= adj[b]
        for y in sorted(allowed):
            f[x] = y
            if all(any(image(f, B & f.keys()) <= C for C in stars[y])
                   for B in stars[x]):
                yield from extend(f)
            del f[x]

    yield from extend({0: d})


def regular_group(n, gens):
    """Index each prospective product by its image of point 0."""
    T = {0: tuple(range(n))}
    queue = [0]
    for x in queue:
        for g in gens:
            h = compose(T[x], g)
            if h[0] in T:
                if T[h[0]] != h:
                    return None
            else:
                T[h[0]] = h
                queue.append(h[0])
    return T if len(T) == n else None


def accepts(T, D, perm):
    t = perm[0]
    images = {s: T[t][T[perm[s]].index(0)] for s in D}
    phi = {0: 0}
    queue = [0]
    for x in queue:
        for s in D:
            y = T[x][s]
            z = T[phi[x]][images[s]]
            if y in phi:
                if phi[y] != z:
                    return False
            else:
                phi[y] = z
                queue.append(y)
    assert len(set(phi.values())) == len(T)
    # Check the constructed part swap on all incidences.
    assert all((x in image(T[h], D)) ==
               (T[phi[h]][t] in image(T[phi[x]], D))
               for x, h in product(T, repeat=2))
    return True


def test(label, n, blocks, D, expected):
    D = sorted(D)
    assert D[0] == 0 and frozenset(D) in blocks
    choices = [list(transports(n, blocks, d)) for d in D[1:]]
    perms = [dict(zip(D, p)) for p in permutations(D)
             if all(dict(zip(D, p))[y] == x for x, y in zip(D, p))]
    reg = both = ok = 0
    for gens in product(*choices):
        T = regular_group(n, gens)
        if T is None:
            continue
        reg += 1
        if len({frozenset(T[d].index(x) for x in D) for d in D}) != len(D):
            continue
        both += 1
        ok += sum(accepts(T, D, p) for p in perms)
    print(label, "choices", list(map(len, choices)), "regular", reg,
          "both", both, "witnesses", ok)
    assert bool(ok) == expected


test("cyclic", 7, {frozenset((a+x) % 7 for x in (0, 1, 3))
                   for a in range(7)}, (0, 1, 3), True)
test("affine", 9, {frozenset(3*x + (a*x+b) % 3 for x in range(3))
                   for a, b in product(range(3), repeat=2)}, (0, 3, 6), True)


def mult(x, y):
    i, j = divmod(x, 3)
    r, s = divmod(y, 3)
    return 3*((i+2**j*r) % 7)+(j+s) % 3


cells = [(0, x, mult(x, x)) for x in (1, 4, 7)]
test("order 21", 21, {frozenset(mult(a, x) for x in C)
                      for a in range(21) for C in cells}, cells[0], False)
