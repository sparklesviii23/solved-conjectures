"""Compile counter instructions to integer numerators of stochastic rows."""

from itertools import product


def machine(program, counters):
    size = len(program) + counters
    # Each entry is (coefficient, alternatives of one linear maximum).
    out = [[] for _ in range(size)]
    for j in range(counters):
        out[j].append((1, [{j: 1}]))
    zero = {}
    for i, inst in enumerate(program):
        q = counters + i
        active = [{q: 1}]
        if inst[0] == "halt":
            out[q].append((1, active))
            continue
        j, dest = inst[1:3]
        if inst[0] == "inc":
            out[j].append((1, active))
            out[counters + dest].append((1, active))
        else:
            z = [zero, {q: 1, j: -1}]
            out[counters + dest].append((1, z))
            out[counters + inst[3]].extend([(1, active), (-1, z)])
            out[j].extend([(-1, active), (1, z)])
    rows = []
    for terms in out:
        choices = []
        for sign in (1, -1):
            summands = [m for s, m in terms if s == sign]
            for maxima in product(*summands):
                v = [0] * (2 * size)
                for form in maxima:
                    for j, a in form.items():
                        v[2 * j] += a
                        v[2 * j + 1] -= a
                choices.append((sign, v))
        shift = [max(0, -min(v[j] for _, v in choices)) for j in range(2 * size)]
        for sign in (1, -1):
            rows.append(
                [
                    tuple(x + y for x, y in zip(v, shift))
                    for s, v in choices
                    if s == sign
                ]
            )
    B = max(1, max(sum(w) for state in rows for w in state))
    rows = [[w + (B - sum(w),) for w in state] for state in rows]
    rows.append([(0,) * (2 * size) + (B,)])
    assert all(
        state and all(sum(w) == B and min(w) >= 0 for w in state) for state in rows
    )
    return B, rows


def run(program, counters, steps, first_halt):
    B, rows = machine(program, counters)
    pc = 0
    values = [0] * counters
    v = [0] * len(rows)
    v[2 * counters] = 1
    for t in range(steps + 1):
        # v represents B**t times the actual automaton values.
        expected = values + [int(j == pc) for j in range(len(program))]
        assert all(v[2 * j] - v[2 * j + 1] == x for j, x in enumerate(expected))
        assert all(0 <= x <= B**t for x in v)
        assert bool(v[-3] != v[-2]) == (first_halt is not None and t >= first_halt)
        v = [max(sum(x * y for x, y in zip(w, v)) for w in state) for state in rows]
        inst = program[pc]
        if inst[0] == "inc":
            values[inst[1]] += 1
            pc = inst[2]
        elif inst[0] == "test":
            if values[inst[1]]:
                values[inst[1]] -= 1
                pc = inst[3]
            else:
                pc = inst[2]
    print(
        "states",
        len(rows),
        "denominator",
        B,
        "times checked",
        steps + 1,
        "first halt",
        first_halt,
    )


run(
    [("inc", 0, 1), ("inc", 0, 2), ("test", 0, 4, 3), ("inc", 1, 2), ("halt",)],
    2,
    100,
    7,
)
run([("inc", 0, 1), ("test", 0, 2, 0), ("halt",)], 1, 300, None)
run([("inc", 0, 0), ("halt",)], 1, 300, None)
