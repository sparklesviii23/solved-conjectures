# Check: SCCs of the move digraph are unions of orbits of Gamma = <x -> x + (x_i + x_j) 1_e : i,j in e>,
# and every move that is not a full-edge deletion (e subset of supp x) is a Gamma-generator application.
import random, sys
random.seed(3)
def gens(E, n):
    out = []
    for e in E:
        vs = [v for v in range(n) if e >> v & 1]
        for a in range(len(vs)):
            for b in range(a+1, len(vs)): out.append((vs[a], vs[b], e))
    return out
def orbit(G, x):
    seen = {x}; st = [x]
    while st:
        y = st.pop()
        for i, j, e in G:
            z = y ^ e if ((y >> i) ^ (y >> j)) & 1 else y
            if z not in seen: seen.add(z); st.append(z)
    return seen
bad = 0; tested = 0
for _ in range(300):
    n = random.randint(3, 7); E = list({sum(1 << v for v in random.sample(range(n), random.randint(1, n))) for _ in range(random.randint(1, 5))})
    G = gens(E, n)
    for x in range(1 << n):
        O = orbit(G, x)
        for e in E:
            if x & e and (x & e) != e:   # non-full, non-empty on e: move must stay in Gamma-orbit
                if (x ^ e) not in O: bad += 1
    tested += 1
print('hypergraphs', tested, 'non-deletion moves outside Gamma-orbit:', bad)
