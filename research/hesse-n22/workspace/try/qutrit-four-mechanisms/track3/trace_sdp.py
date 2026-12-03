"""Exact coefficient constructors for the degree-four equal-weight SDP."""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product

P, A, Q = range(3)


def generators(n=9):
    return tuple((kind, label) for kind, count in ((P, n), (A, n), (Q, 3))
                 for label in range(count))


def reduce_word(word):
    result = []
    for letter in word:
        if result:
            last = result[-1]
            if last[0] == letter[0] == Q and last != letter:
                return None
            if {last[0], letter[0]} == {P, A} and last[1] == letter[1]:
                return None
            if last == letter and letter[0] in (P, Q):
                continue
        result.append(letter)
    return tuple(result)


def words(n=9):
    letters = generators(n)
    return ((), *((letter,) for letter in letters),
            *(word for word in product(letters, repeat=2) if reduce_word(word) == word))


def cyclic(word):
    return min(word[index:] + word[:index] for index in range(len(word)))


def trace_product(cycles):
    """Return coefficient and ordered trace factors, with tr(I)=3."""
    coefficient = 1
    factors = []
    todo = list(cycles)
    while todo:
        word = reduce_word(todo.pop())
        if word is None:
            return 0, ()
        if not word:
            coefficient *= 3
            continue
        rotation = cyclic(word)
        reduced = reduce_word(rotation)
        # Reduce adjacency across the cyclic boundary.
        if reduced is not None and len(reduced) > 1:
            reduced = reduce_word(reduced[-1:] + reduced[:-1])
        if reduced is None:
            return 0, ()
        if len(reduced) < len(word):
            todo.append(reduced)
            continue
        word = cyclic(reduced)
        if len(word) == 1 and word[0][0] in (P, Q):
            continue
        for first, letter in enumerate(word):
            if letter[0] not in (P, Q):
                continue
            try:
                second = word.index(letter, first + 1)
            except ValueError:
                continue
            todo.extend((word[first:second], word[second:] + word[:first]))
            break
        else:
            factors.append(word)
    return coefficient, tuple(sorted(factors))


@lru_cache(maxsize=None)
def orbit_key(factors):
    if not factors:
        return ()
    words_flat = [letter for word in factors for letter in word]
    labels = tuple(sorted({j for kind, j in words_flat if kind != Q}))
    slots = tuple(sorted({j for kind, j in words_flat if kind == Q}))
    possibilities = []
    for image in permutations(range(len(labels))):
        label_map = dict(zip(labels, image))
        for image_q in permutations(range(len(slots))):
            slot_map = dict(zip(slots, image_q))
            renamed = [tuple((kind, (slot_map if kind == Q else label_map)[j])
                             for kind, j in word) for word in factors]
            possibilities.append(tuple(sorted(cyclic(word) for word in renamed)))
    return min(possibilities)


def adjoint_key(factors):
    return orbit_key(tuple(word[::-1] for word in factors))


def add_term(row, multiplier, *cycles):
    coefficient, factors = trace_product(cycles)
    if coefficient:
        row[orbit_key(factors)] += multiplier * coefficient


def gram_entry(left, right):
    row = Counter()
    add_term(row, 1, left[::-1] + right)
    return row


def localizer_entry(left, letter, right):
    row = Counter()
    add_term(row, 1, left[::-1] + (letter,) + right)
    return row


def trace_basis(n=9):
    result = {()}
    for word in words(n):
        if word:
            coefficient, factors = trace_product((word,))
            if coefficient == 1:
                result.add(factors)
    for i, j in product(range(n), repeat=2):
        result.add(tuple(sorted((((A, i),), ((A, j),)))))
    return tuple(sorted(result))


def scalar_entry(left, right):
    row = Counter()
    add_term(row, 1, *(word[::-1] for word in left), *right)
    return row


def completeness_entry(word, traces, kind, n=9):
    """Traced Parseval/completeness operator relation and its central multiples."""
    row = Counter()
    count = 3 if kind == Q else n
    for label in range(count):
        add_term(row, 3, ((kind, label),) + word, *traces)
    add_term(row, -count, word, *traces)
    return row


def fundamental_trace_terms(letters):
    """Cycle formula of the polarized fourth exterior trace."""
    for permutation in permutations(range(len(letters))):
        unseen = set(range(len(letters)))
        cycles = []
        while unseen:
            cycle = []
            first = min(unseen)
            index = first
            while index in unseen:
                unseen.remove(index)
                cycle.append(letters[index])
                index = permutation[index]
            cycles.append(tuple(cycle))
        yield (-1) ** (len(letters) - len(cycles)), tuple(cycles)


