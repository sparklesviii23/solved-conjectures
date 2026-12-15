"""Check the representative words and height multiplicities on finite ranges."""

from collections import Counter


def reduce_word(word):
    out = []
    for letter in word:
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return out


def shift(i):
    return [3 if i >= 0 else -3] * abs(i)


def generator(i):
    return shift(i) + [1] + [2] * abs(i) + shift(-i)


gaps = set()
for k in range(1, 501):
    assert reduce_word(shift(2 * k) + generator(-k) + shift(-2 * k)) == generator(k)
    gaps.add(2 * k)
assert len(gaps) == 500
for label, bound in ((abs, 2), (lambda i: i, 1)):
    for j in range(-30, 31):
        counts = Counter(label(j - s) for s in range(-100, 101) if s != j)
        assert max(counts.values()) == bound
print("500 conjugation identities with distinct positive height differences.")
print("Height counts checked in 61 factors for each label function.")
