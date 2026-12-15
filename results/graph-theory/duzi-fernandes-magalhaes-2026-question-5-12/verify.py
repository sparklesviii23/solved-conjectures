"""Check the prefix identities on finite samples. Compactness is proved in the text."""

from itertools import product


def check(n):
    zero = "0" * (2 * n)
    words = {
        (i, j): ("0" * i + "1" + "0" * j + "1").ljust(2 * n, "0")
        for i, j in product(range(n), repeat=2)
    }
    sample = set(words.values()) | {zero}
    assert len(sample) == 1 + n * n
    for (i, j), w in words.items():
        assert w.count("1") == 2
        prefix = w[: i + j + 2]
        assert {v for v in sample if v.startswith(prefix)} == {w}
    for i in range(n):
        block = {words[i, j] for j in range(n)}
        assert block == {v for v in sample if v.startswith("0" * i + "1")}
        cylinder = {v for v in sample if v.startswith("0" * i)}
        assert cylinder == {zero} | {w for (a, b), w in words.items() if a >= i}
        assert block <= cylinder
    print("Index range:", n, "sample points:", len(sample), "prefix checks passed")


if __name__ == "__main__":
    for n in (1, 2, 4, 8, 16, 32):
        check(n)
