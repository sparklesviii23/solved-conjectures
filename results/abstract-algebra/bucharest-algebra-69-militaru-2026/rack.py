"""Racks: construction from G-data (augmented racks), axiom checks, and an exact
backtracking count of the automorphism group (with an early stop).

Convention (as in arXiv:2612.01235): x <| y = r_y(x); rack axiom
(x<|y)<|z = (x<|z)<|(y<|z), all r_y bijective; quandle iff x<|x = x.
R[x][y] = x <| y.

Augmented rack of G-data [(K_1,c_1),...,(K_m,c_m)], c_i in C_G(K_i):
X = disjoint union of the coset spaces G/K_i, d(gK_i) = g c_i g^-1,
x <| y = d(y).x .  It is a rack, G acts on it by automorphisms, and it is a
quandle iff every c_i lies in K_i.
"""
from collections import Counter


def augmented_rack(G, data):
    pts = []        # (orbit index, coset frozenset)
    index = {}
    dval = []
    for i, (K, c) in enumerate(data):
        seen = set()
        for g in range(G.n):
            coset = frozenset(G.T[g][k] for k in K)
            if coset in seen:
                continue
            seen.add(coset)
            index[(i, coset)] = len(pts)
            pts.append((i, coset))
            dval.append(G.conj(g, c))
    n = len(pts)
    # action of G on points
    act = [[0] * n for _ in range(G.n)]
    for h in range(G.n):
        for x, (i, coset) in enumerate(pts):
            act[h][x] = index[(i, frozenset(G.T[h][a] for a in coset))]
    R = [[act[dval[y]][x] for y in range(n)] for x in range(n)]
    return R, act, dval


def is_rack(R):
    n = len(R)
    for y in range(n):
        if len(set(R[x][y] for x in range(n))) != n:
            return False
    for x in range(n):
        Rx = R[x]
        for y in range(n):
            xy = Rx[y]
            Ry = R[y]
            for z in range(n):
                if R[xy][z] != R[Rx[z]][Ry[z]]:
                    return False
    return True


def is_quandle(R):
    return all(R[x][x] == x for x in range(len(R)))


def is_automorphism(R, f):
    n = len(R)
    return all(f[R[x][y]] == R[f[x]][f[y]] for x in range(n) for y in range(n))


def cycle_type(perm):
    n = len(perm)
    seen = [False] * n
    ct = []
    for i in range(n):
        if not seen[i]:
            l = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                l += 1
            ct.append(l)
    return tuple(sorted(ct))


def colours(R, rounds=3):
    n = len(R)
    cols = []
    for x in range(n):
        rx = [R[z][x] for z in range(n)]
        same = sum(1 for z in range(n) if all(R[w][z] == R[w][x] for w in range(n)))
        cols.append((cycle_type(rx), sum(1 for y in range(n) if R[x][y] == x), R[x][x] == x, same))
    # relabel
    def relabel(c):
        keys = {k: i for i, k in enumerate(sorted(set(c)))}
        return [keys[k] for k in c]
    cols = relabel(cols)
    for _ in range(rounds):
        new = []
        for x in range(n):
            ms = Counter((cols[y], cols[R[x][y]], cols[R[y][x]]) for y in range(n))
            new.append((cols[x], tuple(sorted(ms.items()))))
        new = relabel(new)
        if len(set(new)) == len(set(cols)):
            cols = new
            break
        cols = new
    return cols


def count_automorphisms(R, bound=None):
    """Exact |Aut(R)| if <= bound (bound None: no limit); else returns bound+1."""
    n = len(R)
    Rinv = [[0] * n for _ in range(n)]
    for y in range(n):
        for x in range(n):
            Rinv[R[x][y]][y] = x
    cols = colours(R)
    classes = {}
    for x in range(n):
        classes.setdefault(cols[x], []).append(x)
    count = [0]

    def propagate(phi, used, new_pairs):
        assigned = [x for x in range(n) if phi[x] >= 0]
        queue = list(new_pairs)
        while queue:
            x, u = queue.pop()
            for y in assigned:
                v = phi[y]
                for a, b in ((R[x][y], R[u][v]), (R[y][x], R[v][u]),
                             (Rinv[x][y], Rinv[u][v]), (Rinv[y][x], Rinv[v][u])):
                    if phi[a] == -1:
                        if used[b] or cols[a] != cols[b]:
                            return False
                        phi[a] = b
                        used[b] = True
                        assigned.append(a)
                        queue.append((a, b))
                    elif phi[a] != b:
                        return False
            # pairs with itself
        return True

    def rec(phi, used):
        if bound is not None and count[0] > bound:
            return
        free = [x for x in range(n) if phi[x] == -1]
        if not free:
            count[0] += 1
            return
        # choose free point with the smallest colour class
        x = min(free, key=lambda z: len(classes[cols[z]]))
        for u in classes[cols[x]]:
            if used[u]:
                continue
            phi2 = phi[:]
            used2 = used[:]
            phi2[x] = u
            used2[u] = True
            if propagate(phi2, used2, [(x, u)]):
                rec(phi2, used2)
            if bound is not None and count[0] > bound:
                return

    rec([-1] * n, [False] * n)
    return count[0]


def rack_aut_generators_check(G, act, R):
    """Check that every element of G (given by act) is an automorphism."""
    for h in G.gens():
        if not is_automorphism(R, act[h]):
            return False
    return True
