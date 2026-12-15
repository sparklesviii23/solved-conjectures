"""Finite part of the construction. The circle argument is in paper.tex."""

from collections import Counter


def check(d):
    flips = [1 << i for i in range(d - 1)]
    flips.append(flips[-1])
    for a in range(1 << (d - 1)):
        for i, v in enumerate(flips):
            assert (a & v) != ((a ^ v) & v)
            if i < d - 2:
                for j, w in enumerate(flips):
                    if i != j:
                        assert (a & v) == ((a ^ w) & v)
    cube = [0]
    for v in flips:
        cube += [a ^ v for a in cube]
    assert Counter(cube) == {a: 2 for a in range(1 << (d - 1))}
    for i in range(d):
        face_zero = [x for x in range(1 << d) if (x >> i) & 1 == 0]
        face_one = [x ^ (1 << i) for x in face_zero]
        assert sorted(face_zero + face_one) == list(range(1 << d))
    return len(cube)


if __name__ == "__main__":
    print(
        "Cube vertices checked for dimensions 2 through 12:",
        sum(check(d) for d in range(2, 13)),
    )
    print("All projected cube multiplicities are two.")
