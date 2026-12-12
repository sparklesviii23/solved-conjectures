from gate import *
import gate


def grid(rng, count):
    xs = np.array([0, 0.04, 0.12, 0.19, 0.25, 0.3, 0.375, 0.5, 0.75, 1])
    for a, b, c in itertools.combinations_with_replacement(xs, 3):
        t = np.sqrt(a * b * c)
        for u in (
            np.unique(
                np.clip(
                    np.r_[-1, -0.5, 0, 0.5, 1, (a + b + c - 1) / (2 * t) if t else 0],
                    -1,
                    1,
                )
            )
            if t
            else [0]
        ):
            h = np.sqrt(c) * (u + 1j * np.sqrt(1 - u * u))
            G = np.array(
                [
                    [1, np.sqrt(a), np.sqrt(b)],
                    [np.sqrt(a), 1, h],
                    [np.sqrt(b), h.conjugate(), 1],
                ]
            )
            e, v = np.linalg.eigh(G)
            if min(e) >= -1e-10:
                yield v * np.sqrt(np.maximum(e, 0))
    yield from sample(rng, count)


gate.sample = grid
if __name__ == "__main__":
    test(*map(int, sys.argv[1:]))