def fundamental_trace_row(letters):
    row = Counter()
    for sign, cycles in fundamental_trace_terms(letters):
        add_term(row, sign, *cycles)
    return row


def character_blocks():
    """Dimensions and multiplicities in the reduced 427-word slot."""
    dimensions = {"triv": 1, "std": 8, "72": 27, "711": 28}
    v9 = {"triv": 1, "std": 1}
    v9_squared = {"triv": 2, "std": 3, "72": 1, "711": 1}
    rows = Counter({("triv", "triv"): 1, ("triv", "std"): 1})
    rows[("triv", "triv")] += 1
    for irrep, mult in v9.items():
        rows[(irrep, "triv")] -= mult
        for irrep_q in ("triv", "std"):
            rows[(irrep, irrep_q)] += 4 * mult
    for irrep, mult in v9_squared.items():
        rows[(irrep, "triv")] += 4 * mult
    return {irrep: (dimensions[irrep[0]] * (1 if irrep[1] == "triv" else 2), mult)
            for irrep, mult in rows.items()}


def label_patterns(sequence, n=9):
    """Choose one tuple in each simultaneous contact and slot relabeling orbit."""
    def extend(prefix, contacts, slots):
        if len(prefix) == len(sequence):
            yield tuple(prefix)
            return
        kind = sequence[len(prefix)]
        limit = min(slots + 1, 3) if kind == Q else min(contacts + 1, n)
        for label in range(limit):
            next_contacts = contacts if kind == Q else max(contacts, label + 1)
            next_slots = max(slots, label + 1) if kind == Q else slots
            yield from extend(prefix + [(kind, label)], next_contacts, next_slots)

    return extend([], 0, 0)


def trace_patterns(degree, n=9):
    for types in product((P, A, Q), repeat=degree):
        yield from label_patterns(types, n)


def cost_normalization(traces, n=9):
    row = Counter()
    for label in range(n):
        add_term(row, 1, ((A, label),), *traces)
    add_term(row, -n, *traces)
    return row


def failures(v, n=9):
    """The exact failure rows for all labelings of the single sampled basis."""
    alpha = (1 - F(v)) / 3
    for labels in label_patterns((A, A, A), n):
        row = Counter()
        for slot, cost in enumerate(labels):
            add_term(row, 1, (cost, (Q, slot)))
            add_term(row, -alpha, (cost,))
        yield row


def five_ray_cut(pivot, neighbors, trace_cap):
    """2 sum tr(A_i P_j) + 2 trace_cap sum (x_jk - 5/8)^2 - s_i/4 >= 0."""
    row = Counter()
    for j in neighbors:
        add_term(row, 2, ((A, pivot), (P, j)))
    add_term(row, -F(1, 4), ((A, pivot),))
    for j, k in permutations(neighbors, 2):
        overlap = ((P, j), (P, k))
        add_term(row, 2 * trace_cap, overlap, overlap)
        add_term(row, -F(5, 2) * trace_cap, overlap)
        add_term(row, F(25, 32) * trace_cap)
    return row


def coefficient_relations(n=9):
    """Generators for affine tracial equalities up to total generator degree four."""
    for degree in range(4):
        splits = [()]
        # An ordered composition specifies the lengths of commutative trace factors.
        for cut_mask in range(1 << max(0, degree - 1)):
            cuts = [index for index in range(1, degree) if cut_mask & (1 << (index - 1))]
            if degree:
                splits.append(tuple(zip([0] + cuts, cuts + [degree])))
        for letters in trace_patterns(degree, n):
            for split in splits:
                traces = tuple(letters[start:stop] for start, stop in split)
                if degree == 0 or split:
                    yield cost_normalization(traces, n)
                # Place a prefix of the degree in the traced operator multiplier.
                for end in range(degree + 1):
                    if split and split[0][1] != end:
                        continue
                    if not split and end != degree:
                        continue
                    central = traces[1:] if split else ()
                    for kind in (P, Q):
                        yield completeness_entry(letters[:end], central, kind, n)
                    if split:
                        for kind in (P, Q):
                            yield completeness_entry((), traces, kind, n)
    for letters in trace_patterns(4, n):
        yield fundamental_trace_row(letters)


