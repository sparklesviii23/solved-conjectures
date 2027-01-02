"""Independent exact checks of the plane witness and projective surface counts."""
from itertools import product


def check():
    # Pair P,Q,R with w_P,w_Q,w_R. P and Q are disjoint.
    intersections = ((21, 0, -4), (0, 21, 1), (-4, 1, 21))
    witness = (130, -25, 651)
    values = [sum((6*x-1)*y for x, y in zip(row, witness))
              for row in intersections]
    if values != [0, 0, 78000]:
        raise ValueError(values)
    print("Primitive witness evaluated on P, Q, R:", values)
    for p, expected in [(31, 1752), (151, 27372)]:
        # Enumerate projective representatives by first nonzero coordinate.
        fifth = [pow(i, 5, p) for i in range(p)]
        count = 0
        for pivot in range(4):
            prefix = (0,)*pivot + (1,)
            for tail in product(range(p), repeat=3-pivot):
                a, u, b, v = prefix + tail
                if (u*(fifth[a]+fifth[u])+v*(fifth[b]+fifth[v])) % p == 0:
                    count += 1
        if count != expected:
            raise ValueError((p, count))
        print(f"Projective enumeration over F_{p}: {count}")


if __name__ == "__main__":
    check()
