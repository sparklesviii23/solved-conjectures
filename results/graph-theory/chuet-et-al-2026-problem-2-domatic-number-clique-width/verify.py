"""Replay the four-label expression and compare every terminal neighborhood."""

from math import comb


def check(s):
    neighbors = []
    tokens = {}
    leaves = {}

    def vertex():
        neighbors.append(set())
        return len(neighbors) - 1

    def join(v, group):
        for x in group:
            assert v != x
            neighbors[v].add(x)
            neighbors[x].add(v)

    def visit(word):
        if s in (word.count("L"), word.count("R")):
            group = {vertex() for _ in range(s)}
            leaves[word] = frozenset(group)
            return (group, set()) if word[-1] == "L" else (set(), group)
        first, second = visit(word + "L")
        third = vertex()
        tokens[word] = third
        join(third, first)
        other_first, fourth = visit(word + "R")
        first.update(other_first)
        join(third, fourth)
        second.update(fourth)
        first.add(third)
        return first, second

    first, second = visit("")
    assert first.isdisjoint(second) and len(first | second) == len(neighbors)
    assert len(leaves) == comb(2 * s, s) == len(tokens) + 1
    assert min(map(len, neighbors)) == s
    for word, group in leaves.items():
        expected = {tokens[word[:i]] for i, c in enumerate(word) if c == word[-1]}
        assert len(expected) == s
        assert all(neighbors[v] == expected for v in group)
    print(
        f"s={s}, vertices={len(neighbors)}, edges={sum(map(len, neighbors)) // 2}, terminal words={len(leaves)}"
    )
    if s <= 3:
        bit = {word: 1 << i for i, word in enumerate(tokens)}
        masks = {
            w: sum(bit[w[:i]] for i, c in enumerate(w) if c == w[-1]) for w in leaves
        }
        for coloring in range(1 << len(tokens)):
            w = ""
            while w in tokens:
                w += "L" if coloring & bit[w] else "R"
            assert (coloring & masks[w]) in (0, masks[w])
        print(f"Checked {1 << len(tokens)} binary colorings of internal vertices")


if __name__ == "__main__":
    for s in range(1, 7):
        check(s)