def contact_embeddings(count, unordered):
    """Common real irrep lines in the contact permutation modules."""
    trivial = lambda labels: 1
    standard = lambda i: int(i == 0) - int(i == 1)
    if count == 0:
        return [("triv", trivial)]
    if count == 1:
        return [("triv", trivial), ("std", lambda labels: standard(labels[0]))]
    if count != 2:
        raise ValueError("This reduction uses at most two contact labels.")
    rectangle = {(0, 2): 1, (0, 3): -1, (1, 2): -1, (1, 3): 1}
    cycle = {(0, 1): 1, (1, 2): 1, (2, 0): 1}
    embeddings = [
        ("triv", trivial),
        ("std", lambda labels: standard(labels[0]) + standard(labels[1])),
        ("72", lambda labels: rectangle.get(tuple(sorted(labels)), 0)),
    ]
    if not unordered:
        embeddings.extend([
            ("std", lambda labels: standard(labels[0]) - standard(labels[1])),
            ("711", lambda labels: cycle.get(labels, 0) - cycle.get(labels[::-1], 0)),
        ])
    return embeddings


def multiplicity_vectors(basis, n=9, *, scalar=False, pivot=None):
    """Sparse vectors for exact Schur compression, with one common line per irrep."""
    positions = {word: i for i, word in enumerate(basis)}
    active = tuple(i for i in range(n) if i != pivot)
    pending = set(basis)
    blocks = {}
    for representative in basis:
        if representative not in pending:
            continue
        terms = representative if scalar else (representative,)
        names = {kind: set() for kind in (P, A, Q)}
        for term in terms:
            for kind, label in term:
                names[kind].add(label)
        contacts = sorted((names[P] | names[A]) - {pivot})
        slots = sorted(names[Q])

        def place(contact_pattern, slot_pattern):
            mapping = dict(zip(contacts, contact_pattern))
            mapping_q = dict(zip(slots, slot_pattern))
            relocated = [
                tuple((k, mapping_q[j] if k == Q else mapping.get(j, j)) for k, j in term)
                for term in terms
            ]
            return tuple(sorted(cyclic(word) for word in relocated)) if scalar else relocated[0]

        unordered = len(contacts) == 2 and place(contacts[::-1], slots) == representative
        placements = combinations if unordered else permutations
        orbit = {}
        for i, j in product(placements(range(len(active)), len(contacts)),
                            permutations(range(3), len(slots))):
            word = place(tuple(active[k] for k in i), j)
            pending.remove(word)
            orbit[i, j] = positions[word]
        assert len(slots) <= 1
        for irrep, embed in contact_embeddings(len(contacts), unordered):
            for slot_irrep, embed_q in contact_embeddings(len(slots), False):
                vector = {}
                for (i, j), position in orbit.items():
                    value = embed(i) * embed_q(j)
                    if value:
                        vector[position] = value
                blocks.setdefault((irrep, slot_irrep), []).append(vector)
    return blocks


def schur_entries(basis, blocks, entry):
    """Compressed affine PSD matrices, with unnormalized exact vectors."""
    def compress(left, right):
        row = Counter()
        for i, a in left.items():
            for j, b in right.items():
                for moment, coefficient in entry(basis[i], basis[j]).items():
                    row[moment] += a * b * coefficient
        return {moment: c for moment, c in row.items() if c}
    return {
        key: [[compress(left, right) for right in vectors] for left in vectors]
        for key, vectors in blocks.items()
    }


def equal_weight_sdp(v):
    """Construct the six word blocks, six scalar blocks and three localizer blocks."""
    word_basis = words()
    scalar_basis = trace_basis()
    order_one = tuple(word for word in word_basis if len(word) <= 1)
    pivot = (A, 0)
    return {
        "unit_moment": (),
        "word": schur_entries(word_basis, multiplicity_vectors(word_basis), gram_entry),
        "trace": schur_entries(
            scalar_basis, multiplicity_vectors(scalar_basis, scalar=True), scalar_entry
        ),
        "localizer": schur_entries(
            order_one, multiplicity_vectors(order_one, pivot=0),
            lambda left, right: localizer_entry(left, pivot, right)
        ),
        "equalities": list(coefficient_relations()),
        "inequalities": [
            *failures(v),
            five_ray_cut(0, (0, 1, 2, 3, 4), 9),
            five_ray_cut(0, (1, 2, 3, 4, 5), 9),
        ],
    }
