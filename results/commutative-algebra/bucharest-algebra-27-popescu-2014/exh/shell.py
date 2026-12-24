# Search for a filtration certificate of depth I/J >= 4 for the base counterexample:
# an order (f_1,t_1),...,(f_r,t_r) of generators with chosen top elements such that, writing
# U_k = { s in P : f_j | s for some j <= k }, one has U_k \ U_{k-1} = [f_k, t_k] (all s in P with
# f_k | s | t_k).  Then M_k/M_{k-1} = f_k K[x_v : v in t_k] has depth |t_k| = 4 for every k, so
# depth I/J >= 4 by the Depth Lemma.  Prints the order and checks it.
# usage: python -I shell.py
import sys
n = 8
G = [3, 6, 9, 12, 17, 18, 24, 33, 34, 36, 66, 129]
T = [15, 39, 71, 27, 139, 51, 45, 169, 177, 30, 86, 114]
inI = lambda s: any(f & s == f for f in G)
P = [s for s in range(1 << n) if inI(s) and any(s & t == s for t in T)]
nm = lambda m: ''.join(str(v + 1) for v in range(n) if m >> v & 1)
def new_elems(f, done):
    return {s for s in P if f & s == f and not any(g & s == g for g in done)}
def interval(f, t):
    return {s for s in P if f & s == f and s & t == s}
best = None
def rec(order, done):
    global best
    if best: return
    if len(done) == len(G): best = list(order); return
    for f in G:
        if f in done: continue
        N = new_elems(f, done)
        for t in T:
            if f & t == f and t in N and interval(f, t) == N:
                order.append((f, t)); rec(order, done | {f}); order.pop()
                if best: return
rec([], frozenset())
if not best:
    print('no order exists: I/J has no filtration by monomial submodules with factors f*K[x_t], |t|=4'); sys.exit(0)
done = set(); total = set()
for k, (f, t) in enumerate(best, 1):
    N = new_elems(f, done); assert N == interval(f, t) and len(N) == 4
    print(f'step {k:2d}: f = x{"x".join(nm(f))}  t = {nm(t)}  new = {sorted(nm(s) for s in N)}')
    done.add(f); total |= N
assert total == set(P)
print('filtration covers all', len(P), 'elements of P; every factor is f_k*K[x_v : v in t_k], |t_k| = 4')
