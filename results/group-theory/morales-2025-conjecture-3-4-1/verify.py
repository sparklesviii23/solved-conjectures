"""Check the presentation, Fox pivots and a sample of alternating forms."""

from itertools import product


def inv(word):
    return tuple(-g for g in reversed(word))


def reduced(word):
    ans = []
    for g in word:
        if ans and g == -ans[-1]:
            ans.pop()
        else:
            ans.append(g)
    return tuple(ans)


def evaluate(word, images):
    out = ()
    for i in word:
        x = images[abs(i)]
        out += x if i > 0 else inv(x)
    return reduced(out)


def fox(word, col, images):
    """Apply a free-group map to a Fox derivative."""
    coeff = {}
    for j, g in enumerate(word):
        if abs(g) == col:
            key = evaluate(word[: j + (g < 0)], images)
            coeff[key] = coeff.get(key, 0) + (1 if g > 0 else -1)
    return {k: x for k, x in coeff.items() if x}


# x1, a1, y1, b1, x2, a2, y2, b2
relations = [(i, i + 1, -i, -i - 1) for i in (1, 3, 5, 7)] + [(1, 3, -7, -5)]
retract = {i: ((i // 2,) if i % 2 == 0 else ()) for i in range(1, 9)}
assert all(not evaluate(r, retract) for r in relations)
assert [evaluate((i,), retract) for i in (2, 4, 6, 8)] == [(1,), (2,), (3,), (4,)]


def maps(n, m):
    left = {1: (1,), 2: (1,) * n, 3: (2,), 4: (2,) * n}
    w = (1, 2) * m
    right = {i + 4: reduced(w + x + inv(w)) for i, x in left.items()}
    return left | right


for n, m in product(range(1, 6), range(6)):
    phi = maps(n, m)
    assert all(not evaluate(r, phi) for r in relations)
    for k, i in enumerate((2, 4, 6, 8)):
        assert phi[i - 1]
        assert fox(relations[k], i, phi) == {phi[i - 1]: 1, (): -1}
        assert all(i not in map(abs, r) for j, r in enumerate(relations) if j != k)
    assert fox(relations[-1], 1, phi) == {(): 1}

# In the (w,y) basis of F(w,y), test actual reduced words under one twist.
basis = {1: (1, -2), 2: (2,)}
sample = [(1,), (2,), (3,), (4,), (-1, 4), (1, 3, -2), (3, 1), (-2, -4)]
phi = maps(4, 15)
for w in sample:
    assert 2 in map(abs, evaluate(evaluate(w, phi), basis))
count = 0
for length in range(1, 5):
    for start in range(2):
        for terms in product(sample, repeat=length):
            word = []
            for j, term in enumerate(terms):
                shift = 4 * ((j + start) % 2)
                word.extend(g + shift if g > 0 else g - shift for g in term)
            result = evaluate(evaluate(word, phi), basis)
            assert 2 in map(abs, result)
            count += 1
print("Retraction and 30 free-group maps respect all five relations.")
print("Four private Fox columns and one final unit pivot checked.")
print(count, "alternating forms retained a y-letter in the (w,y) basis.")
print("First homology dimensions: source", 4 - 1, "target", 8 - 1 - 5)
