"""Small checks for Section 6, item (2). Python standard library only."""

from itertools import combinations, product


def planar(c):
    classes = [0]
    edges = []

    def vertex(label):
        classes.append(label)
        return len(classes) - 1

    for _ in range(c):
        y, z = vertex(0), vertex(1)
        edges.append((0, z))
        for a, b in ((0, y), (y, z)):
            for _ in range(2 * c - 1):
                u = vertex(2)
                edges.extend([(a, u), (u, b)])
    return classes, edges


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and a not in adj[b]
        adj[a].add(b)
        adj[b].add(a)
    for a, b in edges:
        assert not adj[a] & adj[b]
    return adj


def too_large(adj, colors, c):
    unseen = set(range(len(adj)))
    while unseen:
        u = unseen.pop()
        component = [u]
        for v in component:
            for w in adj[v]:
                if w in unseen and colors[w] == colors[v]:
                    unseen.remove(w)
                    component.append(w)
                    if len(component) > c:
                        return True
    return False


triples = list(combinations(range(7), 3))
for colors in product(range(3), repeat=7):
    assert any(colors[a] == colors[b] == colors[d] for a, b, d in triples)
print("Apex colorings with a monochromatic triple:", 3**7)

for c in [1, 2]:
    classes, edges = planar(c)
    n = len(classes)
    graph = adjacency(n, edges)
    assert all(classes[a] != classes[b] for a, b in edges)
    assert all(too_large(graph, colors, c) for colors in product(range(2), repeat=n))
    print("c =", c, "planar vertices =", n, "binary colorings ruled out =", 2**n)
    next_id = 7
    all_edges = []
    for triple in triples:
        for _ in range(3 * (c - 1) + 1):
            all_edges.extend((next_id + a, next_id + b) for a, b in edges)
            all_edges.extend(
                (next_id + i, triple[label]) for i, label in enumerate(classes)
            )
            next_id += n
    adjacency(next_id, all_edges)
    print("Triangle-free graph with", next_id, "vertices and", len(all_edges), "edges")
