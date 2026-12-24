# SAT model: does P = {a in [0,k]^n : |a| >= k} have an interval partition with all tops
# having >= d coordinates equal to k (HVZ; sdepth(m^k) >= d)?
# Intervals used (WLOG-free restriction, so SAT => sdepth >= d; UNSAT only says "no restricted partition"):
#   mode R ("restricted"): [c, e] with e_i = k for i in R (|R| = d, R ⊇ {i : c_i = k}), e_i = c_i otherwise.
#   mode G ("general"):    [c, e] with e_i = k for i in R (|R| = d), c_i <= e_i <= k-1 otherwise.
# Elements with rho >= d+1 are left as singletons; every interval has rho(top) = d exactly (truncation lemma).
# Usage: gen.py n k d mode [cyc] > out.cnf ; writes out.map (interval list) alongside.
import sys, itertools
n, k, d, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
cyc = len(sys.argv) > 5 and sys.argv[5] == 'cyc'
mapfile = sys.argv[6] if len(sys.argv) > 6 else 'out.map'
B = k + 1
def rho(a): return sum(1 for x in a if x == k)
elems = [a for a in itertools.product(range(B), repeat=n) if sum(a) >= k and rho(a) <= d]
L = [a for a in elems if rho(a) < d]
def rot(a): return a[1:] + a[:1]
def canon_int(c, e):
    best = (c, e); cc, ee = c, e
    for _ in range(n - 1):
        cc, ee = rot(cc), rot(ee)
        if (cc, ee) < best: best = (cc, ee)
    return best
def canon(a):
    best = a; aa = a
    for _ in range(n - 1):
        aa = rot(aa)
        if aa < best: best = aa
    return best
# enumerate intervals; index by membership
var = {}          # interval key (or canonical key) -> var id
ints = []         # list of (c,e) per var (representative)
cover = {}        # element (or canonical element rep) -> list of var ids
reps = set(canon(a) for a in elems) if cyc else None
def addint(c, e):
    key = canon_int(c, e) if cyc else (c, e)
    if key not in var:
        var[key] = len(ints) + 1; ints.append(key)
    v = var[key]
    ranges = [range(c[i], e[i] + 1) for i in range(n)]
    for a in itertools.product(*ranges):
        if cyc and a not in reps: continue
        cover.setdefault(a, []).append(v)
for c in L:
    Kc = [i for i in range(n) if c[i] == k]
    rest = [i for i in range(n) if c[i] < k]
    for Rx in itertools.combinations(rest, d - len(Kc)):
        R = set(Kc) | set(Rx)
        if mode == 'V':   # windows only for generator intervals (|c| = k)
            if sum(c) == k and not [j for j in range(n) if set((j+t)%n for t in range(d)) == R]: continue
            e = tuple(k if i in R else c[i] for i in range(n))
            addint(c, e)
        elif mode == 'W':
            st = [j for j in range(n) if set((j+t)%n for t in range(d)) == R]
            if not st: continue
            e = tuple(k if i in R else c[i] for i in range(n))
            addint(c, e)
        elif mode == 'R':
            e = tuple(k if i in R else c[i] for i in range(n))
            addint(c, e)
        else:
            free = [i for i in range(n) if i not in R]
            for vals in itertools.product(*[range(c[i], k) for i in free]):
                e = list(c)
                for i in R: e[i] = k
                for i, v in zip(free, vals): e[i] = v
                addint(c, tuple(e))
clauses = []
nv = len(ints)
def amo(lits):
    global nv
    if len(lits) <= 6:
        for i in range(len(lits)):
            for j in range(i + 1, len(lits)): clauses.append([-lits[i], -lits[j]])
        return
    # sequential counter
    s = []
    for i in range(len(lits) - 1):
        nv += 1; s.append(nv)
    clauses.append([-lits[0], s[0]])
    for i in range(1, len(lits) - 1):
        clauses.append([-lits[i], s[i]]); clauses.append([-s[i - 1], s[i]]); clauses.append([-lits[i], -s[i - 1]])
    clauses.append([-lits[-1], -s[-1]])
targets = [a for a in elems if (not cyc) or a in reps]
for a in targets:
    lst = cover.get(a, [])
    seen = {}
    for v in lst: seen[v] = seen.get(v, 0) + 1
    for v, m in seen.items():
        if m > 1: clauses.append([-v])
    ds = [v for v, m in seen.items() if m == 1]
    if rho(a) < d:
        if not ds: clauses.append([]); continue
        clauses.append(ds)
    amo(ds)
out = sys.stdout
out.write(f"p cnf {nv} {len(clauses)}\n")
for cl in clauses: out.write(" ".join(map(str, cl)) + " 0\n")
with open(mapfile, 'w') as f:
    for (c, e) in ints: f.write("".join(map(str, c)) + " " + "".join(map(str, e)) + "\n")
sys.stderr.write(f"n={n} k={k} d={d} mode={mode} cyc={cyc} elems={len(elems)} L={len(L)} intervals={len(ints)} vars={nv} clauses={len(clauses)}\n")
