# helpers: bitmask hypergraphs on n vertices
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
def reach(E, w):
    seen = {w}; st = [w]
    while st:
        x = st.pop()
        for e in E:
            if x & e:
                y = x ^ e
                if y not in seen: seen.add(y); st.append(y)
    return seen
def connected(n, E):
    comp = {0}; ch = True
    while ch:
        ch = False
        for e in E:
            vs = {v for v in range(n) if e >> v & 1}
            if vs & comp and not vs <= comp: comp |= vs; ch = True
    return len(comp) == n
def span(E):
    s = {0}
    for e in E: s |= {x ^ e for x in s}
    return s
def bits(x, n): return bin(x)[2:].zfill(n)[::-1]
