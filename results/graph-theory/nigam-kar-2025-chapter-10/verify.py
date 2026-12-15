"""Small stable-pair and Gram matrix checks. Uses only Python integers."""

from itertools import combinations, product


def edge(x, y):
    return min(x, y), max(x, y)


def stable(n, edges):
    colors = {
        (i, j): 0 if i == j else 1 if edge(i, j) in edges else 2
        for i, j in product(range(n), repeat=2)
    }
    while True:
        index = {}
        refined = {}
        for i, j in colors:
            key = (
                colors[i, j],
                tuple(sorted((colors[i, k], colors[k, j]) for k in range(n))),
            )
            refined[i, j] = index.setdefault(key, len(index))
        if len(set(refined.values())) == len(set(colors.values())):
            return refined
        colors = refined


def kind(n, edges, colors):
    result = 1
    for c in set(colors[i, j] for i, j in edges):
        graph = {i: set() for i in range(n)}
        for i, j in edges:
            if c in {colors[i, j], colors[j, i]}:
                graph[i].add(j)
                graph[j].add(i)
        seen = set()
        for x in graph:
            if x in seen or not graph[x]:
                continue
            todo = [x]
            vertices = set()
            while todo:
                y = todo.pop()
                if y not in vertices:
                    vertices.add(y)
                    todo += list(graph[y])
            seen.update(vertices)
            size = sum(len(graph[y]) for y in vertices) // 2
            result = max(result, min(3, 2 + size - len(vertices)))
    return result


def rank(rows):
    # Full rank mod 101 certifies full column rank over the rationals.
    basis = {}
    for row in rows:
        v = [x % 101 for x in row]
        while any(v):
            pivot = next(i for i, x in enumerate(v) if x)
            if pivot not in basis:
                basis[pivot] = [x * pow(v[pivot], -1, 101) % 101 for x in v]
                break
            v = [(a - v[pivot] * b) % 101 for a, b in zip(v, basis[pivot])]
    return len(basis)


def check(name, edges, points, expected, metric=(1, 1, 1), cycle=None):
    n = len(points)
    colors = stable(n, edges)
    assert kind(n, edges, colors) == expected
    gram = {}
    assert len(set(points)) == n and rank(points) == 3
    for (i, j), c in colors.items():
        dot = sum(a * b * t for a, b, t in zip(points[i], points[j], metric))
        assert gram.setdefault(c, dot) == dot
    if cycle:
        words = [tuple(colors[i, j] for j in cycle) for i in range(n)]
        assert len(set(words)) == n
        arcs = [(x, y) for x, y in colors if edge(x, y) in edges]
        equations = []
        for i, v in product(range(n), cycle):
            for a in set(colors[j, v] for j in range(n)):
                equations.append([int(x == i and colors[y, v] == a) for x, y in arcs])
                equations.append([int(y == i and colors[x, v] == a) for x, y in arcs])
        assert rank(equations) == len(arcs)
    print(
        f"{name}: type {expected}, {n} vertices, {len(gram)} pair colors, distinct rank-three coordinates"
    )


def main():
    # A stacked triangulation obtained by inserting vertices in the named faces.
    edges = set(combinations(range(4), 2))
    faces = [(0, 1, 2), (0, 1, 4), (1, 4, 5), (0, 4, 5), (0, 1, 3), (0, 3, 8)]
    for v, face in enumerate(faces, 4):
        assert set(combinations(sorted(face), 2)) <= edges
        edges.update((i, v) for i in face)
    check("stacked", edges, [(1, i, i * i) for i in range(10)], 1)
    # A regular hexagon in coordinates (x,sqrt(3)y,z).
    ring = [(2, 0), (1, 1), (-1, 1), (-2, 0), (-1, -1), (1, -1)]
    rim = {edge(i, (i + 1) % 6) for i in range(6)}
    check(
        "wheel",
        rim | {(i, 6) for i in range(6)},
        [(x, y, 0) for x, y in ring] + [(0, 0, 1)],
        2,
        (1, 3, 1),
        range(6),
    )
    edges = rim | {(x + 6, y + 6) for x, y in rim} | {(i, i + 6) for i in range(6)}
    check(
        "prism",
        edges,
        [(x, y, z) for z in (-1, 1) for x, y in ring],
        2,
        (1, 3, 1),
        range(6),
    )
    check(
        "bipyramid",
        rim | set(product(range(6), (6, 7))),
        [(x, y, 0) for x, y in ring] + [(0, 0, 1), (0, 0, -1)],
        3,
        (1, 3, 1),
    )
    cube = list(product((-1, 1), repeat=3))
    edges = {
        (i, j)
        for i, j in combinations(range(8), 2)
        if sum(a != b for a, b in zip(cube[i], cube[j])) == 1
    }
    check("cube", edges, cube, 3)
    check(
        "tetrahedron",
        set(combinations(range(4), 2)),
        [v for v in cube if v[0] * v[1] * v[2] == 1],
        3,
    )


if __name__ == "__main__":
    main()
