"""Replay for the blurred Minimum-Generating-Sequence (blurred-MGS) problem.

Source: Alexandru Horvath, "Constructing Group-Theoretical Problems beyond AI Reachability",
WSEAS Transactions on Computers 24 (2025) 191-200, Section 5.1, doi:10.37394/23205.2025.24.20.
Pure Python 3, no dependencies. Run:  python replay.py
"""
import itertools, random
from collections import deque
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# ---------------------------------------------------------------------------
# Part A. Finite instances: G = <p_1..p_k> <= S_N acting on colour vectors.
# Blurred reachability: is there g in G with (g.x)|_D = target ?  Decidable by orbit search;
# NP-complete by the 3-SAT reduction of Theorem 2 (paper.tex).
# ---------------------------------------------------------------------------
def act(perm, x):           # (g.x)[i] = x[g^{-1}(i)]  ;  perm as tuple images
    y = [None]*len(x)
    for i, gi in enumerate(perm): y[gi] = x[i]
    return tuple(y)

def blurred_orbit_search(gens, x, D, target):
    """Breadth-first search over the orbit of x; returns shortest click count or None."""
    seen = {x: 0}; q = deque([x])
    while q:
        v = q.popleft()
        if all(v[i] == t for i, t in zip(D, target)): return seen[v]
        for g in gens:
            u = act(g, v)
            if u not in seen: seen[u] = seen[v] + 1; q.append(u)
    return None

def sat_instance_to_blurred(m, clauses):
    """Variables 0..m-1. Block b(C) of 8 points indexed by bit-triples; variable flip x_j toggles
    bit k in every block where C's k-th literal uses x_j. Observe point 000 of each block."""
    nb = len(clauses); N = 8*nb
    gens = []
    for j in range(m):
        perm = list(range(N))
        for b, C in enumerate(clauses):
            for k, lit in enumerate(C):
                if abs(lit)-1 == j:
                    for t in range(8):
                        if (t >> k) & 1 == 0:
                            a_, b_ = 8*b + t, 8*b + (t | (1 << k))
                            perm[a_], perm[b_] = perm[b_], perm[a_]
        gens.append(tuple(perm))
    x = []
    for C in clauses:
        # point t = assignment bits of C's variables (bit k = value of var of literal k)
        # colour 'bad' iff t falsifies C
        for t in range(8):
            fals = all(((t >> k) & 1) == (0 if lit > 0 else 1) for k, lit in enumerate(C))
            x.append('bad' if fals else 'ok')
    D = [8*b for b in range(nb)]
    return gens, tuple(x), D, ['ok']*nb

def brute_sat(m, clauses):
    for bits in itertools.product([0, 1], repeat=m):
        if all(any((bits[abs(l)-1] == 1) == (l > 0) for l in C) for C in clauses): return True
    return False

random.seed(2026); agree = True; nsat = 0
for trial in range(300):
    m = random.randint(3, 6); nc = random.choice([random.randint(1, 9), random.randint(15, 45)])
    clauses = [tuple(random.choice([1, -1])*v for v in random.sample(range(1, m+1), 3)) for _ in range(nc)]
    gens, x, D, tgt = sat_instance_to_blurred(m, clauses)
    s = brute_sat(m, clauses); r = blurred_orbit_search(gens, x, D, tgt) is not None
    agree &= (s == r); nsat += s
check(f"3-SAT <-> finite blurred-MGS on 300 random instances ({nsat} satisfiable)", agree)
# self-inverse generators: the group is (Z/2)^m acting on each block via the clause variables
check("reduction generators are involutions", all(act(g, act(g, tuple(range(len(g))))) == tuple(range(len(g)))
                                                  for g in sat_instance_to_blurred(4, [(1, -2, 3), (-1, 2, 4)])[0]))
# finite decidability: orbit search always terminates; shortest length <= |orbit| - 1 <= |G|
gens, x, D, tgt = sat_instance_to_blurred(5, [(1, 2, 3), (-1, -2, 4), (3, -4, 5)])
check("finite instance: orbit search terminates with a shortest click count", blurred_orbit_search(gens, x, D, tgt) is not None)

# ---------------------------------------------------------------------------
# Part B. Infinite version: involution 'clicks' from a reversible Turing machine (Theorem 3).
# Quadruple rules: ('rw', q, a, b, q') read a write b; ('sh', q, d, q') shift by d.
# Parity doubling: state (q, e) -> (q', 1-e), so source and target states of every rule differ.
# A configuration is (state, parity, head, tape) with finite-support tape (dict -> frozenset).
# tau_r swaps c <-> S(c) for c enabled by rule r; it is an involution of the configuration set.
# Colour vector observed: entry 0 = current state (the visible window of the draft).
# ---------------------------------------------------------------------------
B = 'B'
def is_reversible(rules):
    by_target = {}
    for r in rules: by_target.setdefault(r[-1], []).append(r)
    for t, rs in by_target.items():
        for r1, r2 in itertools.combinations(rs, 2):
            if not (r1[0] == 'rw' and r2[0] == 'rw' and r1[3] != r2[3]): return False
    by_src = {}
    for r in rules: by_src.setdefault(r[1], []).append(r)
    for s, rs in by_src.items():
        for r1, r2 in itertools.combinations(rs, 2):
            if not (r1[0] == 'rw' and r2[0] == 'rw' and r1[2] != r2[2]): return False
    return True

