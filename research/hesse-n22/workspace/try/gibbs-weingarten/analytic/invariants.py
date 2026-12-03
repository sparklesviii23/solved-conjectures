"""Exact U(3) orthogonal-column moments from traces of ordered matrix words."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial


def _necklace(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


@lru_cache(maxsize=None)
def _cycles(n):
    """Cycle decompositions of all permutations of range(n)."""
    result = []
    for perm in permutations(range(n)):
        visited = set()
        cycles = []
        for start in range(n):
            if start in visited:
                continue
            cycle = []
            index = start
            while index not in visited:
                visited.add(index)
                cycle.append(index)
                index = perm[index]
            cycles.append(tuple(cycle))
        result.append(tuple(cycles))
    return tuple(result)


def _marked_cycle(word, marks):
    """Break a cyclic word immediately after each marked position."""
    blocks = []
    for start, end in zip(marks, marks[1:] + marks[:1]):
        if end <= start:
            blocks.append(word[start + 1:] + word[:end + 1])
        else:
            blocks.append(word[start + 1:end + 1])
    return tuple(sorted(blocks))


@lru_cache(maxsize=None)
def _compressed_cycles(symbols):
    return Counter(
        tuple(sorted(_necklace(tuple(symbols[i] for i in cycle)) for cycle in cycles))
        for cycles in _cycles(len(symbols))
    )


@lru_cache(maxsize=None)
def _projected_cycle(word):
    terms = Counter({((word,), ()): 1})
    for count in range(1, len(word) + 1):
        for marks in combinations(range(len(word)), count):
            terms[(), _marked_cycle(word, marks)] += (-1) ** count
    return terms


@lru_cache(maxsize=None)
def _projected_moment(symbols):
    """Pairs of constant trace words and variable u*word*u factors."""
    result = Counter()
    for cycles, multiplicity in _compressed_cycles(symbols).items():
        partial = Counter({((), ()): multiplicity})
        for word in cycles:
            product = Counter()
            for (traces, factors), left in partial.items():
                for (extra_traces, extra_factors), right in _projected_cycle(word).items():
                    key = (tuple(sorted(traces + extra_traces)),
                           tuple(sorted(factors + extra_factors)))
                    product[key] += left * right
            partial = product
        result.update(partial)
    return tuple((key, value) for key, value in result.items() if value)


@lru_cache(maxsize=8192)
def _first_cycles(factors):
    """Ways to remove the permutation cycle containing the first factor."""
    result = Counter()

    def extend(word, rest, multiplicity):
        result[_necklace(word), rest] += multiplicity
        for next_factor, count in Counter(rest).items():
            start = rest.index(next_factor)
            extend(word + next_factor, rest[:start] + rest[start + 1:], multiplicity * count)

    extend(factors[0], factors[1:], 1)
    return tuple(result.items())


def _trinomials(n):
    for first in range(n + 1):
        for second in range(n - first + 1):
            third = n - first - second
            yield first, second, third, factorial(n) // (
                factorial(first) * factorial(second) * factorial(third)
            )


def column_moment(powers, trace_word, insert_test=False):
    """Integrate product_r (u_r*B_r u_r)^powers[r] on U(3).

    Symbols 0, 1, 2 denote B_1, B_2, B_3. When insert_test is True,
    symbol 3 is an additional observable X on the first column. The callable
    trace_word receives a nonempty tuple of symbols in multiplication order.
    It may return rationals, symbolic expressions, or exact complex scalars.
    """
    first_power, second_power, third_power = powers
    trace = lru_cache(maxsize=None)(trace_word)

    @lru_cache(maxsize=None)
    def trace_product(words):
        result = 1
        for word in words:
            result *= trace(word)
        return result

    @lru_cache(maxsize=None)
    def sphere_numerator(factors):
        if not factors:
            return 1
        return sum(coefficient * trace(word) * sphere_numerator(rest)
                   for (word, rest), coefficient in _first_cycles(factors))

    def sphere(factors):
        return sphere_numerator(factors) * Fraction(2, factorial(len(factors) + 2))

    total = 0
    for constants, on_first, on_second, trinomial in _trinomials(third_power):
        fixed_factors = ((0,),) * first_power + ((2,),) * on_first
        if insert_test:
            fixed_factors += ((3,),)
        second_symbols = (1,) * second_power + (2,) * on_second
        fixed_traces = ((2,),) * constants
        coefficient = Fraction(trinomial * (-1) ** (on_first + on_second),
                               factorial(len(second_symbols) + 1))
        for (traces, factors), multiplicity in _projected_moment(second_symbols):
            constant = trace_product(tuple(sorted(traces + fixed_traces)))
            total += coefficient * multiplicity * constant * sphere(tuple(sorted(factors + fixed_factors)))
    return total


def primal_rare_qutrit_limit(power):
    """Limiting trace-one cost and score visibility for the rare qutrit label."""
    coordinates = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    plus, minus = (1, 1, 0), (1, -1, 0)

    def dot(left, right):
        return sum(a * b for a, b in zip(left, right))

    totals = [0, 0]
    for first, second, multiplicity in ((0, 0, 2), (0, 1, 2), (0, 2, 4), (2, 2, 1)):
        vectors = (plus, coordinates[first], coordinates[second], minus)
        overlaps = tuple(tuple(Fraction(dot(left, right), dot(left, left))
                               for right in vectors) for left in vectors)

        def trace_word(word):
            value = 1
            for left, right in zip(word, word[1:] + word[:1]):
                value *= overlaps[left][right]
            return value

        for insert_test in (False, True):
            totals[insert_test] += multiplicity * column_moment((power,) * 3, trace_word, insert_test)
    cost = totals[True] / totals[False]
    return cost, 1 - 3 * cost
