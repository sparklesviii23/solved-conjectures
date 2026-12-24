# Fix the cycle-lemma generator intervals [u, u + (k-u)_G(u)] (deg u = k), then SAT-complete with restricted intervals.
import itertools, sys, subprocess, os
n, k, d = map(int, sys.argv[1:4])
CAD = os.path.expanduser('cadical')
def good(w):
    c = [(d - 1) * x - 1 for x in w]; S = sum(c); G = []
    for s in range(n):
        p = 0; ok = True
        for m in range(n - 1):
            p += c[(s + m) % n]
            if p <= S: ok = False; break
        if ok: G.append(s)
    return G
rho = lambda a: sum(1 for x in a if x == k)
P = [a for a in itertools.product(range(k + 1), repeat=n) if sum(a) >= k]
C = set(); gens = []
for u in P:
    if sum(u) != k: continue
    G = good(u); e = tuple(k if i in G else u[i] for i in range(n))
    gens.append((u, e))
    for a in itertools.product(*[range(u[i], e[i] + 1) for i in range(n)]):
        assert a not in C; C.add(a)
L = [a for a in P if rho(a) < d and a not in C]
print("leftover L:", len(L), "by degree:", sorted({s: sum(1 for a in L if sum(a) == s) for s in set(sum(a) for a in L)}.items()))
ints = []; cover = {}
Ls = set(L)
for c in L:
    Kc = [i for i in range(n) if c[i] == k]; rest = [i for i in range(n) if c[i] < k]
    for Rx in itertools.combinations(rest, d - len(Kc)):
        R = set(Kc) | set(Rx)
        mem = list(itertools.product(*[range(c[i], k + 1) if i in R else (c[i],) for i in range(n)]))
        if any(a in C for a in mem): continue
        v = len(ints) + 1; ints.append((c, tuple(k if i in R else c[i] for i in range(n))))
        for a in mem: cover.setdefault(a, []).append(v)
cl = []; nv = len(ints)
for a in set(cover) | Ls:
    lst = cover.get(a, [])
    if a in Ls: cl.append(lst)
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)): cl.append([-lst[i], -lst[j]])
fn = f'$TMPDIR'
with open(fn, 'w') as f:
    f.write(f"p cnf {nv} {len(cl)}\n")
    for c_ in cl: f.write(" ".join(map(str, c_)) + " 0\n")
r = subprocess.run([CAD, '-q', fn], capture_output=True, text=True); os.remove(fn)
print("completion:", r.stdout.splitlines()[0] if r.stdout else r.returncode, "intervals avail", len(ints))
if r.returncode == 10:
    true = set(int(t) for l in r.stdout.splitlines() if l.startswith('v') for t in l.split()[1:] if int(t) > 0)
    out = gens + [ints[v - 1] for v in sorted(true) if v <= len(ints)]
    with open(f'part_cyc_{n}_{k}_{d}.txt', 'w') as f:
        for c_, e in out: f.write("".join(map(str, c_)) + " " + "".join(map(str, e)) + "\n")
    extra = [ints[v - 1] for v in sorted(true) if v <= len(ints)]
    for c_, e in extra: print("  extra", c_, e, sum(c_))