def norm(tape): return frozenset((k, v) for k, v in tape.items() if v != B)
def enabled(r, c):
    q, e, h, tape = c
    if r[1] != q: return False
    if r[0] == 'rw': return dict(tape).get(h, B) == r[2]
    return True
def step_by(r, c):
    q, e, h, tape = c; t = dict(tape)
    if r[0] == 'rw':
        t[h] = r[3]; return (r[4], 1-e, h, norm(t))
    return (r[3], 1-e, h + r[2], tape)
def back_by(r, c):  # inverse of step_by on its image
    q, e, h, tape = c; t = dict(tape)
    if r[0] == 'rw':
        if q != r[4] or t.get(h, B) != r[3]: return None
        t[h] = r[2]; return (r[1], 1-e, h, norm(t))
    if q != r[3]: return None
    return (r[1], 1-e, h - r[2], tape)
def tau(r, rule_parity, c):
    """Involution for (rule r, source parity rule_parity)."""
    if c[1] == rule_parity and enabled(r, c): return step_by(r, c)
    if c[1] == 1 - rule_parity:
        p = back_by(r, c)
        if p is not None and p[1] == rule_parity and enabled(r, p): return p
    return c

def run_forward(rules, c, limit):
    for t in range(limit):
        nxt = [r for r in rules if enabled(r, c)]
        if not nxt: return t, c
        c = step_by(nxt[0], c)
    return None, c

def orbit_search(rules, c0, halt_states, radius):
    gens = [(r, e) for r in rules for e in (0, 1)]
    seen = {c0: 0}; q = deque([c0]); hit = None
    while q:
        c = q.popleft()
        if c[0] in halt_states and hit is None: hit = seen[c]
        if seen[c] >= radius: continue
        for r, e in gens:
            u = tau(r, e, c)
            if u not in seen: seen[u] = seen[c] + 1; q.append(u)
    return hit, seen

# halting machine: walk right over 1^n, halt on first blank
H_rules = [('rw', 'r', '1', '1', 'm'), ('rw', 'r', B, B, 'h'), ('sh', 'm', +1, 'r')]
# start in state r on cell 1; each target state has exactly one incoming rule
check("halting machine is reversible (Morita's criterion)", is_reversible(H_rules))
allgood = True
for n in range(0, 7):
    tape = norm({i: '1' for i in range(1, n+1)})
    c0 = ('r', 0, 1, tape)
    T, cT = run_forward(H_rules, c0, 1000)
    hit, seen = orbit_search(H_rules, c0, {'h'}, 3*T + 10)
    # every configuration in the orbit is on the computation chain: orbit = backward part + forward part
    chain = {c0}; c = c0
    for _ in range(T):
        c = step_by([r for r in H_rules if enabled(r, c)][0], c); chain.add(c)
    allgood &= (hit == T) and chain.issubset(seen.keys())
    # verify involution property on the explored set
    for cc in list(seen)[:200]:
        for r in H_rules:
            for e in (0, 1):
                allgood &= tau(r, e, tau(r, e, cc)) == cc
check("halting inputs 1^n (n <= 6): shortest click sequence = halting time T = 2n+1, tau's are involutions", allgood)

# non-halting reversible machine: runs right forever
N_rules = [('rw', 'r', B, '1', 'm'), ('rw', 'r', '1', 'X', 'm'), ('sh', 'm', +1, 'r')]
check("non-halting machine is reversible", is_reversible(N_rules))
hit, seen = orbit_search(N_rules, ('r', 0, 1, norm({1: '1'})), {'h'}, 60)
check("non-halting machine: no halting configuration within click radius 60 (illustration)", hit is None)

# ---------------------------------------------------------------------------
# Part C. Busy-Beaver-type statement: shortest length = halting time, so a computable bound f(|w|)
# would decide halting (Theorem 4). Illustrate: shortest lengths grow with no fixed bound in n.
# ---------------------------------------------------------------------------
lens = []
for n in range(0, 7):
    tape = norm({i: '1' for i in range(1, n+1)})
    lens.append(orbit_search(H_rules, ('r', 0, 1, tape), {'h'}, 40)[0])
check(f"shortest click lengths for 1^n, n=0..6: {lens} (equal to halting times 2n+1)", lens == [2*n + 1 for n in range(7)])

print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
